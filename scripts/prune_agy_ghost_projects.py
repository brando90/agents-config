#!/usr/bin/env python3
"""Reversibly archive Antigravity (`agy --new-project`) CLI-only ghost projects.

Why ghost projects appear:
    Passing `--new-project` to `agy -p` writes a permanent, non-deduplicated UUID
    JSON file into `~/.gemini/config/projects/` while marking its conversation
    `source = 'CORTEX_TRAJECTORY_SOURCE_CLI'` in `conversation_summaries.db`.
    The Antigravity Desktop GUI loads all project JSON files into the sidebar
    but hides CLI-source trajectories, leaving hundreds of empty duplicate
    "No conversations yet" entries.

Safety guarantees (7-point predicate; ALL must hold to archive a file):
    1. Regular `.json` file whose stem matches strict lowercase UUID-4 format.
    2. Valid JSON object (`dict`) with `data.get("id", stem) == stem`.
    3. Project ID is NOT referenced anywhere in `<config-dir>/config.json` or
       `<config-dir>/sidecars/**/*.json`.
    4. Keys are a subset of `{"id", "name", "projectResources"}` (any extra key
       such as `settings`, `permissionGrants`, `isWorkspaceOnly`, `sidecar`,
       `updatedAt`, `environments`, or `customInstructions` forces KEEP).
    5. `projectResources.resources` contains no `gitFolder` entry.
    6. Zero non-CLI conversations exist for this `project_id` in
       `conversation_summaries.db` (fail-closed if DB or config.json missing).
    7. File mtime is at least `--min-age-hours` old (default: 24.0h).

Archived files are moved (never deleted on initial prune) alongside a
`manifest.json` batch record so `--restore <batch>` can recover everything.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import os
import re
import shutil
import sqlite3
import sys
import time
from pathlib import Path
from typing import Any

UUID_RE = re.compile(
    r"^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}\Z"
)
UUID_ANY_RE = re.compile(
    r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}"
)
BATCH_DIR_RE = re.compile(r"^\d{8}_\d{6}(?:_\d+)?\Z")
ALLOWED_BARE_KEYS = frozenset({"id", "name", "projectResources"})
CLI_SOURCE = "CORTEX_TRAJECTORY_SOURCE_CLI"

DEFAULT_PROJECTS_DIR = Path.home() / ".gemini/config/projects"
DEFAULT_DB_PATH = Path.home() / ".gemini/antigravity/conversation_summaries.db"
DEFAULT_CONFIG_DIR = Path.home() / ".gemini/config"
DEFAULT_ARCHIVE_DIR = Path.home() / ".local/state/agy-project-prune/archive"
DEFAULT_LOG_FILE = Path.home() / "Library/Logs/agy_project_prune.log"


def _require_nonneg_finite(value: float, flag_name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0.0:
        raise RuntimeError(f"Refusing to run: invalid {flag_name}={value!r}")
    return float(value)


def _collect_referenced_uuids(config_dir: Path) -> set[str]:
    """Return all UUID strings referenced in config.json and sidecars/**/*.json.

    Fails closed (raises RuntimeError) if config.json is missing or unreadable,
    or if any sidecar JSON fails to parse.
    """
    config_json = config_dir / "config.json"
    try:
        is_cfg_file = config_json.is_file()
    except OSError as exc:
        raise RuntimeError(f"Refusing to run: cannot access {config_json}: {exc}") from exc
    if not is_cfg_file:
        raise RuntimeError(f"Refusing to run: missing {config_json}")

    try:
        cfg_data = json.loads(config_json.read_text(encoding="utf-8"))
    except Exception as exc:
        raise RuntimeError(f"Refusing to run: failed parsing {config_json}: {exc}") from exc

    refs: set[str] = set()

    def _walk(obj: Any) -> None:
        if isinstance(obj, dict):
            for k, v in obj.items():
                if isinstance(k, str):
                    refs.update(m.lower() for m in UUID_ANY_RE.findall(k))
                _walk(v)
        elif isinstance(obj, list):
            for item in obj:
                _walk(item)
        elif isinstance(obj, str):
            refs.update(m.lower() for m in UUID_ANY_RE.findall(obj))

    _walk(cfg_data)

    sidecars_dir = config_dir / "sidecars"
    try:
        has_sidecars = sidecars_dir.is_dir()
        sidecar_files = sorted(sidecars_dir.rglob("*.json")) if has_sidecars else []
    except OSError as exc:
        raise RuntimeError(f"Refusing to run: failed scanning sidecars {sidecars_dir}: {exc}") from exc

    for sf in sidecar_files:
        if sf.is_dir() and not sf.is_symlink():
            continue
        try:
            sdata = json.loads(sf.read_text(encoding="utf-8"))
        except Exception as exc:
            raise RuntimeError(f"Refusing to run: failed parsing sidecar {sf}: {exc}") from exc
        _walk(sdata)

    return refs


def _query_db_uri(
    uri: str, db_path: Path, *, query_only: bool = False
) -> tuple[set[str], dict[str, int]]:
    con = sqlite3.connect(uri, uri=True, timeout=5.0)
    non_cli_projects: set[str] = set()
    cli_counts: dict[str, int] = {}
    try:
        cur = con.cursor()
        if query_only:
            cur.execute("PRAGMA query_only = ON")
        row = cur.execute(
            "SELECT 1 FROM sqlite_master WHERE type IN ('table', 'view') AND name='conversation_summaries'"
        ).fetchone()
        if row is None:
            raise RuntimeError(f"Refusing to run: conversation_summaries table missing in {db_path}")

        for pid, src in cur.execute(
            "SELECT project_id, source FROM conversation_summaries WHERE project_id != ''"
        ):
            pid_str = str(pid)
            if src == CLI_SOURCE:
                cli_counts[pid_str] = cli_counts.get(pid_str, 0) + 1
            else:
                non_cli_projects.add(pid_str)
                non_cli_projects.add(pid_str.lower())
    finally:
        con.close()
    return non_cli_projects, cli_counts


def _read_db_project_stats(db_path: Path) -> tuple[set[str], dict[str, int]]:
    """Read non-CLI project IDs and CLI conversation counts read-only from SQLite.

    Fails closed if db_path does not exist, is corrupt, or lacks `conversation_summaries`.
    Handles WAL-mode DBs closed cleanly without a `-shm` file via `query_only=ON`.
    """
    try:
        is_db_file = db_path.is_file()
        resolved = db_path.resolve()
    except OSError as exc:
        raise RuntimeError(f"Refusing to run: cannot stat DB {db_path}: {exc}") from exc
    if not is_db_file:
        raise RuntimeError(f"Refusing to run: missing DB {db_path}")

    base_uri = resolved.as_uri()
    try:
        return _query_db_uri(f"{base_uri}?mode=ro", db_path)
    except sqlite3.OperationalError as ro_exc:
        msg = str(ro_exc).lower()
        if "unable to open" not in msg and "readonly" not in msg:
            raise RuntimeError(f"Refusing to open {db_path} read-only: {ro_exc}") from ro_exc
        try:
            return _query_db_uri(f"{base_uri}?mode=rw", db_path, query_only=True)
        except sqlite3.OperationalError as rw_exc:
            rw_msg = str(rw_exc).lower()
            if "unable to open" not in rw_msg and "readonly" not in rw_msg:
                raise RuntimeError(f"Refusing to open {db_path} safely: {rw_exc}") from rw_exc
            if any(os.path.lexists(f"{resolved}{sfx}") for sfx in ("-wal", "-shm", "-journal")):
                raise RuntimeError(
                    f"Refusing to open DB {db_path} with sidecar journal/WAL/SHM safely: {rw_exc}"
                ) from rw_exc
            try:
                return _query_db_uri(f"{base_uri}?immutable=1", db_path)
            except sqlite3.Error as imm_exc:
                raise RuntimeError(f"Refusing to open {db_path} read-only: {imm_exc}") from imm_exc
        except sqlite3.Error as rw_err:
            raise RuntimeError(f"Refusing to open {db_path} read-only: {rw_err}") from rw_err
    except sqlite3.Error as exc:
        raise RuntimeError(f"Refusing to open {db_path} read-only: {exc}") from exc


def _extract_uris(data: dict[str, Any]) -> tuple[list[str], bool]:
    """Return `(folder_uris, has_protected_resource)` from `projectResources`."""
    pr = data.get("projectResources")
    if pr is None:
        return [], False
    if not isinstance(pr, dict) or (set(pr.keys()) - {"resources"}):
        return [], True  # Unexpected shape -> treat conservatively as protected.
    resources = pr.get("resources", [])
    if not isinstance(resources, list):
        return [], True

    uris: list[str] = []
    has_git = False
    for entry in resources:
        if not isinstance(entry, dict):
            has_git = True
            continue
        if "gitFolder" in entry:
            has_git = True
            gf = entry.get("gitFolder")
            if isinstance(gf, dict) and isinstance(gf.get("folderUri"), str):
                uris.append(gf["folderUri"])
        elif set(entry.keys()) == {"folderUri"} and isinstance(entry.get("folderUri"), str):
            uris.append(entry["folderUri"])
        else:
            has_git = True
    return uris, has_git


def _classify_project_file(
    path: Path,
    st_mtime: float,
    *,
    referenced_uuids: set[str],
    non_cli_projects: set[str],
    cli_counts: dict[str, int],
    now: float,
    min_age_sec: float,
) -> tuple[bool, dict[str, Any]]:
    """Return `(should_keep, record)` for a single regular `.json` project file."""
    stem = path.stem
    if not UUID_RE.match(stem):
        return True, {"file": path.name, "id": stem, "reason": "non_uuid_filename"}

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return True, {"file": path.name, "id": stem, "reason": f"invalid_json:{exc}"}

    if not isinstance(data, dict) or not data:
        reason = "empty_json_object" if isinstance(data, dict) else "non_dict_json"
        return True, {"file": path.name, "id": stem, "reason": reason}

    pid = data.get("id", stem)
    if not isinstance(pid, str) or pid != stem:
        return True, {"file": path.name, "id": str(pid), "reason": "id_stem_mismatch"}

    name = data.get("name", "")
    uris, has_git = _extract_uris(data)
    extra_keys = sorted(set(data.keys()) - ALLOWED_BARE_KEYS)
    keep_reason = (
        "referenced_in_config_or_sidecar" if pid in referenced_uuids
        else f"extra_keys:{','.join(extra_keys)}" if extra_keys
        else "has_gitFolder" if has_git
        else "has_non_cli_conversations" if pid in non_cli_projects
        else "younger_than_min_age" if not ((now - st_mtime) >= min_age_sec)
        else None
    )
    if keep_reason is not None:
        return True, {"file": path.name, "id": pid, "name": name, "reason": keep_reason}

    return False, {
        "file": path.name,
        "id": pid,
        "name": name,
        "uris": uris,
        "mtime": st_mtime,
        "cli_conv_count": cli_counts.get(pid, 0),
    }


def classify_projects(
    *,
    projects_dir: Path,
    db_path: Path,
    config_dir: Path,
    min_age_hours: float,
    now_ts: float | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Evaluate all files in `projects_dir` into `(keep, prune)` metadata lists."""
    try:
        is_proj_dir = projects_dir.is_dir()
    except OSError as exc:
        raise RuntimeError(f"Refusing to run: cannot access projects dir {projects_dir}: {exc}") from exc
    if not is_proj_dir:
        raise RuntimeError(f"Refusing to run: missing projects dir {projects_dir}")

    min_age_sec = _require_nonneg_finite(min_age_hours, "--min-age-hours") * 3600.0
    now = time.time() if now_ts is None else float(now_ts)
    if not math.isfinite(now):
        raise RuntimeError(f"Refusing to run: invalid timestamp {now_ts!r}")

    referenced_uuids = _collect_referenced_uuids(config_dir)
    non_cli_projects, cli_counts = _read_db_project_stats(db_path)

    keep: list[dict[str, Any]] = []
    prune: list[dict[str, Any]] = []

    try:
        project_entries = sorted(projects_dir.iterdir())
    except OSError as exc:
        raise RuntimeError(f"Refusing to run: cannot list projects dir {projects_dir}: {exc}") from exc

    for path in project_entries:
        if path.suffix != ".json":
            continue
        if path.is_symlink():
            keep.append({"file": path.name, "id": path.stem, "name": "", "reason": "symlink"})
            continue
        try:
            if not path.is_file():
                continue
            st = path.stat()
        except OSError as exc:
            keep.append({"file": path.name, "id": path.stem, "reason": f"stat_error:{exc}"})
            continue

        should_keep, record = _classify_project_file(
            path,
            st.st_mtime,
            referenced_uuids=referenced_uuids,
            non_cli_projects=non_cli_projects,
            cli_counts=cli_counts,
            now=now,
            min_age_sec=min_age_sec,
        )
        (keep if should_keep else prune).append(record)

    return keep, prune


