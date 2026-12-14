#!/usr/bin/env python3
"""Tests for pick_account.py. Run: python3 test_pick_account.py (stdlib unittest, no network)."""
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pick_account as pa  # noqa: E402

NOW = datetime.fromisoformat("2026-12-14T09:00:00-08:00")
READ = "2026-12-14T08:00:00-08:00"
LATER = "2026-12-20T00:00:00-08:00"


def acct(name, group, rank, left, **extra):
    base = {"id": name, "label": name, "group": group, "rank": rank, "cli": name + "-cli", "read": READ,
            "windows": {"weekly": {"left_pct": left, "resets": LATER}}}
    base.update(extra)
    return base


def snap(*accounts, **policy):
    return {"policy": policy, "accounts": list(accounts)}


class PickAccountTest(unittest.TestCase):
    def pick(self, snapshot, **kw):
        usable, skipped, _ = pa.choose(snapshot, NOW, **kw)
        return [u["id"] for u in usable], {s["id"]: s["reason"] for s in skipped}

    def test_order_is_respected_over_remaining_allowance(self):
        s = snap(acct("stanford1", "stanford", 1, 90), acct("vals1", "vals", 1, 50), acct("personal1", "personal", 1, 25), acct("misc", "other", 1, 100))
        ids, _ = self.pick(s)
        self.assertEqual(ids, ["personal1", "vals1", "stanford1", "misc"])

    def test_rank_orders_within_a_group(self):
        ids, _ = self.pick(snap(acct("b", "personal", 2, 80), acct("a", "personal", 1, 80)))
        self.assertEqual(ids, ["a", "b"])

    def test_under_reserve_is_skipped_and_per_account_reserve_wins(self):
        s = snap(acct("low", "personal", 1, 19), acct("ultra", "other", 1, 25, reserve_pct=30), acct("ok", "vals", 1, 20))
        ids, why = self.pick(s)
        self.assertEqual(ids, ["ok"])
        self.assertIn("reserve 20%", why["low"])
        self.assertIn("reserve 30%", why["ultra"])

    def test_stale_top_account_is_skipped(self):
        old = acct("top", "personal", 1, 99, read="2026-12-13T08:00:00-08:00")
        flagged = acct("flagged", "personal", 2, 99, stale=True, stale_note="no counter source")
        ids, why = self.pick(snap(old, flagged, acct("next", "vals", 1, 60)))
        self.assertEqual(ids, ["next"])
        self.assertIn("stale: read 25.0h ago", why["top"])
        self.assertIn("no counter source", why["flagged"])

    def test_per_account_stale_limit(self):
        old = acct("slow", "personal", 1, 99, read="2026-12-13T08:00:00-08:00", stale_after_hours=26)
        ids, _ = self.pick(snap(old))
        self.assertEqual(ids, ["slow"])

    def test_window_that_already_reset_is_ignored(self):
        two = acct("two", "personal", 1, None, windows={"five_hour": {"left_pct": 0, "resets": "2026-12-14T08:30:00-08:00"}, "weekly": {"left_pct": 67, "resets": LATER}})
        only_expired = acct("expired", "vals", 1, None, windows={"five_hour": {"left_pct": 5, "resets": "2026-12-14T08:30:00-08:00"}})
        ids, why = self.pick(snap(two, only_expired))
        self.assertEqual(ids, ["two"])
        self.assertIn("since reset", why["expired"])

    def test_any_live_window_under_reserve_blocks(self):
        both = acct("both", "personal", 1, None, windows={"five_hour": {"left_pct": 5, "resets": LATER}, "weekly": {"left_pct": 90, "resets": LATER}})
        ids, why = self.pick(snap(both))
        self.assertEqual(ids, [])
        self.assertIn("five_hour 5% left", why["both"])

    def test_missing_numbers_are_never_guessed(self):
        unknown = acct("key", "personal", 1, None, windows={"weekly": {"left_pct": None, "resets": None}})
        ids, why = self.pick(snap(unknown))
        self.assertEqual(ids, [])
        self.assertEqual(why["key"], "no percentage reading")

    def test_job_kind_and_cli_and_disabled(self):
        s = snap(acct("writer", "personal", 1, 90, jobs=["writing"]), acct("nocli", "personal", 2, 90, cli=None), acct("off", "personal", 3, 90, enabled=False), acct("gen", "vals", 1, 90))
        self.assertEqual(self.pick(s)[0], ["gen"])
        self.assertEqual(self.pick(s, job="writing")[0], ["writer", "gen"])

    def test_exclude_is_failover(self):
        s = snap(acct("a", "personal", 1, 90), acct("b", "vals", 1, 90))
        ids, why = self.pick(s, exclude={"a"})
        self.assertEqual(ids, ["b"])
        self.assertIn("excluded", why["a"])

    def test_naive_time_is_rejected(self):
        with self.assertRaises(pa.SnapshotError):
            pa.choose(snap(acct("a", "personal", 1, 90, read="2026-12-14T08:00:00")), NOW)


class CliTest(unittest.TestCase):
    def run_cli(self, snapshot, *extra):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "accounts.json"
            path.write_text(json.dumps(snapshot))
            return subprocess.run([sys.executable, str(HERE / "pick_account.py"), "--snapshot", str(path), "--now", NOW.isoformat(), *extra], capture_output=True, text=True)

    def test_exit_0_and_json(self):
        done = self.run_cli(snap(acct("a", "personal", 1, 90)), "--json")
        self.assertEqual(done.returncode, 0)
        self.assertEqual(json.loads(done.stdout)["pick"]["cli"], "a-cli")

    def test_all_under_reserve_exits_3(self):
        done = self.run_cli(snap(acct("a", "personal", 1, 5), acct("b", "vals", 1, 10)))
        self.assertEqual(done.returncode, 3)
        self.assertIn("NOTHING AVAILABLE", done.stdout)

    def test_bad_snapshot_exits_2(self):
        done = subprocess.run([sys.executable, str(HERE / "pick_account.py"), "--snapshot", "/nonexistent/accounts.json"], capture_output=True, text=True)
        self.assertEqual(done.returncode, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
