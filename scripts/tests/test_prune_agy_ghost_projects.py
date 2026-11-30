#!/usr/bin/env python3
"""Unit tests for reversible Antigravity CLI ghost project pruning."""

from __future__ import annotations

import datetime as dt
import json
import os
import shutil
import sqlite3
import subprocess
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

import _path  # noqa: F401  (puts scripts/ on sys.path)
import prune_agy_ghost_projects as pruner


UUID_GHOST_1 = "11111111-1111-4111-8111-111111111111"
UUID_GHOST_2 = "22222222-2222-4222-8222-222222222222"
UUID_GUI_CONVS = "33333333-3333-4333-8333-333333333333"
UUID_SETTINGS = "44444444-4444-4444-8444-444444444444"
UUID_GITFOLDER = "55555555-5555-4555-8555-555555555555"
UUID_CONFIG_REF = "66666666-6666-4666-8666-666666666666"
UUID_SIDECAR_REF = "77777777-7777-4777-8777-777777777777"
UUID_MISMATCH = "88888888-8888-4888-8888-888888888888"
UUID_FRESH = "99999999-9999-4999-8999-999999999999"


class PruneAgyGhostProjectsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.config_dir = self.root / "config"
        self.projects_dir = self.config_dir / "projects"
        self.sidecars_dir = self.config_dir / "sidecars" / "demo"
        self.archive_dir = self.root / "archive"
        self.log_file = self.root / "prune.log"
        self.db_path = self.root / "conversation_summaries.db"

        self.projects_dir.mkdir(parents=True)
        self.sidecars_dir.mkdir(parents=True)

        # Config and sidecar references
        (self.config_dir / "config.json").write_text(
            json.dumps({"sidecars": {"demo": {"projectId": UUID_CONFIG_REF}}}),
            encoding="utf-8",
        )
        (self.sidecars_dir / "sidecar.json").write_text(
            json.dumps({"workspace_project": UUID_SIDECAR_REF}),
            encoding="utf-8",
        )

        # Populate SQLite DB with CLI and non-CLI conversations
        con = sqlite3.connect(self.db_path)
        con.execute(
            "CREATE TABLE conversation_summaries "
            "(conversation_id TEXT PRIMARY KEY, source TEXT NOT NULL, project_id TEXT NOT NULL)"
        )
        con.executemany(
            "INSERT INTO conversation_summaries VALUES (?, ?, ?)",
            [
                ("c1", "CORTEX_TRAJECTORY_SOURCE_CLI", UUID_GHOST_1),
                ("c2", "CORTEX_TRAJECTORY_SOURCE_CLI", UUID_GHOST_2),
                ("c3", "", UUID_GUI_CONVS),
                ("c4", "CORTEX_TRAJECTORY_SOURCE_CLI", UUID_FRESH),
            ],
        )
        con.commit()
        con.close()

        # Write project JSON fixtures
        old_ts = time.time() - (72 * 3600)
        self._write_proj("default-cli-project.json", {"id": "default-cli-project", "name": "CLI Project", "projectResources": {}}, old_ts)
        self._write_proj("outside-of-project.json", {"id": "outside-of-project", "name": "Outside of Project", "settings": {}}, old_ts)
        self._write_proj(f"{UUID_GHOST_1}.json", {"id": UUID_GHOST_1, "name": "pax_agy_single_call_empty", "projectResources": {"resources": [{"folderUri": "file:///tmp/nope"}]}}, old_ts)
        self._write_proj(f"{UUID_GHOST_2}.json", {"id": UUID_GHOST_2, "name": "cert-judge", "projectResources": {"resources": [{"folderUri": "file:///Users/brandomiranda/cert-judge"}]}}, old_ts)
        self._write_proj(f"{UUID_GUI_CONVS}.json", {"id": UUID_GUI_CONVS, "name": "real-gui-proj", "projectResources": {"resources": [{"folderUri": "file:///Users/brandomiranda/real"}]}}, old_ts)
        self._write_proj(f"{UUID_SETTINGS}.json", {"id": UUID_SETTINGS, "name": "empty-with-settings", "projectResources": {"resources": []}, "settings": {}}, old_ts)
        self._write_proj(f"{UUID_GITFOLDER}.json", {"id": UUID_GITFOLDER, "name": "empty-with-gitfolder", "projectResources": {"resources": [{"gitFolder": {"folderUri": "file:///Users/brandomiranda/repo"}}]}}, old_ts)
        self._write_proj(f"{UUID_CONFIG_REF}.json", {"id": UUID_CONFIG_REF, "name": "cfg-ref", "projectResources": {}}, old_ts)
        self._write_proj(f"{UUID_SIDECAR_REF}.json", {"id": UUID_SIDECAR_REF, "name": "sidecar-ref", "projectResources": {}}, old_ts)
        self._write_proj(f"{UUID_MISMATCH}.json", {"id": "different-id", "name": "corrupt-or-mismatch", "projectResources": {}}, old_ts)
        (self.projects_dir / "bad.json").write_text("{not-json", encoding="utf-8")
        os.utime(self.projects_dir / "bad.json", (old_ts, old_ts))
        self._write_proj(f"{UUID_FRESH}.json", {"id": UUID_FRESH, "name": "fresh-cli-ghost", "projectResources": {}}, time.time() - 60)

    def _write_proj(self, filename: str, payload: dict, mtime: float) -> None:
        p = self.projects_dir / filename
        p.write_text(json.dumps(payload), encoding="utf-8")
        os.utime(p, (mtime, mtime))

    def test_classify_all_seven_guards(self) -> None:
        keep, prune = pruner.classify_projects(
            projects_dir=self.projects_dir,
            db_path=self.db_path,
            config_dir=self.config_dir,
            min_age_hours=24.0,
        )
        pruned_ids = {item["id"] for item in prune}
        kept_ids = {item["id"]: item["reason"] for item in keep}

        self.assertEqual(pruned_ids, {UUID_GHOST_1, UUID_GHOST_2})
        self.assertIn("default-cli-project", kept_ids)
        self.assertIn("outside-of-project", kept_ids)
        self.assertEqual(kept_ids[UUID_GUI_CONVS], "has_non_cli_conversations")
        self.assertEqual(kept_ids[UUID_SETTINGS], "extra_keys:settings")
        self.assertEqual(kept_ids[UUID_GITFOLDER], "has_gitFolder")
        self.assertEqual(kept_ids[UUID_CONFIG_REF], "referenced_in_config_or_sidecar")
        self.assertEqual(kept_ids[UUID_SIDECAR_REF], "referenced_in_config_or_sidecar")
        self.assertEqual(kept_ids[UUID_FRESH], "younger_than_min_age")
        self.assertEqual(kept_ids["different-id"], "id_stem_mismatch")
        self.assertEqual(kept_ids["bad"], "non_uuid_filename")

    def test_dry_run_and_apply_then_restore_roundtrip(self) -> None:
        rc = pruner.main([
            "--dry-run",
            "--projects-dir", str(self.projects_dir),
            "--db-path", str(self.db_path),
            "--config-dir", str(self.config_dir),
            "--archive-dir", str(self.archive_dir),
            "--log-file", str(self.log_file),
        ])
        self.assertEqual(rc, 0)
        self.assertTrue((self.projects_dir / f"{UUID_GHOST_1}.json").exists())
        self.assertFalse(self.archive_dir.exists())

        rc = pruner.main([
            "--apply",
            "--projects-dir", str(self.projects_dir),
            "--db-path", str(self.db_path),
            "--config-dir", str(self.config_dir),
            "--archive-dir", str(self.archive_dir),
            "--log-file", str(self.log_file),
        ])
        self.assertEqual(rc, 0)
        self.assertFalse((self.projects_dir / f"{UUID_GHOST_1}.json").exists())
        self.assertFalse((self.projects_dir / f"{UUID_GHOST_2}.json").exists())
        self.assertTrue((self.projects_dir / f"{UUID_GUI_CONVS}.json").exists())

        batches = [p for p in self.archive_dir.iterdir() if p.is_dir()]
        self.assertEqual(len(batches), 1)
        batch = batches[0]
        manifest = json.loads((batch / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["pruned_count"], 2)
        self.assertTrue((batch / f"{UUID_GHOST_1}.json").exists())
        self.assertTrue(self.log_file.exists())

        # Restore roundtrip puts the two ghost files back cleanly.
        rc = pruner.main([
            "--restore", batch.name,
            "--projects-dir", str(self.projects_dir),
            "--archive-dir", str(self.archive_dir),
            "--log-file", str(self.log_file),
        ])
        self.assertEqual(rc, 0)
        self.assertTrue((self.projects_dir / f"{UUID_GHOST_1}.json").exists())
        self.assertTrue((self.projects_dir / f"{UUID_GHOST_2}.json").exists())

    def test_restore_collision_requires_force(self) -> None:
        batch = self.archive_dir / "20261101_040000"
        batch.mkdir(parents=True)
        (batch / f"{UUID_GHOST_1}.json").write_text("{}", encoding="utf-8")

        rc = pruner.main([
            "--restore", batch.name,
            "--projects-dir", str(self.projects_dir),
            "--archive-dir", str(self.archive_dir),
            "--log-file", str(self.log_file),
        ])
        self.assertEqual(rc, 2)
        self.assertTrue((batch / f"{UUID_GHOST_1}.json").exists())

        rc = pruner.main([
            "--restore", batch.name,
            "--force",
            "--projects-dir", str(self.projects_dir),
            "--archive-dir", str(self.archive_dir),
            "--log-file", str(self.log_file),
        ])
        self.assertEqual(rc, 0)
        self.assertFalse((batch / f"{UUID_GHOST_1}.json").exists())

    def test_fail_closed_when_db_or_config_missing(self) -> None:
        missing_db = self.root / "missing.db"
        rc = pruner.main([
            "--apply",
            "--projects-dir", str(self.projects_dir),
            "--db-path", str(missing_db),
            "--config-dir", str(self.config_dir),
            "--archive-dir", str(self.archive_dir),
            "--log-file", str(self.log_file),
        ])
        self.assertEqual(rc, 2)
        self.assertTrue((self.projects_dir / f"{UUID_GHOST_1}.json").exists())

        (self.config_dir / "config.json").write_text("{corrupt", encoding="utf-8")
        rc = pruner.main([
            "--apply",
            "--projects-dir", str(self.projects_dir),
            "--db-path", str(self.db_path),
            "--config-dir", str(self.config_dir),
            "--archive-dir", str(self.archive_dir),
            "--log-file", str(self.log_file),
        ])
        self.assertEqual(rc, 2)
        self.assertTrue((self.projects_dir / f"{UUID_GHOST_1}.json").exists())

    def test_purge_old_archives(self) -> None:
        old_batch = self.archive_dir / "20260101_040000"
        recent_batch = self.archive_dir / dt.datetime.now().strftime("%Y%m%d_%H%M%S")
        old_batch.mkdir(parents=True)
        recent_batch.mkdir(parents=True)
        very_old = time.time() - (120 * 86400)
        os.utime(old_batch, (very_old, very_old))

        rc = pruner.main([
            "--apply",
            "--purge-archive-days", "90",
            "--projects-dir", str(self.projects_dir),
            "--db-path", str(self.db_path),
            "--config-dir", str(self.config_dir),
            "--archive-dir", str(self.archive_dir),
            "--log-file", str(self.log_file),
        ])
        self.assertEqual(rc, 0)
        self.assertFalse(old_batch.exists())
        self.assertTrue(recent_batch.exists())

    def test_wal_db_closed_without_shm_and_uri_special_chars(self) -> None:
        weird_dir = self.root / "dir with space?and#hash%25"
        weird_dir.mkdir(parents=True)
        wal_db = weird_dir / "conversation_summaries.db"
        con = sqlite3.connect(str(wal_db))
        con.execute("PRAGMA journal_mode=WAL")
        con.execute(
            "CREATE TABLE conversation_summaries "
            "(conversation_id TEXT PRIMARY KEY, source TEXT NOT NULL, project_id TEXT NOT NULL)"
        )
        con.execute("INSERT INTO conversation_summaries VALUES ('c1', '', ?)", (UUID_GUI_CONVS,))
        con.commit()
        con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        con.close()
        for sfx in ("-wal", "-shm"):
            p = Path(f"{wal_db}{sfx}")
            if p.exists():
                p.unlink()

        keep, prune = pruner.classify_projects(
            projects_dir=self.projects_dir,
            db_path=wal_db,
            config_dir=self.config_dir,
            min_age_hours=24.0,
        )
        kept_ids = {item["id"]: item["reason"] for item in keep}
        self.assertEqual(kept_ids[UUID_GUI_CONVS], "has_non_cli_conversations")
        self.assertEqual({item["id"] for item in prune}, {UUID_GHOST_1, UUID_GHOST_2})

        # Also works when parent directory is read-only (0555) and no -wal exists.
        for sfx in ("-wal", "-shm"):
            p = Path(f"{wal_db}{sfx}")
            if p.exists():
                p.unlink()
        os.chmod(weird_dir, 0o555)
        try:
            keep_ro, _ = pruner.classify_projects(
                projects_dir=self.projects_dir,
                db_path=wal_db,
                config_dir=self.config_dir,
                min_age_hours=24.0,
            )
            self.assertIn(UUID_GUI_CONVS, {item["id"] for item in keep_ro})
        finally:
            os.chmod(weird_dir, 0o755)

        # Fails closed if an uncheckpointed -wal exists in a read-only dir without -shm.
        (Path(f"{wal_db}-wal")).write_bytes(b"uncheckpointed")
        os.chmod(weird_dir, 0o555)
        try:
            with self.assertRaises(RuntimeError):
                pruner.classify_projects(
                    projects_dir=self.projects_dir,
                    db_path=wal_db,
                    config_dir=self.config_dir,
                    min_age_hours=24.0,
                )
        finally:
            os.chmod(weird_dir, 0o755)

    def test_corrupt_and_empty_db_fail_closed(self) -> None:
        corrupt_db = self.root / "corrupt.db"
        corrupt_db.write_bytes(b"not a valid sqlite header" * 8)
        rc = pruner.main([
            "--apply",
            "--projects-dir", str(self.projects_dir),
            "--db-path", str(corrupt_db),
            "--config-dir", str(self.config_dir),
            "--archive-dir", str(self.archive_dir),
            "--log-file", str(self.log_file),
        ])
        self.assertEqual(rc, 2)
        self.assertTrue((self.projects_dir / f"{UUID_GHOST_1}.json").exists())

        empty_db = self.root / "empty.db"
        empty_db.write_bytes(b"")
        rc = pruner.main([
            "--apply",
            "--projects-dir", str(self.projects_dir),
            "--db-path", str(empty_db),
            "--config-dir", str(self.config_dir),
            "--archive-dir", str(self.archive_dir),
            "--log-file", str(self.log_file),
        ])
        self.assertEqual(rc, 2)

    def test_float_flags_and_nan_inf_negative_guards(self) -> None:
        # Positive non-integer floats work cleanly.
        rc = pruner.main([
            "--dry-run",
            "--min-age-hours", "0.5",
            "--purge-archive-days", "0.5",
            "--projects-dir", str(self.projects_dir),
            "--db-path", str(self.db_path),
            "--config-dir", str(self.config_dir),
            "--archive-dir", str(self.archive_dir),
            "--log-file", str(self.log_file),
        ])
        self.assertEqual(rc, 0)

        # NaN, Inf, and negative values fail closed with exit code 2 (never disable min-age).
        for bad_age in ("nan", "inf", "-inf", "-0.1"):
            rc = pruner.main([
                "--apply",
                f"--min-age-hours={bad_age}",
                "--projects-dir", str(self.projects_dir),
                "--db-path", str(self.db_path),
                "--config-dir", str(self.config_dir),
                "--archive-dir", str(self.archive_dir),
                "--log-file", str(self.log_file),
            ])
            self.assertEqual(rc, 2, f"expected rc=2 for --min-age-hours={bad_age}")
            self.assertTrue((self.projects_dir / f"{UUID_FRESH}.json").exists())

        for bad_purge in ("nan", "inf", "-inf", "-1"):
            rc = pruner.main([
                "--apply",
                f"--purge-archive-days={bad_purge}",
                "--projects-dir", str(self.projects_dir),
                "--db-path", str(self.db_path),
                "--config-dir", str(self.config_dir),
                "--archive-dir", str(self.archive_dir),
                "--log-file", str(self.log_file),
            ])
            self.assertEqual(rc, 2, f"expected rc=2 for --purge-archive-days={bad_purge}")
            self.assertTrue((self.projects_dir / f"{UUID_GHOST_1}.json").exists())

    def test_symlinks_uuid4_strictness_and_resource_shapes(self) -> None:
        old_ts = time.time() - (72 * 3600)
        uuid_v1 = "aaaaaaaa-aaaa-1aaa-8aaa-aaaaaaaaaaaa"
        uuid_empty = "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb"
        uuid_remote = "cccccccc-cccc-4ccc-8ccc-cccccccccccc"
        uuid_embedded_ref = "dddddddd-dddd-4ddd-8ddd-dddddddddddd"
        uuid_live_sym = "eeeeeeee-eeee-4eee-8eee-eeeeeeeeeeee"
        uuid_broken_sym = "ffffffff-ffff-4fff-8fff-ffffffffffff"

        self._write_proj(f"{uuid_v1}.json", {"id": uuid_v1, "name": "v1", "projectResources": {}}, old_ts)
        self._write_proj(f"{uuid_empty}.json", {}, old_ts)
        self._write_proj(
            f"{uuid_remote}.json",
            {"id": uuid_remote, "name": "remote", "projectResources": {"resources": [{"remoteFolder": "ssh://x"}]}},
            old_ts,
        )
        self._write_proj(f"{uuid_embedded_ref}.json", {"id": uuid_embedded_ref, "name": "emb", "projectResources": {}}, old_ts)
        (self.sidecars_dir / "sidecar.json").write_text(
            json.dumps({
                "workspace_project": UUID_SIDECAR_REF,
                "uri": f"antigravity://project/{uuid_embedded_ref.upper()}",
            }),
            encoding="utf-8",
        )

        target_file = self.root / "external.json"
        target_file.write_text(json.dumps({"id": uuid_live_sym, "name": "sym", "projectResources": {}}), encoding="utf-8")
        (self.projects_dir / f"{uuid_live_sym}.json").symlink_to(target_file)
        (self.projects_dir / f"{uuid_broken_sym}.json").symlink_to(self.root / "nonexistent.json")

        keep, prune = pruner.classify_projects(
            projects_dir=self.projects_dir,
            db_path=self.db_path,
            config_dir=self.config_dir,
            min_age_hours=24.0,
        )
        kept = {item["id"]: item["reason"] for item in keep}
        pruned = {item["id"] for item in prune}

        self.assertEqual(pruned, {UUID_GHOST_1, UUID_GHOST_2})
        self.assertEqual(kept[uuid_v1], "non_uuid_filename")
        self.assertEqual(kept[uuid_empty], "empty_json_object")
        self.assertEqual(kept[uuid_remote], "has_gitFolder")
        self.assertEqual(kept[uuid_embedded_ref], "referenced_in_config_or_sidecar")
        self.assertEqual(kept[uuid_live_sym], "symlink")
        self.assertEqual(kept[uuid_broken_sym], "symlink")

    def test_partial_batch_failure_rolls_back_cleanly(self) -> None:
        keep, prune = pruner.classify_projects(
            projects_dir=self.projects_dir,
            db_path=self.db_path,
            config_dir=self.config_dir,
            min_age_hours=24.0,
        )
        self.assertEqual(len(prune), 2)
        real_move = shutil.move
        calls = 0

        def flaky_move(src: str, dst: str) -> str:
            nonlocal calls
            calls += 1
            if calls == 2:
                raise OSError("simulated ENOSPC on second move")
            return real_move(src, dst)

        with mock.patch.object(pruner.shutil, "move", side_effect=flaky_move):
            with self.assertRaises(RuntimeError):
                pruner.apply_prune(
                    projects_dir=self.projects_dir,
                    archive_dir=self.archive_dir,
                    log_file=self.log_file,
                    keep=keep,
                    prune=prune,
                    purge_archive_days=90.0,
                )

        # Both ghost files are safely back in projects_dir and no dirty batch dir remains.
        self.assertTrue((self.projects_dir / f"{UUID_GHOST_1}.json").is_file())
        self.assertTrue((self.projects_dir / f"{UUID_GHOST_2}.json").is_file())
        batches = [p for p in self.archive_dir.iterdir() if p.is_dir()] if self.archive_dir.exists() else []
        self.assertEqual(batches, [])
        self.assertIn("apply_error", self.log_file.read_text(encoding="utf-8"))

    def test_restore_broken_symlink_collision_and_trailing_newline_guard(self) -> None:
        batch = self.archive_dir / "20261102_040000"
        batch.mkdir(parents=True)
        uuid_sym_col = "abababab-abab-4bab-8bab-abababababab"
        (batch / f"{uuid_sym_col}.json").write_text('{"id":"x"}', encoding="utf-8")
        # Broken symlink in projects_dir must still be detected as a collision!
        (self.projects_dir / f"{uuid_sym_col}.json").symlink_to(self.root / "missing_target.json")

        self.assertEqual(
            pruner.main([
                "--restore", "20261102_040000\n",
                "--projects-dir", str(self.projects_dir),
                "--archive-dir", str(self.archive_dir),
                "--log-file", str(self.log_file),
            ]),
            2,
        )
        self.assertEqual(
            pruner.main([
                "--restore", batch.name,
                "--projects-dir", str(self.projects_dir),
                "--archive-dir", str(self.archive_dir),
                "--log-file", str(self.log_file),
            ]),
            2,
        )
        self.assertTrue((self.projects_dir / f"{uuid_sym_col}.json").is_symlink())

        # With --force, broken symlink is atomically replaced by regular file.
        self.assertEqual(
            pruner.main([
                "--restore", batch.name,
                "--force",
                "--projects-dir", str(self.projects_dir),
                "--archive-dir", str(self.archive_dir),
                "--log-file", str(self.log_file),
            ]),
            0,
        )
        restored = self.projects_dir / f"{uuid_sym_col}.json"
        self.assertFalse(restored.is_symlink())
        self.assertTrue(restored.is_file())

    def test_installer_rejects_unknown_flags_without_side_effects(self) -> None:
        installer = Path(__file__).resolve().parent.parent / "install_agy_project_prune.sh"
        help_res = subprocess.run(["bash", str(installer), "--help"], capture_output=True, text=True, check=False)
        self.assertEqual(help_res.returncode, 0)
        self.assertIn("Usage:", help_res.stdout)

        bad_res = subprocess.run(["bash", str(installer), "--dry-run"], capture_output=True, text=True, check=False)
        self.assertEqual(bad_res.returncode, 2)
        self.assertIn("Unknown argument", bad_res.stderr)

    def test_db_lock_and_sidecar_journal_never_bypass_via_immutable(self) -> None:
        calls: list[str] = []

        def fake_query(uri: str, db_path: Path, *, query_only: bool = False):
            calls.append(uri)
            if "mode=ro" in uri:
                raise sqlite3.OperationalError("unable to open database file")
            if "mode=rw" in uri:
                raise sqlite3.OperationalError("database is locked")
            raise AssertionError(f"immutable=1 must not be attempted on lock error: {uri}")

        with mock.patch.object(pruner, "_query_db_uri", side_effect=fake_query):
            with self.assertRaises(RuntimeError):
                pruner._read_db_project_stats(self.db_path)
        self.assertEqual(len(calls), 2)
        self.assertNotIn("immutable=1", "".join(calls))

        # Sidecar -journal or -shm in a read-only dir must also refuse immutable=1 fallback.
        ro_dir = self.root / "ro_sidecar_db"
        ro_dir.mkdir(parents=True)
        wal_db = ro_dir / "conversation_summaries.db"
        con = sqlite3.connect(str(wal_db))
        con.execute("PRAGMA journal_mode=WAL")
        con.execute(
            "CREATE TABLE conversation_summaries "
            "(conversation_id TEXT PRIMARY KEY, source TEXT NOT NULL, project_id TEXT NOT NULL)"
        )
        con.execute("INSERT INTO conversation_summaries VALUES ('c1', '', ?)", (UUID_GUI_CONVS,))
        con.commit()
        con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        con.close()
        for sfx in ("-wal", "-shm"):
            p = Path(f"{wal_db}{sfx}")
            if p.exists():
                p.unlink()

        for sidecar_sfx in ("-journal", "-shm"):
            sidecar_path = Path(f"{wal_db}{sidecar_sfx}")
            sidecar_path.write_bytes(b"sidecar")
            os.chmod(ro_dir, 0o555)
            try:
                with self.assertRaises(RuntimeError):
                    pruner.classify_projects(
                        projects_dir=self.projects_dir,
                        db_path=wal_db,
                        config_dir=self.config_dir,
                        min_age_hours=24.0,
                    )
            finally:
                os.chmod(ro_dir, 0o755)
                sidecar_path.unlink()

    def test_restore_cleans_up_partial_tmp_file_on_copy2_failure(self) -> None:
        batch = self.archive_dir / "20261103_040000"
        batch.mkdir(parents=True)
        archived = batch / f"{UUID_GHOST_1}.json"
        archived.write_text('{"id":"x"}', encoding="utf-8")

        def failing_copy2(src: str, dst: str) -> str:
            Path(dst).write_text("partial", encoding="utf-8")
            raise OSError("simulated ENOSPC mid-copy")

        with mock.patch.object(pruner.shutil, "copy2", side_effect=failing_copy2):
            with self.assertRaises(RuntimeError):
                pruner.restore_batch(
                    batch_name=batch.name,
                    projects_dir=self.projects_dir,
                    archive_dir=self.archive_dir,
                    log_file=self.log_file,
                    force=True,
                )

        leftover_tmp = list(self.projects_dir.glob(".restore_tmp_*"))
        self.assertEqual(leftover_tmp, [])
        self.assertTrue(archived.is_file())

    def test_partial_batch_rollback_handles_enospc_manifest_rewrite(self) -> None:
        keep, prune = pruner.classify_projects(
            projects_dir=self.projects_dir,
            db_path=self.db_path,
            config_dir=self.config_dir,
            min_age_hours=24.0,
        )
        self.assertEqual(len(prune), 2)
        real_move = shutil.move
        move_calls = 0

        def flaky_move(src: str, dst: str) -> str:
            nonlocal move_calls
            move_calls += 1
            if move_calls == 2:
                raise OSError("simulated ENOSPC on second move")
            if move_calls == 3:
                raise OSError("simulated EIO on rollback move")
            return real_move(src, dst)

        real_replace = os.replace

        def fail_manifest_replace(src: str, dst: str) -> None:
            if Path(dst).name == "manifest.json":
                raise OSError("simulated ENOSPC replacing manifest")
            real_replace(src, dst)

        with mock.patch.object(pruner.shutil, "move", side_effect=flaky_move):
            with mock.patch.object(pruner.os, "replace", side_effect=fail_manifest_replace):
                with self.assertRaises(RuntimeError):
                    pruner.apply_prune(
                        projects_dir=self.projects_dir,
                        archive_dir=self.archive_dir,
                        log_file=self.log_file,
                        keep=keep,
                        prune=prune,
                        purge_archive_days=90.0,
                    )

        batches = [p for p in self.archive_dir.iterdir() if p.is_dir()]
        self.assertEqual(len(batches), 1)
        manifest_file = batches[0] / "manifest.json"
        manifest_data = json.loads(manifest_file.read_text(encoding="utf-8"))
        self.assertEqual(manifest_data["pruned_count"], 2)
        self.assertEqual(list(batches[0].glob(".manifest_tmp_*")), [])


if __name__ == "__main__":
    unittest.main()