def _append_log(log_file: Path, message: str) -> None:
    log_file.parent.mkdir(parents=True, exist_ok=True)
    ts = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with log_file.open("a", encoding="utf-8") as fh:
        fh.write(f"[{ts}] {message}\n")


def _purge_old_archives(archive_dir: Path, purge_days: float, now_ts: float) -> list[str]:
    """Delete archived batch folders strictly older than `purge_days` days."""
    if purge_days <= 0 or not archive_dir.is_dir():
        return []
    cutoff = now_ts - (purge_days * 86400.0)
    removed: list[str] = []
    for entry in sorted(archive_dir.iterdir()):
        if entry.is_symlink() or not entry.is_dir() or not BATCH_DIR_RE.match(entry.name):
            continue
        try:
            if entry.stat().st_mtime < cutoff:
                shutil.rmtree(entry)
                removed.append(entry.name)
        except OSError as exc:
            raise RuntimeError(f"Failed purging expired archive {entry}: {exc}") from exc
    return removed


def _rollback_partial_batch(
    batch_dir: Path,
    projects_dir: Path,
    prune: list[dict[str, Any]],
    moved: list[tuple[Path, Path]],
    manifest: dict[str, Any],
    exc: OSError,
) -> int:
    rollback_errors: list[str] = []
    rolled_back = 0
    for item in prune:
        s = projects_dir / item["file"]
        d = batch_dir / item["file"]
        if os.path.lexists(s) and os.path.lexists(d):
            try:
                d.unlink()
            except OSError as cleanup_exc:
                rollback_errors.append(f"unlink {d.name}: {cleanup_exc}")
    for orig_src, archived_dst in reversed(moved):
        if os.path.lexists(archived_dst) and not os.path.lexists(orig_src):
            try:
                shutil.move(str(archived_dst), str(orig_src))
                rolled_back += 1
            except OSError as rb_exc:
                rollback_errors.append(f"restore {archived_dst.name}: {rb_exc}")
    remaining = (
        {p.name for p in batch_dir.iterdir() if p.name != "manifest.json" and not p.name.startswith(".manifest_tmp_")}
        if batch_dir.is_dir()
        else set()
    )
    if not remaining and not rollback_errors:
        shutil.rmtree(batch_dir, ignore_errors=True)
    elif batch_dir.is_dir():
        partial_manifest = {
            **manifest,
            "status": "partial_failure",
            "error": str(exc),
            "rollback_errors": rollback_errors,
            "pruned_count": len(remaining),
            "pruned": [it for it in prune if it["file"] in remaining],
        }
        tmp_manifest = batch_dir / f".manifest_tmp_{os.getpid()}.json"
        try:
            tmp_manifest.write_text(
                json.dumps(partial_manifest, indent=2) + "\n", encoding="utf-8"
            )
            os.replace(str(tmp_manifest), str(batch_dir / "manifest.json"))
        except OSError:
            if os.path.lexists(tmp_manifest):
                try:
                    tmp_manifest.unlink()
                except OSError:
                    pass
    return rolled_back


