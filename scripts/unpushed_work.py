#!/usr/bin/env python3
"""List work that exists only on this machine (Hard Rule 2 handoff check).

Finds every git checkout and worktree under the given roots (default: home) and
prints each one with uncommitted changes or commits that no remote has. It also
lists recently changed files that sit beside a checkout but in no repository
(for example ~/vb190/qa_pack6j next to the ~/vb190/wt checkout), since a push
cannot carry them.

Prints nothing and exits 0 on a clean machine; prints one line per finding and
exits 1 otherwise. Reads only: no fetch, commit or push. "Unpushed" means not on
the remote-tracking refs as of the last fetch.

Usage:
  python3 ~/agents-config/scripts/unpushed_work.py
  python3 ~/agents-config/scripts/unpushed_work.py --root ~/vb190 --loose-days 7
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time
from pathlib import Path

SKIP_DIRS = {
    "Library", "Applications", "Pictures", "Music", "Movies", ".Trash",
    "node_modules", ".cache", ".npm", ".cargo", ".rustup", ".venv", "venv",
    "site-packages", "__pycache__", ".pyenv", ".conda", "miniconda3", "anaconda3",
}


def git(path: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(path), *args],
        capture_output=True, text=True, timeout=20,
    )
    return out.stdout if out.returncode == 0 else ""


def find_checkouts(roots: list[Path], max_depth: int, deadline: float) -> tuple[list[Path], bool]:
    """Return work-tree roots (a .git dir or .git file) and whether the scan finished."""
    found: list[Path] = []
    for root in roots:
        base_depth = len(root.parts)
        for dirpath, dirnames, filenames in os.walk(root):
            if time.monotonic() > deadline:
                return found, False
            here = Path(dirpath)
            if ".git" in dirnames or ".git" in filenames:
                found.append(here)
            depth = len(here.parts) - base_depth
            dirnames[:] = [
                d for d in dirnames
                if d != ".git" and d not in SKIP_DIRS and depth < max_depth
                and not os.path.islink(os.path.join(dirpath, d))
            ]
    return found, True


def worktrees(repo: Path) -> list[Path]:
    paths = []
    for line in git(repo, "worktree", "list", "--porcelain").splitlines():
        if line.startswith("worktree "):
            p = Path(line[len("worktree "):])
            if p.is_dir():
                paths.append(p)
    return paths


def check_checkout(path: Path) -> list[str]:
    issues = []
    changed = [l for l in git(path, "status", "--porcelain").splitlines() if l.strip()]
    if changed:
        issues.append(f"{len(changed)} uncommitted change(s)")
    # Commits on any local branch, or on a detached HEAD, that no remote-tracking ref has.
    local_only = set(git(path, "rev-list", "--branches", "--not", "--remotes").split())
    local_only |= set(git(path, "rev-list", "HEAD", "--not", "--remotes").split())
    if local_only:
        has_remote = bool(git(path, "remote").strip())
        issues.append(f"{len(local_only)} commit(s) on no remote" + ("" if has_remote else " (no remote set)"))
    return issues


def loose_files(project: Path, checkouts: set[Path], days: float, limit: int = 5) -> tuple[int, list[str]]:
    """Files changed in the last `days` under `project`, at most 3 levels down, in no checkout."""
    cutoff = time.time() - days * 86400
    count, examples = 0, []
    base_depth = len(project.parts)
    for dirpath, dirnames, filenames in os.walk(project):
        here = Path(dirpath)
        dirnames[:] = [
            d for d in dirnames
            if d not in SKIP_DIRS and not d.startswith(".") and (here / d) not in checkouts
            and len(here.parts) - base_depth < 3
        ]
        for name in filenames:
            if name.startswith("."):
                continue
            f = here / name
            try:
                if f.stat().st_mtime >= cutoff:
                    count += 1
                    if len(examples) < limit:
                        examples.append(str(f))
            except OSError:
                pass
    return count, examples


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", action="append", type=Path, help="folder to scan (repeatable; default: home)")
    ap.add_argument("--max-depth", type=int, default=6, help="folder depth below each root (default 6)")
    ap.add_argument("--loose-days", type=float, default=3, help="report loose files changed within this many days (0: off)")
    ap.add_argument("--budget", type=float, default=30, help="seconds before the scan stops and says so")
    args = ap.parse_args()

    home = Path.home().resolve()
    roots = [r.expanduser().resolve() for r in (args.root or [home])]
    deadline = time.monotonic() + args.budget
    found, finished = find_checkouts(roots, args.max_depth, deadline)

    checkouts: set[Path] = set()
    for path in found:
        checkouts.add(path.resolve())
        for wt in worktrees(path):
            checkouts.add(wt.resolve())

    lines = []
    for path in sorted(checkouts):
        issues = check_checkout(path)
        if issues:
            lines.append(f"{path}: " + "; ".join(issues))

    if args.loose_days > 0:
        # The folder that holds a checkout (~/vb190 for ~/vb190/wt), when it is not
        # itself a checkout, a root or a hidden folder.
        projects = set()
        for path in checkouts:
            parent = path.parent
            for root in roots:
                if parent != root and parent.is_relative_to(root) and parent not in checkouts \
                        and not any(part.startswith(".") for part in parent.relative_to(root).parts):
                    projects.add(parent)
        for project in sorted(projects):
            count, examples = loose_files(project, checkouts, args.loose_days)
            if count:
                lines.append(f"{project}: {count} file(s) changed in {args.loose_days:g} days outside any repository, e.g. " + ", ".join(examples))

    if not finished:
        lines.append(f"scan stopped after {args.budget:g} s; rerun with --root on the project folders")
    for line in lines:
        print(line)
    return 1 if lines else 0


if __name__ == "__main__":
    sys.exit(main())
