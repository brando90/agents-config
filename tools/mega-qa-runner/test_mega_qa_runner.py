#!/usr/bin/env python3
"""Tests for mega_qa_runner.py with fake seats (no real provider is called). Run: python3 test_mega_qa_runner.py"""
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import mega_qa_runner as m  # noqa: E402

BODY = "Finding detail with a file and a line. " * 20
SLOTS = m.SLOTS


def fake(code, stdin=False, **kw):
    form = {"label": "fake", "cmd": [sys.executable, "-c", code]}
    if stdin:
        form["stdin"] = True
    form.update(kw)
    return [form]


def ok_code(verdict="MERGE"):
    return "print(%r); print('VERDICT: %s')" % (BODY, verdict)


class Runner(unittest.TestCase):
    def setUp(self):  # fakes run python3; the provider-name check has its own test
        self.real_slot_exe = dict(m.SLOT_EXE)
        m.SLOT_EXE.update({k: ".*" for k in m.SLOT_EXE})

    def tearDown(self):
        m.SLOT_EXE.update(self.real_slot_exe)

    def run_runner(self, table, seats=None, timeout=5, prompt="Review this.", extra=()):
        tmp = tempfile.mkdtemp()
        work = Path(tmp, "work"); work.mkdir(); (work / "a.txt").write_text("x")
        cfg = Path(tmp, "seats.json"); cfg.write_text(json.dumps(table))
        pf = Path(tmp, "q.md"); pf.write_text(prompt)
        out = Path(tmp, "out")
        rc = m.main(["--prompt-file", str(pf), "--workdir", str(work), "--out", str(out), "--config", str(cfg),
                     "--seats", ",".join(seats or SLOTS), "--timeout", str(timeout), *extra])
        return rc, json.loads((out / "summary.json").read_text()), out

    def all_ok(self, **over):
        t = {s: fake(ok_code()) for s in SLOTS}
        t.update(over)
        return t

    def test_all_four_merge(self):
        rc, s, out = self.run_runner(self.all_ok())
        self.assertEqual((rc, s["overall"], s["seats_ok"], s["missing_seats"]), (0, "MERGE", 4, []))
        self.assertTrue((out / "collated.md").exists() and (out / ".gitignore").exists())
        self.assertIn("prompt_sha256", s); self.assertIn("revision", s["source"]); self.assertIn("run_id", s)

    def test_omitted_slot_is_incomplete_not_merge(self):
        rc, s, _ = self.run_runner(self.all_ok(), seats=["agy", "claude", "codex"])
        self.assertEqual((rc, s["overall"], s["missing_seats"]), (2, "INCOMPLETE", ["cursor-grok"]))
        self.assertEqual(s["results"]["cursor-grok"]["status"], "not-run")

    def test_missing_binary_is_missing_seat(self):
        gone = [{"label": "nope", "cmd": ["definitely-not-installed-xyz", "{prompt}"]}]
        rc, s, _ = self.run_runner(self.all_ok(codex=gone))
        self.assertEqual((rc, s["overall"], s["missing_seats"]), (2, "INCOMPLETE", ["codex"]))
        self.assertEqual(s["results"]["codex"]["status"], "not-installed", s["results"]["codex"])

    def test_block_wins_even_with_missing_seat(self):
        gone = [{"label": "nope", "cmd": ["definitely-not-installed-xyz"]}]
        rc, s, _ = self.run_runner(self.all_ok(agy=fake(ok_code("DO-NOT-MERGE")), codex=gone))
        self.assertEqual((rc, s["overall"]), (1, "DO-NOT-MERGE"))

    def test_invalid_replies_are_missing(self):
        cases = {
            "agy": fake("print('VERDICT: MERGE')"),                                       # bare verdict
            "claude": fake("print(%r); print('VERDICT: MERGE'); print('VERDICT: MERGE')" % BODY),
            "codex": fake("print(%r)" % BODY),                                              # none
            "cursor-grok": fake("print(%r); print('VERDICT: MERGE'); print('trailing text')" % BODY),
        }
        rc, s, _ = self.run_runner(self.all_ok(**cases))
        self.assertEqual({k: v["status"] for k, v in s["results"].items()}, {k: "no-verdict" for k in SLOTS})
        self.assertEqual((rc, s["overall"]), (2, "INCOMPLETE"))

    def test_fenced_verdict_ignored_and_failed_exit_is_not_a_pass(self):
        fenced = fake("print(%r); print('```'); print('VERDICT: MERGE'); print('```')" % BODY)
        crash = fake("import sys; print(%r); print('VERDICT: MERGE'); sys.exit(3)" % BODY)
        rc, s, _ = self.run_runner(self.all_ok(agy=fenced, claude=crash))
        self.assertEqual((s["results"]["agy"]["status"], s["results"]["claude"]["status"]), ("no-verdict", "crash"))

    def test_prompt_echo_is_not_a_verdict(self):
        echo = fake("import sys; print(sys.stdin.read())", stdin=True)
        rc, s, _ = self.run_runner(self.all_ok(codex=echo), prompt=BODY)
        self.assertEqual(s["results"]["codex"]["status"], "no-verdict")

    def test_hang_and_sigterm_ignoring_descendant_are_killed(self):
        code = ("import os,signal,subprocess,sys,time\n"
                "signal.signal(signal.SIGTERM, signal.SIG_IGN)\n"
                "p=subprocess.Popen([sys.executable,'-c','import signal,time;signal.signal(signal.SIGTERM,signal.SIG_IGN);print(1,flush=True);time.sleep(300)'])\n"
                "open(os.environ.get('PIDFILE','/dev/null'),'w').write(str(p.pid))\n"
                "time.sleep(300)")
        pidfile = tempfile.mktemp()
        os.environ["PIDFILE"] = pidfile
        try:
            t0 = time.time()
            rc, s, _ = self.run_runner(self.all_ok(agy=fake(code)), timeout=2, extra=["--pass-env", "agy:PIDFILE"])
        finally:
            os.environ.pop("PIDFILE", None)
        self.assertLess(time.time() - t0, 25)
        self.assertEqual(s["results"]["agy"]["status"], "timeout")
        pid = int(Path(pidfile).read_text())
        time.sleep(0.5)
        self.assertFalse(Path("/proc/%d" % pid).exists() and Path("/proc/%d/stat" % pid).read_text().split()[2] != "Z")

    def test_output_flood_is_truncated_and_missing(self):
        flood = fake("import sys\nwhile True: sys.stdout.write('x'*100000)")
        rc, s, _ = self.run_runner(self.all_ok(agy=flood), extra=["--max-bytes", "2000000"])
        self.assertEqual(s["results"]["agy"]["status"], "truncated")

    def test_flooder_that_ignores_sigterm_is_cut_off_and_bounded(self):
        flood = fake("import signal,sys,time\nsignal.signal(signal.SIGTERM, signal.SIG_IGN)\n"
                     "while True:\n    sys.stdout.write('x'*10000); sys.stdout.flush(); time.sleep(0.01)")
        t0 = time.monotonic()
        rc, s, out = self.run_runner(self.all_ok(agy=flood), extra=["--max-bytes", "1024", "--timeout", "30"])
        self.assertEqual(s["results"]["agy"]["status"], "truncated")
        self.assertLess(time.monotonic() - t0, 25)
        self.assertLess((out / "collated.md").stat().st_size, 200000)

    def test_seat_children_do_not_inherit_blocked_signals(self):
        mark = tempfile.mktemp()
        code = ("import re\nopen(%r,'w').write(re.search(r'SigBlk:\\s*(\\w+)', open('/proc/self/status').read()).group(1))\n"
                "print(%r); print('VERDICT: MERGE')" % (mark, BODY))
        rc, s, _ = self.run_runner(self.all_ok(agy=fake(code)))
        self.assertEqual(int(Path(mark).read_text(), 16), 0)

    def test_punctuation_flood_is_parsed_in_linear_time(self):
        t0 = time.monotonic()
        m.parse_verdict("-" * 400000 + "\nVERDICT: MERGE", ("MERGE", "DO-NOT-MERGE"))
        self.assertFalse(m.block_hint("-" * 400000, "DO-NOT-MERGE"))
        self.assertLess(time.monotonic() - t0, 3)

    def test_detached_helper_cannot_change_an_accepted_log(self):
        code = ("import subprocess,sys\n"
                "subprocess.Popen([sys.executable,'-c',\"import time;time.sleep(0.6);print('VERDICT: DO-NOT-MERGE',flush=True)\"],"
                "start_new_session=True)\n"
                "print(%r); print('VERDICT: MERGE')" % BODY)
        slow = fake("import time; time.sleep(2.5); print(%r); print('VERDICT: MERGE')" % BODY)
        rc, s, out = self.run_runner(self.all_ok(agy=fake(code), claude=slow))
        log = (out / "agy.log").read_text()
        self.assertTrue(s["results"]["agy"]["status"] != "ok" or "DO-NOT-MERGE" not in log, (s["results"]["agy"], log[-80:]))
        self.assertNotEqual(rc, 0) if "DO-NOT-MERGE" in log else None

    def test_recheck_flags_a_log_that_changed_after_the_verdict(self):
        tmp = Path(tempfile.mkdtemp()); (tmp / "a.log").write_text("review\nVERDICT: MERGE\n")
        import hashlib
        raw = (tmp / "a.log").read_bytes()
        res = {"agy": {"status": "ok", "verdict": "MERGE", "log": "a.log", "log_size": len(raw),
                       "log_sha256": hashlib.sha256(raw).hexdigest()}}
        m.recheck_logs(res, tmp, 10000)
        self.assertEqual(res["agy"]["status"], "ok")
        with open(tmp / "a.log", "a") as fh:
            fh.write("VERDICT: DO-NOT-MERGE\n")
        m.recheck_logs(res, tmp, 10000)
        self.assertEqual((res["agy"]["status"], res["agy"]["verdict"]), ("changed", None))

    def test_finishing_seat_does_not_kill_another_seats_helper(self):
        marker = tempfile.mktemp()
        code = ("import subprocess,sys,time,os\n"
                "subprocess.Popen([sys.executable,'-c',\"import time;time.sleep(1.2);open(%r,'w').write('x')\"],start_new_session=True)\n"
                "while not os.path.exists(%r): time.sleep(0.05)\n"
                "print(%r); print('VERDICT: MERGE')" % (marker, marker, BODY))
        rc, s, _ = self.run_runner(self.all_ok(agy=fake(code)), timeout=20)
        self.assertEqual((s["results"]["agy"]["status"], rc), ("ok", 0), s["results"]["agy"])

    def test_helper_with_cleared_environment_cannot_flood_stderr_after_the_verdict(self):
        code = ("import subprocess,sys\n"
                "subprocess.Popen([sys.executable,'-c',\"import time,sys;time.sleep(0.6);sys.stderr.write('e'*100000);sys.stderr.flush()\"],"
                "start_new_session=True, env={})\n"
                "print(%r); print('VERDICT: MERGE')" % BODY)
        slow = fake("import time; time.sleep(2.5); print(%r); print('VERDICT: MERGE')" % BODY)
        rc, s, out = self.run_runner(self.all_ok(agy=fake(code), claude=slow), extra=["--max-bytes", "5000"])
        err = (out / "agy.stderr.log").stat().st_size
        self.assertTrue(err < 5000 or s["results"]["agy"]["status"] != "ok", (err, s["results"]["agy"]["status"]))

    def test_default_codex_command_runs_outside_a_git_repo(self):
        form = m.DEFAULT_SEATS["codex"][0]
        self.assertIsNotNone(form)
        self.assertIn("--skip-git-repo-check", form["cmd"])

    def test_second_launch_form_fills_the_same_seat_only(self):
        first = {"label": "first", "cmd": ["definitely-not-installed-xyz", "{prompt}"]}
        second = fake(ok_code())[0]; second["label"] = "second"
        rc, s, _ = self.run_runner(self.all_ok(**{"cursor-grok": [first, second]}))
        self.assertEqual((s["results"]["cursor-grok"]["status"], s["results"]["cursor-grok"]["chosen"]), ("ok", "second"))

    def test_preflight_failure_gates_seat_without_launching(self):
        marker = tempfile.mktemp()
        form = fake("open(%r,'w').write('ran'); print(1)" % marker, preflight=["false"])
        rc, s, _ = self.run_runner(self.all_ok(codex=form))
        self.assertEqual(s["results"]["codex"]["status"], "gated")
        self.assertFalse(Path(marker).exists())

    def test_environment_allowlist(self):
        probe = fake("import os,sys; print(','.join(sorted(os.environ))); print(%r); print('VERDICT: MERGE')" % BODY)
        for k in ("GITHUB_TOKEN", "GH_TOKEN", "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "SOME_SECRET"):
            os.environ[k] = "x"
        try:
            rc, s, out = self.run_runner(self.all_ok(agy=probe))
        finally:
            for k in ("GITHUB_TOKEN", "GH_TOKEN", "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "SOME_SECRET"):
                os.environ.pop(k, None)
        seen = (out / "agy.log").read_text().splitlines()[0].split(",")
        self.assertFalse({"GITHUB_TOKEN", "GH_TOKEN", "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "SOME_SECRET"} & set(seen))
        self.assertIn("PATH", seen)

    def test_awkward_prompt_reaches_seat_unchanged_by_argv_and_stdin(self):
        awkward = "q'uote \"dq\" `tick` $(echo hi) $HOME é日本 \n line2 ; rm -rf /tmp/nothing"
        argv_seat = fake("import sys; print(sys.argv[1]); print(%r); print('VERDICT: MERGE')" % BODY)
        argv_seat[0]["cmd"].append("{prompt}")
        stdin_seat = fake("import sys; print(sys.stdin.read()); print(%r); print('VERDICT: MERGE')" % BODY, stdin=True)
        rc, s, out = self.run_runner(self.all_ok(agy=argv_seat, codex=stdin_seat), prompt=awkward)
        for seat in ("agy", "codex"):
            self.assertIn(awkward, (out / ("%s.log" % seat)).read_text())

    def test_bad_arguments_and_reuse_exit_3(self):
        tmp = tempfile.mkdtemp(); pf = Path(tmp, "q.md"); pf.write_text("x")
        base = ["--prompt-file", str(pf), "--workdir", tmp]
        self.assertEqual(m.main(base + ["--out", str(Path(tmp, "o1")), "--seats", "agy,agy"]), 3)
        self.assertEqual(m.main(base + ["--out", str(Path(tmp, "o2")), "--seats", "bogus"]), 3)
        self.assertEqual(m.main(base + ["--out", tmp]), 3)  # non-empty out

    # ---- findings from the real four-seat review of this runner (12-07-2026)
    def test_parser_counterexamples(self):
        pad = "Review evidence. " * 30
        W = ("MERGE", "DO-NOT-MERGE")
        cases = [
            ("nested four-backtick fence", pad + "\n````text\n```\nVERDICT: MERGE\n````\nVERDICT: DO-NOT-MERGE", "DO-NOT-MERGE"),
            ("tilde fence example then real verdict", pad + "\n~~~\nVERDICT: MERGE\n~~~\nVERDICT: DO-NOT-MERGE", "DO-NOT-MERGE"),
            ("indented example then real verdict is ambiguous", pad + "\n    VERDICT: MERGE\nVERDICT: DO-NOT-MERGE", None),
            ("plus-bullet verdict then merge", pad + "\n+ VERDICT: DO-NOT-MERGE\nVERDICT: MERGE", None),
            ("numbered verdict then merge", pad + "\n1. VERDICT: DO-NOT-MERGE\nVERDICT: MERGE", None),
            ("quoted verdict then merge", pad + "\n\u201cVERDICT: DO-NOT-MERGE\nVERDICT: MERGE", None),
            ("spinner carriage return", pad + "\nThinking...\rVERDICT: DO-NOT-MERGE", "DO-NOT-MERGE"),
            ("sgr0 and charset reset", pad + "\n\x1b[1mVERDICT: MERGE\x1b(B\x1b[m", "MERGE"),
            ("nested bullets count as prose", "1. Blocker:\n" + "    - evidence evidence evidence\n" * 20 + "VERDICT: MERGE", "MERGE"),
            ("colour codes", pad + "\nVERDICT: DO-NOT-MERGE\x1b[0m", "DO-NOT-MERGE"),
            ("crlf", (pad + "\nVERDICT: MERGE\n").replace("\n", "\r\n"), "MERGE"),
            ("verdict then trailing fenced text", pad + "\nVERDICT: MERGE\n```\nActually blocked.\n```", None),
            ("verdict then unclosed fence", pad + "\nVERDICT: MERGE\n```\nVERDICT: DO-NOT-MERGE", None),
            ("bare verdict after fenced padding", "```\n" + "x" * 500 + "\n```\nVERDICT: MERGE", None),
            ("whitespace padding", "#\n" + " " * 500 + "\nVERDICT: MERGE", None),
            ("two verdicts", pad + "\nVERDICT: MERGE\nVERDICT: MERGE", None),
            ("italic underscore verdict then merge", pad + "\n_VERDICT: DO-NOT-MERGE_\nVERDICT: MERGE", None),
            ("checkbox verdict then merge", pad + "\n- [x] VERDICT: DO-NOT-MERGE\nVERDICT: MERGE", None),
            ("blockquote bold verdict then merge", pad + "\n> **Verdict:** DO-NOT-MERGE\nVERDICT: MERGE", None),
            ("underscore-glued verdict then merge", pad + "\nVERDICT: DO-NOT-MERGE_\nVERDICT: MERGE", None),
        ]
        for name, text, want in cases:
            self.assertEqual(m.parse_verdict(text, W)[0], want, name)
        self.assertEqual(m.parse_verdict("short\nVERDICT: MERGE", W, 1)[0], "MERGE")

    def test_all_seats_missing_is_incomplete_even_with_odd_words(self):
        tmp = tempfile.mkdtemp(); pf = Path(tmp, "q.md"); pf.write_text("x")
        base = ["--prompt-file", str(pf), "--workdir", tmp]
        self.assertEqual(m.main(base + ["--out", str(Path(tmp, "o1")), "--verdict-words", "INCOMPLETE,DO-NOT-MERGE"]), 3)
        rc = m.main(base + ["--out", str(Path(tmp, "o2")), "--seats", ""])
        self.assertEqual(rc, 2)
        self.assertEqual(m.main(base + ["--out", str(Path(tmp, "o3")), "--min-chars", "0"]), 3)

    def test_fast_exit_cannot_beat_the_output_cap(self):
        fast = fake("import sys,time; time.sleep(0.03); sys.stdout.write('x'*2000 + '\\nVERDICT: MERGE\\n')")
        for _ in range(5):
            rc, s, _ = self.run_runner(self.all_ok(agy=fast), extra=["--max-bytes", "100"])
            self.assertEqual(s["results"]["agy"]["status"], "truncated")

    def test_preflight_descendant_is_cleaned_up(self):
        pidfile = tempfile.mktemp()
        pre = ["sh", "-c", "sleep 300 >/dev/null 2>&1 & echo $! > %s; exit 1" % pidfile]
        rc, s, _ = self.run_runner(self.all_ok(codex=fake(ok_code(), preflight=pre)))
        self.assertEqual(s["results"]["codex"]["status"], "gated")
        self.assert_dead(int(Path(pidfile).read_text()))

    def assert_dead(self, pid):
        time.sleep(0.5)
        self.assertFalse(Path("/proc/%d" % pid).exists() and Path("/proc/%d/stat" % pid).read_text().split()[2] != "Z")

    def test_sigterm_to_the_runner_leaves_nothing_and_starts_nothing(self):
        for signame in ("SIGTERM", "SIGHUP"):
            self.stop_with(signame)

    def stop_with(self, signame):
        tmp = tempfile.mkdtemp()
        work = Path(tmp, "work"); work.mkdir(); (work / "a.txt").write_text("x")
        pidfile = Path(tmp, "pids")
        code = "import os,time; open(%r,'a').write(str(os.getpid())+'\\n'); time.sleep(300)" % str(pidfile)
        pre = ["sh", "-c", "sleep 300 & echo $! >> %s; wait" % pidfile]
        table = {s: fake(code) for s in SLOTS}
        table["cursor-grok"] = [dict(fake(code)[0], preflight=pre), fake(code)[0]]
        cfg = Path(tmp, "seats.json"); cfg.write_text(json.dumps(table))
        pf = Path(tmp, "q.md"); pf.write_text("x")
        env = dict(os.environ, PYTHONPATH=str(HERE))
        launcher = ("import sys, mega_qa_runner as m\n"
                    "m.SLOT_EXE.update({k: '.*' for k in m.SLOT_EXE})\n"
                    "sys.exit(m.main(sys.argv[1:]))")
        proc = subprocess.Popen([sys.executable, "-c", launcher, "--prompt-file", str(pf), "--workdir", str(work),
                                 "--out", str(Path(tmp, "out")), "--config", str(cfg), "--timeout", "120"],
                                env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        deadline = time.time() + 20
        while time.time() < deadline and (not pidfile.exists() or len(pidfile.read_text().split()) < 4):
            time.sleep(0.1)
        proc.send_signal(getattr(__import__('signal'), signame))
        self.assertEqual(proc.wait(timeout=30), 3)
        time.sleep(1)
        pids = [int(x) for x in pidfile.read_text().split()]
        self.assertGreaterEqual(len(pids), 4)
        for pid in pids:
            self.assert_dead(pid)

    def test_no_secret_reaches_seats_or_records(self):
        probe = fake("import os; print(','.join(sorted(os.environ))); print(%r); print('VERDICT: MERGE')" % BODY)
        wrapper = Path(tempfile.mkdtemp(), "fakecli")
        wrapper.write_text("#!/bin/sh\nif [ \"$1\" = --version ]; then echo \"v1 $GITHUB_TOKEN\"; exit 0; fi\nexec \"$@\"\n")
        wrapper.chmod(0o755)
        leak = [{"label": "leaky", "cmd": [str(wrapper), sys.executable, "-c",
                                           "print(%r); print('VERDICT: MERGE')" % BODY, "--api-key", "sk_FAKE_ARG"]}]
        names = ("GITHUB_TOKEN", "NODE_AUTH_TOKEN", "OPENAI_API_KEY", "CODEX_HOME", "OTHER_OK")
        for k in names:
            os.environ[k] = "ghp_FAKE_SECRET" if k != "OTHER_OK" else "fine"
        try:
            rc, s, out = self.run_runner(self.all_ok(agy=probe, claude=leak), extra=["--pass-env", "agy:OTHER_OK"])
        finally:
            for k in names:
                os.environ.pop(k, None)
        seen = (out / "agy.log").read_text().splitlines()[0].split(",")
        self.assertFalse({"GITHUB_TOKEN", "NODE_AUTH_TOKEN", "OPENAI_API_KEY", "CODEX_HOME"} & set(seen))
        self.assertIn("OTHER_OK", seen)
        blob = "".join(p.read_text() for p in out.iterdir() if p.is_file())
        self.assertNotIn("ghp_FAKE_SECRET", blob)
        self.assertNotIn("sk_FAKE_ARG", blob)
        self.assertEqual(m.redact(["env", "OPENAI_API_KEY=sk_x", "codex", "--token", "abc", "-c", "k=v"]),
                         ["env", "<redacted>", "codex", "--token", "<redacted>", "-c", "k=v"])
        self.assertEqual(m.redact(["g", "--auth=9f4c", "--auth-token", "abc", "--passwd", "h", "--model", "x"]),
                         ["g", "--auth=<redacted>", "--auth-token", "<redacted>", "--passwd", "<redacted>", "--model", "x"])
        self.assertEqual(m.redact(["x", "FOO=bar", "-c", "model_reasoning_effort=ultra"]), ["x", "FOO=<redacted>", "-c", "model_reasoning_effort=ultra"])
        self.assertNotIn(s["cli_versions"]["claude"] or "", ["v1 ghp_FAKE_SECRET"])

    def test_outputs_are_private(self):
        old = os.umask(0o022)
        try:
            rc, s, out = self.run_runner(self.all_ok())
        finally:
            os.umask(old)
        self.assertEqual(out.stat().st_mode & 0o077, 0)
        for f in out.iterdir():
            self.assertEqual(f.stat().st_mode & 0o077, 0, f.name)

    def test_snapshot_leaves_secrets_and_git_and_outside_links_behind(self):
        tmp = Path(tempfile.mkdtemp(), "repo"); tmp.mkdir()
        subprocess.run(["git", "-C", str(tmp), "init", "-q"], check=True)
        (tmp / "code.py").write_text("x"); (tmp / ".env").write_text("API=1"); (tmp / ".gitignore").write_text("ignored.txt\n")
        (tmp / "ignored.txt").write_text("secret"); (tmp / "out_link").symlink_to("/etc/hostname")
        probe = fake("import os; print(sorted(os.listdir('.'))); print(%r); print('VERDICT: MERGE')" % BODY)
        t = self.all_ok(agy=probe)
        d = Path(tempfile.mkdtemp()); cfg = d / "c.json"; cfg.write_text(json.dumps(t)); pf = d / "q"; pf.write_text("x")
        rc = m.main(["--prompt-file", str(pf), "--workdir", str(tmp), "--out", str(d / "o"), "--config", str(cfg)])
        listing = (d / "o" / "agy.log").read_text().splitlines()[0]
        self.assertIn("code.py", listing)
        for bad in (".env", ".git'", "ignored.txt", "out_link"):
            self.assertNotIn(bad, listing)

    def test_blocking_seat_is_not_replaced_by_a_fallback_form(self):
        block = fake(ok_code("DO-NOT-MERGE"))[0]
        merge = fake(ok_code("MERGE"))[0]
        rc, s, out = self.run_runner(self.all_ok(**{"cursor-grok": [block, merge]}))
        self.assertEqual((rc, s["results"]["cursor-grok"]["verdict"], len(s["results"]["cursor-grok"]["attempts"])), (1, "DO-NOT-MERGE", 1))

    def test_blocker_with_bad_format_or_exit_code_still_blocks_and_is_shown(self):
        pad = "Review evidence. " * 30
        decorated = fake("print(%r); print('**VERDICT: DO-NOT-MERGE**')" % pad)
        crashed = fake("import sys; print(%r); print('VERDICT: DO-NOT-MERGE'); sys.exit(1)" % pad)
        rc, s, out = self.run_runner(self.all_ok(agy=decorated))
        self.assertEqual((rc, s["overall"], s["results"]["agy"]["status"]), (1, "DO-NOT-MERGE", "no-verdict"))
        self.assertIn("## agy reply", (out / "collated.md").read_text())
        self.assertNotIn("text", s["results"]["agy"])
        rc, s, _ = self.run_runner(self.all_ok(codex=crashed))
        self.assertEqual((rc, s["results"]["codex"]["status"], s["results"]["codex"]["verdict"]), (1, "ok", "DO-NOT-MERGE"))

    def test_snapshot_is_fresh_each_time_and_drops_links_and_secrets(self):
        d = Path(tempfile.mkdtemp(), "w"); d.mkdir()
        (d / "a.txt").write_text("x"); (d / ".env").write_text("S=1"); (d / ".npmrc").write_text("t")
        (d / "abs").symlink_to(d / ".env"); (d / "rel").symlink_to(".env"); (d / "ok_link").symlink_to("a.txt")
        (d / "out").mkdir(); (d / "out" / "prompt.txt").write_text("p")
        outside = d.parent / "outside"; outside.mkdir(); (outside / "credentials_x").write_text("S")
        (d / "sub").symlink_to(outside)
        (d / ".aws").mkdir(); (d / ".aws" / "config").write_text("KEY"); (d / "cfg").symlink_to(d / ".aws")
        kids = m.Children(); env = m.allowed_env("agy", {})
        try:
            t1 = d.parent / "c1"; m.snapshot(d, t1, kids, env, skip=(d / "out",))
            (t1 / "a.txt").write_text("mutated")
            t2 = d.parent / "c2"; m.snapshot(d, t2, kids, env, skip=(d / "out",))
        finally:
            kids.kill_all()
        self.assertEqual((t2 / "a.txt").read_text(), "x")
        self.assertEqual(sorted(p.name for p in t2.iterdir()), ["a.txt", "ok_link"])  # no abs/rel links to .env, no sub/, no out/

    def test_tracked_file_behind_a_replaced_directory_link_is_not_copied(self):
        d = Path(tempfile.mkdtemp(), "w"); d.mkdir()
        run = lambda *a: subprocess.run(["git", "-C", str(d), *a], check=True, capture_output=True)
        run("init", "-q"); (d / "cfg").mkdir(); (d / "cfg" / "config").write_text("x"); (d / "ok.txt").write_text("y")
        run("add", "-A"); run("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "x")
        shutil_rm = __import__("shutil").rmtree; shutil_rm(d / "cfg")
        (d / ".aws").mkdir(); (d / ".aws" / "config").write_text("KEY"); (d / "cfg").symlink_to(d / ".aws")
        kids = m.Children()
        try:
            t = d.parent / "c"; m.snapshot(d, t, kids, m.allowed_env("agy", {}))
        finally:
            kids.kill_all()
        self.assertEqual(sorted(p.name for p in t.iterdir()), ["ok.txt"])

    def test_orphan_that_left_its_group_is_killed(self):
        pidfile = tempfile.mktemp()
        code = "import subprocess,sys; p=subprocess.Popen(['sleep','300'],start_new_session=True); open(%r,'w').write(str(p.pid)); print(%r); print('VERDICT: MERGE')" % (pidfile, BODY)
        rc, s, _ = self.run_runner(self.all_ok(agy=fake(code)))
        self.assertEqual(s["results"]["agy"]["status"], "ok")
        self.assert_dead(int(Path(pidfile).read_text()))

    def test_slot_cannot_be_filled_by_another_provider(self):
        m.SLOT_EXE.update(self.real_slot_exe)
        cross = [{"label": "second claude", "cmd": ["claude", "-p"], "stdin": True}]
        rc, s, _ = self.run_runner(self.all_ok(codex=cross))
        self.assertEqual(s["results"]["codex"]["status"], "crash")
        self.assertIn("another provider", s["results"]["codex"]["note"])


    def test_second_review_round_findings(self):
        pad = "Review evidence. " * 30
        W = ("MERGE", "DO-NOT-MERGE")
        # decorated verdicts never count (an example in backticks must not become a vote) ...
        for text in (pad + "\n`VERDICT: DO-NOT-MERGE`", pad + "\n**VERDICT: MERGE**", pad + "\n> VERDICT: DO-NOT-MERGE\nVERDICT: MERGE",
                     pad + "\n VERDICT: DO-NOT-MERGE\nVERDICT: MERGE"):
            self.assertIsNone(m.parse_verdict(text, W)[0], text[-40:])
        # ... but a blocker in any formatting on the last line is flagged
        self.assertTrue(m.block_hint(pad + "\n**VERDICT: DO-NOT-MERGE**", "DO-NOT-MERGE"))
        self.assertFalse(m.block_hint(pad + "\nVERDICT: MERGE", "DO-NOT-MERGE"))
        self.assertEqual(m.parse_verdict(pad + "\n   ```python\nVERDICT: MERGE\n    ```\nVERDICT: DO-NOT-MERGE", W)[0], "DO-NOT-MERGE")
        # command override is recorded in label and hash, and runs
        os.environ["MEGA_QA_CLAUDE_CMD"] = "%s -c" % sys.executable
        try:
            t = self.all_ok(claude=[{"label": "real claude", "cmd": ["claude", ok_code()]}])
            rc, s, _ = self.run_runner(t)
            base = s["config_sha256"]
        finally:
            os.environ.pop("MEGA_QA_CLAUDE_CMD", None)
        self.assertIn("MEGA_QA_CLAUDE_CMD", s["results"]["claude"]["attempts"][0]["label"])
        rc, s2, _ = self.run_runner(self.all_ok(claude=[{"label": "real claude", "cmd": [sys.executable, "-c", ok_code()]}]))
        self.assertNotEqual(base, s2["config_sha256"])

    def test_runner_errors_exit_3_not_1(self):
        tmp = tempfile.mkdtemp(); pf = Path(tmp, "q.md"); pf.write_text("x")
        for i, bad in enumerate(['{"agy": []}', '{"agy": [{"label": "x", "cmd": "agy -p"}]}', "not json"]):
            cfg = Path(tmp, "c%d.json" % i); cfg.write_text(bad)
            rc = m.safe_main(["--prompt-file", str(pf), "--workdir", tmp, "--out", str(Path(tmp, "o%d" % i)), "--config", str(cfg)])
            self.assertEqual(rc, 3, bad)
        self.assertEqual(m.safe_main(["--prompt-file", str(Path(tmp, "missing")), "--workdir", tmp, "--out", str(Path(tmp, "oz"))]), 3)


if __name__ == "__main__":
    unittest.main()
