"""Tests for scripts/unpushed_work.py on throwaway repositories; no network."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "unpushed_work.py"
ENV = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
       "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_GLOBAL": os.devnull}


def git(cwd, *args):
    subprocess.run(["git", *args], cwd=cwd, env=ENV, check=True, capture_output=True)


class UnpushedWorkTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve() / "home"
        remote = Path(self.tmp.name).resolve() / "remote.git"
        git(self.tmp.name, "init", "-q", "--bare", "-b", "main", str(remote))
        self.repo = self.root / "vb190" / "wt"
        self.repo.mkdir(parents=True)
        git(self.repo, "init", "-q", "-b", "main")
        git(self.repo, "remote", "add", "origin", str(remote))
        (self.repo / "a.txt").write_text("a\n")
        git(self.repo, "add", "a.txt")
        git(self.repo, "commit", "-q", "-m", "a")
        git(self.repo, "push", "-q", "-u", "origin", "main")

    def tearDown(self):
        self.tmp.cleanup()

    def run_script(self):
        out = subprocess.run([sys.executable, str(SCRIPT), "--root", str(self.root)],
                             capture_output=True, text=True, env=ENV)
        return out.returncode, out.stdout

    def test_clean_machine_prints_nothing(self):
        self.assertEqual(self.run_script(), (0, ""))

    def test_unpushed_commit_and_uncommitted_change(self):
        (self.repo / "b.txt").write_text("b\n")
        git(self.repo, "add", "b.txt")
        git(self.repo, "commit", "-q", "-m", "b")
        (self.repo / "a.txt").write_text("changed\n")
        code, out = self.run_script()
        self.assertEqual(code, 1)
        self.assertIn(f"{self.repo}: 1 uncommitted change(s); 1 commit(s) on no remote", out)

    def test_worktree_commit_on_unpushed_branch(self):
        wt = self.root / ".codex" / "worktrees" / "x1" / "wt"
        git(self.repo, "worktree", "add", "-q", "-b", "codex/x1", str(wt))
        (wt / "c.txt").write_text("c\n")
        git(wt, "add", "c.txt")
        git(wt, "commit", "-q", "-m", "c")
        code, out = self.run_script()
        self.assertEqual(code, 1)
        self.assertIn(f"{wt}: 1 commit(s) on no remote", out)

    def test_loose_files_beside_a_checkout(self):
        pack = self.root / "vb190" / "qa_pack6j"
        pack.mkdir()
        (pack / "QUESTION.md").write_text("q\n")
        code, out = self.run_script()
        self.assertEqual(code, 1)
        self.assertIn(f"{self.root / 'vb190'}: 1 file(s) changed in 3 days outside any repository", out)
        self.assertIn(str(pack / "QUESTION.md"), out)


if __name__ == "__main__":
    unittest.main()