def _create_batch_dir(archive_dir: Path, now: float) -> Path:
    try:
        archive_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise RuntimeError(f"Failed creating archive directory {archive_dir}: {exc}") from exc
    base_stamp = dt.datetime.fromtimestamp(now).strftime("%Y%m%d_%H%M%S")
    suffix = 0
    while True:
        name = base_stamp if suffix == 0 else f"{base_stamp}_{suffix}"
        candidate = archive_dir / name
        try:
            candidate.mkdir(parents=False, exist_ok=False)
            return candidate
        except FileExistsError:
            suffix += 1
        except OSError as exc:
            raise RuntimeError(f"Failed creating batch directory {candidate}: {exc}") from exc


def apply_prune(
    *,
    projects_dir: Path,
    archive_dir: Path,
    log_file: Path,
    keep: list[dict[str, Any]],
    prune: list[dict[str, Any]],
    purge_archive_days: float,
    now_ts: float | None = None,
) -> dict[str, Any]:
    """Move `prune` files into a timestamped archive batch and optionally purge expired batches."""
    purge_days = _require_nonneg_finite(purge_archive_days, "--purge-archive-days")
    now = time.time() if now_ts is None else float(now_ts)
    if not math.isfinite(now):
        raise RuntimeError(f"Refusing to run: invalid timestamp {now_ts!r}")

    batch_dir = _create_batch_dir(archive_dir, now) if prune else None
    batch_name = batch_dir.name if batch_dir else None

    if batch_dir is not None:
        manifest = {
            "created_at_iso": dt.datetime.fromtimestamp(now, tz=dt.timezone.utc).isoformat(),
            "projects_dir": str(projects_dir),
            "keep_count": len(keep),
            "pruned_count": len(prune),
            "pruned": prune,
        }
        try:
            (batch_dir / "manifest.json").write_text(
                json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
            )
        except OSError as exc:
            shutil.rmtree(batch_dir, ignore_errors=True)
            raise RuntimeError(f"Failed initializing archive batch {batch_name}: {exc}") from exc

        moved: list[tuple[Path, Path]] = []
        try:
            for item in prune:
                src = projects_dir / item["file"]
                dst = batch_dir / item["file"]
                if os.path.lexists(src) and src.is_symlink():
                    raise OSError(f"Refusing to archive symlink {src}")
                shutil.move(str(src), str(dst))
                moved.append((src, dst))
        except OSError as exc:
            rolled_back = _rollback_partial_batch(batch_dir, projects_dir, prune, moved, manifest, exc)
            try:
                _append_log(log_file, f"apply_error batch={batch_name} rolled_back={rolled_back} error={exc}")
            except OSError:
                pass
            raise RuntimeError(f"Prune batch {batch_name} failed and rolled back: {exc}") from exc

    purged_batches = _purge_old_archives(archive_dir, purge_days, now)
    summary = {
        "mode": "apply",
        "total": len(keep) + len(prune),
        "keep": len(keep),
        "pruned": len(prune),
        "archive_batch": str(batch_dir) if batch_dir else None,
        "batch_name": batch_name,
        "purged_old_batches": purged_batches,
    }
    _append_log(
        log_file,
        f"apply total={summary['total']} keep={summary['keep']} pruned={summary['pruned']} "
        f"batch={batch_name or 'none'} purged_old={len(purged_batches)}",
    )
    return summary


