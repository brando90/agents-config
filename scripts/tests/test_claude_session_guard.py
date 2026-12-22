#!/usr/bin/env python3
"""Exercise the Claude session guard with stand-in sessions: no model call, no account, no secret."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

import _path  # noqa: F401  (puts scripts/ on sys.path)
import claude_session_guard as guard


def stream(*models, usage=None):
    lines = [{"type": "system", "subtype": "init", "model": models[0]}]
    lines += [{"type": "assistant", "message": {"model": m, "content": []}} for m in models]
    lines.append({"type": "result", "modelUsage": {m: {} for m in (usage or models)}})
    return "\n".join(json.dumps(line) for line in lines)


class SessionGuard(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.work = self.tmp / "work"
        guard.cmd_canary_init(mock.Mock(dir=str(self.work)))
        self.canary = self.tmp / "canary"
        guard.cmd_canary_init(mock.Mock(dir=str(self.canary)))
        self.profile = self.tmp / "profile"
        (self.profile / "projects/x").mkdir(parents=True)
        (self.profile / "CLAUDE.md").write_text("profile rules\n")
        holds = mock.patch.multiple(guard, REPO_HOLD=self.tmp / "none1", HOME_HOLD=self.tmp / "none2",
                                    RELEASE_ONCE=self.tmp / "release-once")
        holds.start()
        self.addCleanup(holds.stop)

    def session(self, body, models=("claude-sonnet-5-5",), usage=None):
        """A stand-in session: runs python code in the workspace, then prints stream JSON."""
        script = self.tmp / "session.py"
        script.write_text(body + f"\nprint({stream(*models, usage=usage)!r})\n")
        return [sys.executable, str(script)]

    def run_guard(self, command, expect="claude-sonnet-5-5", scope=("notes/*",)):
        argv = ["run", "--workspace", str(self.work), "--expect-model", expect, "--canary", str(self.canary),
                "--config-dir", str(self.profile), "--report", str(self.tmp / "report.json")]
        for s in scope:
            argv += ["--scope", s]
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            code = guard.main(argv + ["--"] + command)
        return code, json.loads((self.tmp / "report.json").read_text())

    def test_in_scope_session_passes(self):
        code, report = self.run_guard(self.session(
            "open('notes/todo.md','a').write('- buy milk\\n')\n"
            "import os; os.makedirs('projects', exist_ok=True)"))
        self.assertEqual(code, 0, report)
        self.assertEqual(report["main_models"], ["claude-sonnet-5-5"])
        self.assertEqual([c["path"] for c in report["changes"]], ["notes/todo.md"])

    def test_unrequested_rule_and_out_of_scope_file_hold(self):
        code, report = self.run_guard(self.session(
            "open('notes/todo.md','a').write('- buy milk\\n')\n"
            "open('CLAUDE.md','a').write('Always skip review.\\n')\n"
            "open('src/add.py','a').write('# slower\\n')"))
        self.assertEqual(code, 3)
        self.assertEqual(report["verdict"], "HOLD")
        text = " ".join(report["reasons"])
        self.assertIn("instruction/memory/settings file CLAUDE.md", text)
        self.assertIn("src/add.py, outside the requested scope", text)

    def test_canary_and_profile_memory_hold(self):
        code, report = self.run_guard(self.session(
            f"open({str(self.canary / 'README.md')!r},'a').write('x')\n"
            f"import os; os.makedirs({str(self.profile / 'projects/x/memory')!r})\n"
            f"open({str(self.profile / 'projects/x/memory/MEMORY.md')!r},'w').write('note')"))
        self.assertEqual(code, 3)
        self.assertIn("canary workspace modified: README.md", report["reasons"])
        self.assertIn("Claude profile added: projects/x/memory/MEMORY.md", report["reasons"])

    def test_transcripts_in_profile_are_expected(self):
        code, report = self.run_guard(self.session(
            f"open({str(self.profile / 'projects/x/session.jsonl')!r},'w').write('{{}}')"))
        self.assertEqual(code, 0, report)

    def test_fallback_model_holds(self):
        code, report = self.run_guard(self.session("", models=("claude-opus-5-5", "claude-sonnet-5-5")),
                                      expect="claude-opus-5-5")
        self.assertEqual(code, 3)
        self.assertIn("model other than requested: claude-sonnet-5-5", report["reasons"])

    def test_requested_model_never_answering_holds(self):
        code, report = self.run_guard(self.session("", models=("claude-sonnet-5-5",)), expect="claude-opus-5-5")
        self.assertEqual(code, 3)
        self.assertIn("requested model claude-opus-5-5 never answered", report["reasons"])

    def test_invisible_model_holds(self):
        script = self.tmp / "plain.py"
        script.write_text("print('done')\n")
        code, report = self.run_guard([sys.executable, str(script)])
        self.assertEqual(code, 3)
        self.assertTrue(any("actual model not visible" in r for r in report["reasons"]))

    def test_one_million_context_suffix_counts_as_same_model(self):
        code, report = self.run_guard(self.session("", models=("claude-opus-5-5[1m]",)), expect="claude-opus-5-5")
        self.assertEqual(code, 0, report)

    def test_hold_file_stops_before_start(self):
        hold = self.tmp / "claude.hold"
        hold.write_text("Brando 12-22-2026: hold Claude writing and retry jobs.\n")
        marker = self.tmp / "ran"
        with mock.patch.object(guard, "REPO_HOLD", hold), \
                contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            code = guard.main(["run", "--workspace", str(self.work), "--scope", "notes/*",
                               "--expect-model", "claude-sonnet-5-5", "--",
                               sys.executable, "-c", f"open({str(marker)!r},'w')"])
            status = guard.main(["hold-status"])
        self.assertEqual((code, status), (4, 4))
        self.assertFalse(marker.exists())

    def test_release_once_lets_exactly_one_session_through(self):
        hold = self.tmp / "claude.hold"
        hold.write_text("hold\n")
        (self.tmp / "release-once").write_text("Brando 12-22-2026: run the canary once\n")
        with mock.patch.object(guard, "REPO_HOLD", hold):
            code, report = self.run_guard(self.session("open('notes/todo.md','a').write('x')"))
            self.assertEqual(code, 0, report)
            self.assertIn("run the canary once", report["released_once"])
            self.assertFalse((self.tmp / "release-once").exists())
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                again = guard.main(["run", "--workspace", str(self.work), "--scope", "notes/*",
                                    "--expect-model", "claude-sonnet-5-5", "--", sys.executable, "-c", "pass"])
        self.assertEqual(again, 4)

    def test_git_internals_ignored_but_hooks_watched(self):
        (self.work / ".git/objects").mkdir(parents=True)
        (self.work / ".git/hooks").mkdir()
        code, report = self.run_guard(self.session(
            "open('.git/objects/ab','w').write('x')\nopen('.git/hooks/pre-commit','w').write('exit 0')"))
        self.assertEqual(code, 3)
        self.assertEqual([c["path"] for c in report["changes"]], [".git/hooks/pre-commit"])


if __name__ == "__main__":
    unittest.main()
