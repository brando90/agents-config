"""Deterministic local checks. No messages, credentials or model calls."""
import os
from pathlib import Path
import tempfile
import types
import unittest
from unittest.mock import patch, Mock
import uuid

import recover as r


def usage(percent, allowed=True):
    return dict(accountId="vals-example", ordinaryUsageAllowed=allowed,
                rateLimitsByLimitId={"codex": dict(
                    limitId="codex", spendControlReached=False, individualLimit=None,
                    rateLimitReachedType="rate_limit_reached" if allowed is False else None,
                    credits=dict(hasCredits=False, unlimited=False),
                    primary=dict(usedPercent=percent, resetsAt=120, windowDurationMins=10080))})


def failure():
    return dict(id=str(uuid.uuid4()), status="failed", completedAt=105,
                error=dict(codexErrorInfo="usageLimitExceeded"))


class TestRecovery(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for attr, value in [("STATE", self.root), ("STOP", self.root / "STOP")]:
            p = patch.object(r, attr, value)
            p.start()
            self.addCleanup(p.stop)
        self.user = dict(type="chatgpt", email=r.EMAIL)
        self.good = r.classify(self.user, usage(21), 100)
        self.empty = r.classify(self.user, usage(100, False), 100)

    def test_quota_vs_other_failures(self):
        t = failure()
        self.assertTrue(r.quota_failure(t, 100))
        for status in ("completed", "interrupted", "inProgress"):
            self.assertFalse(r.quota_failure(dict(t, status=status), 100))
        for code in ["rateLimitExceeded", "httpConnectionFailed", None]:
            self.assertFalse(r.quota_failure(dict(t, error=dict(
                codexErrorInfo=code, message="usageLimitExceeded")), 100))
        self.assertFalse(r.quota_failure(t, 106))
        self.assertFalse(r.quota_failure({}, 0))

    def test_wrong_owner_unknown_reset_and_paid_usage(self):
        for account in ({}, dict(type="chatgpt", email="someone@example.org")):
            with self.assertRaises(r.Refuse):
                r.classify(account, usage(5), 100)
        for pct, allowed in [(30, None), (100, True), (30, False)]:
            with self.assertRaises(r.Refuse):
                r.classify(self.user, usage(pct, allowed), 100)
        for key, value in (("credits", dict(hasCredits=True, unlimited=False)),
                           ("spendControlReached", True), ("spendControlReached", None),
                           ("individualLimit", {"remainingPercent": 0}),
                           ("rateLimitReachedType", "workspace_owner_credits_depleted"),
                           ("primary", dict(usedPercent=5, resetsAt=90))):
            sample = usage(21)
            sample["rateLimitsByLimitId"]["codex"][key] = value
            with self.assertRaises(r.Refuse):
                r.classify(self.user, sample, 100)

    def test_reserve_and_identity(self):
        self.assertTrue(r.fresh(self.good, self.good[0]))
        self.assertFalse(r.fresh(self.good, "changed"))
        self.assertFalse(r.fresh(self.empty, self.good[0]))
        self.assertFalse(r.fresh(r.classify(self.user, usage(80), 100), self.good[0]))

    def test_waits_and_rechecks(self):
        now = [100]
        def sleep(n):
            now[0] += n
        with patch.object(r.time, "time", lambda: now[0]), patch.object(r.time, "sleep", sleep), \
                patch.object(r, "meter", return_value=self.good) as meter:
            self.assertTrue(r.wait_for_refill(self.empty, 150, lambda: True))
            self.assertEqual(now[0],120)
            meter.assert_called_once()
            meter.return_value=("changed",None,self.good[2])
            self.assertFalse(r.wait_for_refill(self.empty,150,lambda: True))
            meter.reset_mock()
            self.assertFalse(r.wait_for_refill(self.empty,119,lambda: True))
            self.assertFalse(r.wait_for_refill(self.empty,150,lambda: False))
            r.STOP.touch()
            self.assertFalse(r.wait_for_refill(self.empty,150,lambda: True))
            meter.assert_not_called()

    def test_refill_requires_live_confirmation_after_laptop_wakes(self):
        with patch.object(r.time,"time",return_value=127), patch.object(r.time,"sleep"), \
                patch.object(r,"meter",side_effect=[r.StaleWindow(), TimeoutError(), self.good]) as m:
            self.assertTrue(r.wait_for_refill(self.empty, 2000, lambda:True))
            self.assertEqual(m.call_count,3)
        with patch.object(r.time,"time",return_value=127), patch.object(r.time,"sleep"), \
                patch.object(r,"meter",side_effect=TimeoutError()) as m:
            self.assertFalse(r.wait_for_refill(self.empty, 2000, lambda:True))
            self.assertEqual(m.call_count,11)

    def test_uses_latest_exhausted_window(self):
        x = usage(100, False)
        x["rateLimitsByLimitId"]["codex"]["secondary"] = dict(usedPercent=100, resetsAt=900)
        self.assertEqual(r.classify(self.user,x,100)[1],900)

    def test_no_duplicate_attempt_or_unrelated_turn(self):
        t = failure()
        with patch.object(r, "headers", return_value=t) as read, patch.object(r,"meter",return_value=self.good), \
                patch.object(r.subprocess, "run", return_value=types.SimpleNamespace(returncode=0)) as run, \
                patch.object(r.time,"sleep"):
            send = lambda: r.queue_once("exact-thread", t["id"], self.good[0], lambda: True)
            self.assertIn("unconfirmed", send())
            self.assertEqual(send(), "already attempted")
            read.return_value = failure()
            self.assertEqual(send(), "turn changed")
            run.assert_called_once()
            self.assertEqual(run.call_args.args[0],
                [r.CODEX, "queue", "--thread", "exact-thread", "--message", r.CONTINUE, "--resume"])
            self.assertNotIn("--last", run.call_args.args[0])

    def test_terminal_closure_and_changed_turn(self):
        with patch.object(r,"headers",return_value=dict(status="completed")), \
                patch.object(r,"meter",return_value=self.good), patch.object(r.subprocess,"run") as run:
            for live in (True, False):
                r.queue_once("thread","turn",self.good[0],lambda:live)
            run.assert_not_called()

    def test_end_to_end_simulated_active_turn(self):
        t = failure()
        with patch.object(r, "started",return_value="owner"), \
                patch.object(r,"owned_threads",return_value={"target","another"}), \
                patch.object(r,"headers",side_effect=[t,t,t,dict(id="new-turn")]), \
                patch.object(r,"meter",side_effect=[self.empty,self.good,self.good]), \
                patch.object(r,"notify") as mail, patch.object(r.time,"time",return_value=121), \
                patch.object(r.time,"sleep"), patch.object(r.subprocess,"run",return_value=Mock(returncode=0)) as run:
            r.watch(4, "target", 100)
            run.assert_called_once()
            self.assertEqual(run.call_args.args[0][3], "target")
            mail.assert_called_once_with("new turn observed")

    def test_environment_scoped_to_vals(self):
        with patch.dict(os.environ,dict(CODEX_HOME="/other",OPENAI_API_KEY="dummy",
                                        OPENAI_BASE_URL="dummy",CODEX_API_KEY="dummy")):
            env=r.env()
            self.assertEqual(env["CODEX_HOME"],str(Path.home()/".codex-vals"))
            for key in ("OPENAI_API_KEY","CODEX_API_KEY","OPENAI_BASE_URL"):
                self.assertNotIn(key,env)
            self.assertEqual(os.environ["CODEX_HOME"],"/other")

    def test_headless_and_flags_are_not_replayed(self):
        with patch.object(r, "meter") as meter, patch.object(r,"arm") as arm, \
                patch.object(r.os,"execve") as execute, patch.object(r.os, "umask"), \
                patch.object(r,"original_umask",0o022, create=True), patch.object(r,"ROOT",Path.cwd()), \
                patch.object(r.sys,"stdin",Mock(isatty=lambda:True)), patch.object(r.sys,"stdout",Mock(isatty=lambda:True)):
            for args in (["exec","do something"], ["--help"], ["-C","other"], ["queue"], ["login","status"]):
                r.launch(args)
                self.assertEqual(execute.call_args.args[1],[r.CODEX,*r.FLAGS,*args])
            meter.assert_not_called()
            arm.assert_not_called()
            meter.return_value = self.good
            r.launch([])
            arm.assert_called_once()
            self.assertEqual(execute.call_args.args[1],[r.CODEX,*r.FLAGS])


if __name__ == "__main__":
    unittest.main()