def _stage_and_replace_files(to_restore: list[Path], projects_dir: Path, batch_name: str) -> None:
    staged: list[tuple[Path, Path, Path]] = []
    pid = os.getpid()
    try:
        for idx, src in enumerate(to_restore):
            dst = projects_dir / src.name
            tmp_dst = projects_dir / f".restore_tmp_{pid}_{idx}_{src.name}.part"
            staged.append((src, tmp_dst, dst))
            shutil.copy2(str(src), str(tmp_dst))
        for src, tmp_dst, dst in staged:
            os.replace(str(tmp_dst), str(dst))
            src.unlink()
    except OSError as exc:
        for _, tmp_dst, _ in staged:
            if os.path.lexists(tmp_dst):
                try:
                    tmp_dst.unlink()
                except OSError:
                    pass
        raise RuntimeError(f"Failed restoring batch {batch_name}: {exc}") from exc


def restore_batch(
    *,
    batch_name: str,
    projects_dir: Path,
    archive_dir: Path,
    log_file: Path,
    force: bool,
) -> dict[str, Any]:
    """Restore archived project `.json` files from `<archive_dir>/<batch_name>`."""
    if not BATCH_DIR_RE.match(batch_name):
        raise RuntimeError(f"Invalid batch name: {batch_name!r}")
    batch_dir = archive_dir / batch_name
    if batch_dir.is_symlink() or not batch_dir.is_dir():
        raise RuntimeError(f"Archive batch does not exist: {batch_dir}")

    entries = sorted(batch_dir.iterdir())
    symlink_entries = [p.name for p in entries if p.suffix == ".json" and p.is_symlink()]
    if symlink_entries:
        raise RuntimeError(f"Refusing to restore batch containing symlinks (e.g. {symlink_entries[0]})")

    to_restore = [
        p for p in entries
        if p.is_file() and not p.is_symlink() and p.suffix == ".json" and p.name != "manifest.json"
    ]
    projects_dir.mkdir(parents=True, exist_ok=True)
    dir_collisions = [
        p.name for p in to_restore
        if (projects_dir / p.name).is_dir() and not (projects_dir / p.name).is_symlink()
    ]
    if dir_collisions:
        raise RuntimeError(f"Restore collision with directory in projects_dir (e.g. {dir_collisions[0]})")

    if not force:
        collisions = [p.name for p in to_restore if os.path.lexists(projects_dir / p.name)]
        if collisions:
            raise RuntimeError(
                f"Restore collision ({len(collisions)} files already exist, e.g. {collisions[0]}); pass --force to overwrite"
            )

    _stage_and_replace_files(to_restore, projects_dir, batch_name)
    _append_log(log_file, f"restore batch={batch_name} restored={len(to_restore)} force={force}")
    return {
        "mode": "restore",
        "batch_name": batch_name,
        "restored": len(to_restore),
        "projects_dir": str(projects_dir),
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Reversibly archive empty/duplicate Antigravity CLI ghost projects."
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="Preview changes without modifying files (default).")
    mode.add_argument("--apply", action="store_true", help="Move matched ghost projects to the archive directory.")
    mode.add_argument("--restore", metavar="BATCH", help="Restore an archived batch directory back to projects dir.")

    parser.add_argument("--min-age-hours", type=float, default=24.0, help="Skip files newer than this many hours (default: 24.0).")
    parser.add_argument("--purge-archive-days", type=float, default=90.0, help="Delete archived batches older than N days on --apply (0 disables, default: 90).")
    parser.add_argument("--force", action="store_true", help="Overwrite existing project JSONs during --restore.")
    parser.add_argument("--projects-dir", type=Path, default=DEFAULT_PROJECTS_DIR)
    parser.add_argument("--db-path", type=Path, default=DEFAULT_DB_PATH)
    parser.add_argument("--config-dir", type=Path, default=DEFAULT_CONFIG_DIR)
    parser.add_argument("--archive-dir", type=Path, default=DEFAULT_ARCHIVE_DIR)
    parser.add_argument("--log-file", type=Path, default=DEFAULT_LOG_FILE)
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        if args.restore:
            result = restore_batch(
                batch_name=args.restore,
                projects_dir=args.projects_dir,
                archive_dir=args.archive_dir,
                log_file=args.log_file,
                force=args.force,
            )
            if args.as_json:
                print(json.dumps(result, indent=2))
            else:
                print(f"Restored {result['restored']} files from batch {result['batch_name']} into {result['projects_dir']}")
            return 0

        keep, prune = classify_projects(
            projects_dir=args.projects_dir,
            db_path=args.db_path,
            config_dir=args.config_dir,
            min_age_hours=args.min_age_hours,
        )

        if args.apply:
            result = apply_prune(
                projects_dir=args.projects_dir,
                archive_dir=args.archive_dir,
                log_file=args.log_file,
                keep=keep,
                prune=prune,
                purge_archive_days=args.purge_archive_days,
            )
            if args.as_json:
                print(json.dumps(result, indent=2))
            else:
                print(
                    f"Applied prune: total={result['total']} keep={result['keep']} "
                    f"pruned={result['pruned']} batch={result['archive_batch'] or 'none'} "
                    f"purged_old={len(result['purged_old_batches'])}"
                )
            return 0

        summary = {
            "mode": "dry-run",
            "total": len(keep) + len(prune),
            "keep": len(keep),
            "prune": len(prune),
            "kept_projects": [{"id": k["id"], "name": k.get("name", ""), "reason": k["reason"]} for k in keep],
        }
        if args.as_json:
            print(json.dumps(summary, indent=2))
        else:
            print(f"Dry-run: total={summary['total']} keep={summary['keep']} prune={summary['prune']}")
            for k in summary["kept_projects"]:
                print(f"  KEEP  {k['id']}  {k['name']!r}  ({k['reason']})")
        return 0
    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
