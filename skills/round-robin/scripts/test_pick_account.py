#!/usr/bin/env python3
"""Tests for pick_account.py. Run: python3 test_pick_account.py (stdlib unittest, no network)."""
import json
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pick_account as pa  # noqa: E402

NOW = datetime.fromisoformat("2026-12-14T09:00:00-08:00")
READ = "2026-12-14T08:00:00-08:00"
LATER = "2026-12-20T00:00:00-08:00"  # 135 h after NOW


def acct(name, group, rank, left, resets=LATER, **extra):
    base = {"id": name, "label": name, "group": group, "rank": rank, "cli": name + "-cli", "read": READ,
            "windows": {"weekly": {"left_pct": left, "resets": resets}}}
    base.update(extra)
    return base


def snap(*accounts, **policy):
    return {"policy": policy, "accounts": list(accounts)}


class LocalCopilotTest(unittest.TestCase):
    def test_only_one_local_account_and_missing_quota_disables_it(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(Path, "home", return_value=Path(folder)):
            adapter = Path(folder) / ".local/bin/copilot-rr"
            adapter.parent.mkdir(parents=True)
            row = acct("github-copilot", "other", 1, 90, jobs=["light"])
            snapshot = {"accounts": [row, row]}
            pa.add_local_copilot(snapshot)
            self.assertEqual(snapshot["accounts"], [])
            adapter.write_text("#!/bin/sh\necho '" + json.dumps(row) + "'\n")
            adapter.chmod(0o700)
            for _ in range(2):
                pa.add_local_copilot(snapshot)
            self.assertEqual(snapshot["accounts"], [row])
            self.assertEqual(len(pa.choose(snapshot, NOW, "light")[0]), 1)
            self.assertEqual(len(pa.choose(snapshot, NOW, "heavy")[0]), 0)
            adapter.write_text("#!/bin/sh\nexit 3\n")
            pa.add_local_copilot(snapshot)
            self.assertFalse(snapshot["accounts"][0]["enabled"])


class PickAccountTest(unittest.TestCase):
    def ranked(self, snapshot, **kw):
        usable, skipped, _, _ = pa.choose(snapshot, NOW, **kw)
        return usable, {s["id"]: s["reason"] for s in skipped}

    def ids(self, snapshot, **kw):
        usable, why = self.ranked(snapshot, **kw)
        return [u["id"] for u in usable], why

    # --- eligibility: reserves and staleness ---
    def test_under_reserve_is_skipped_and_per_account_reserve_wins(self):
        s = snap(acct("low", "personal", 1, 19), acct("ultra", "other", 1, 25, reserve_pct=30), acct("ok", "vals", 1, 20))
        ids, why = self.ids(s)
        self.assertEqual(ids, ["ok"])
        self.assertIn("reserve 20%", why["low"])
        self.assertIn("reserve 30%", why["ultra"])

    def test_stale_top_account_is_skipped(self):
        old = acct("top", "personal", 1, 99, read="2026-12-13T08:00:00-08:00")
        flagged = acct("flagged", "personal", 2, 99, stale=True, stale_note="no counter source")
        ids, why = self.ids(snap(old, flagged, acct("next", "vals", 1, 60)))
        self.assertEqual(ids, ["next"])
        self.assertIn("stale: read 25.0h ago", why["top"])
        self.assertIn("no counter source", why["flagged"])

    def test_per_account_stale_limit(self):
        old = acct("slow", "personal", 1, 99, read="2026-12-13T08:00:00-08:00", stale_after_hours=26)
        ids, _ = self.ids(snap(old))
        self.assertEqual(ids, ["slow"])

    def test_window_that_already_reset_is_ignored(self):
        two = acct("two", "personal", 1, None, windows={"five_hour": {"left_pct": 0, "resets": "2026-12-14T08:30:00-08:00"}, "weekly": {"left_pct": 67, "resets": LATER}})
        only_expired = acct("expired", "vals", 1, None, windows={"five_hour": {"left_pct": 5, "resets": "2026-12-14T08:30:00-08:00"}})
        ids, why = self.ids(snap(two, only_expired))
        self.assertEqual(ids, ["two"])
        self.assertIn("since reset", why["expired"])

    def test_any_live_window_under_reserve_blocks(self):
        both = acct("both", "personal", 1, None, windows={"five_hour": {"left_pct": 5, "resets": LATER}, "weekly": {"left_pct": 90, "resets": LATER}})
        ids, why = self.ids(snap(both))
        self.assertEqual(ids, [])
        self.assertIn("five_hour 5% left", why["both"])

    def test_missing_numbers_are_never_guessed(self):
        unknown = acct("key", "personal", 1, None, windows={"weekly": {"left_pct": None, "resets": None}})
        ids, why = self.ids(snap(unknown))
        self.assertEqual(ids, [])
        self.assertEqual(why["key"], "no percentage reading")

    def test_job_kind_and_cli_and_disabled(self):
        s = snap(acct("writer", "personal", 1, 90, jobs=["writing"]), acct("nocli", "personal", 2, 90, cli=None), acct("off", "personal", 3, 90, enabled=False), acct("gen", "vals", 1, 90))
        self.assertEqual(self.ids(s)[0], ["gen"])
        self.assertEqual(self.ids(s, job="writing")[0], ["writer", "gen"])

    def test_exclude_is_failover(self):
        s = snap(acct("a", "personal", 1, 90), acct("b", "vals", 1, 90))
        ids, why = self.ids(s, exclude={"a"})
        self.assertEqual(ids, ["b"])
        self.assertIn("excluded", why["a"])

    def test_naive_time_is_rejected(self):
        with self.assertRaises(pa.SnapshotError):
            pa.choose(snap(acct("a", "personal", 1, 90, read="2026-12-14T08:00:00")), NOW)

    # --- scoring ---
    def test_score_is_spare_times_reset_boost(self):
        usable, _ = self.ranked(snap(acct("a", "personal", 1, 70)))
        a = usable[0]
        self.assertEqual(a["spare_pct"], 50)
        self.assertAlmostEqual(a["hours_to_reset"], 135, places=2)
        self.assertAlmostEqual(a["score"], 50 * (1 + 24 / 135), places=2)

    def test_soon_reset_beats_more_spare(self):
        soon = acct("soon", "vals", 1, 50, resets="2026-12-14T15:00:00-08:00")  # spare 30, 6 h
        rich = acct("rich", "personal", 1, 90)  # spare 70, 135 h
        usable, _ = self.ranked(snap(rich, soon))
        self.assertEqual([u["id"] for u in usable], ["soon", "rich"])

    def test_soonest_live_window_sets_reset(self):
        two = acct("two", "personal", 1, None, windows={"five_hour": {"left_pct": 80, "resets": "2026-12-14T11:00:00-08:00"}, "weekly": {"left_pct": 60, "resets": LATER}})
        usable, _ = self.ranked(snap(two))
        self.assertAlmostEqual(usable[0]["hours_to_reset"], 2, places=2)
        self.assertEqual(usable[0]["window"], "weekly")

    def test_missing_reset_is_treated_as_168_hours(self):
        usable, _ = self.ranked(snap(acct("noreset", "personal", 1, 70, resets=None)))
        a = usable[0]
        self.assertTrue(a["reset_assumed"])
        self.assertEqual(a["hours_to_reset"], 168)
        self.assertAlmostEqual(a["score"], 50 * (1 + 24 / 168), places=2)

    def test_reset_under_one_hour_is_capped(self):
        usable, _ = self.ranked(snap(acct("imminent", "personal", 1, 70, resets="2026-12-14T09:10:00-08:00")))
        self.assertAlmostEqual(usable[0]["score"], 50 * (1 + 24 / 1), places=2)

    def test_custom_k_from_policy(self):
        usable, _ = self.ranked(snap(acct("a", "personal", 1, 70), reset_boost_k=0))
        self.assertEqual(usable[0]["score"], 50)

    # --- preference order: tie-break only ---
    def test_more_spare_beats_preference(self):
        s = snap(acct("personal1", "personal", 1, 30), acct("vals1", "vals", 1, 95))
        usable, _ = self.ranked(s)
        self.assertEqual(usable[0]["id"], "vals1")

    def test_equal_scores_tie_break_personal_stanford_other_vals(self):
        s = snap(acct("v", "vals", 1, 60), acct("o", "other", 1, 60), acct("st", "stanford", 1, 60), acct("p", "personal", 1, 60))
        ids, _ = self.ids(s)
        self.assertEqual(ids, ["p", "st", "o", "v"])

    def test_old_snapshot_order_is_replaced(self):
        s = snap(acct("v", "vals", 1, 60), acct("st", "stanford", 1, 60), order=["personal", "vals", "stanford", "other"])
        usable, _, policy, notes = pa.choose(s, NOW)
        self.assertEqual(policy["order"], ["personal", "stanford", "other", "vals"])
        self.assertEqual([u["id"] for u in usable], ["st", "v"])
        self.assertTrue(notes)

    def test_cursor_and_grok_count_as_personal_tier(self):
        s = snap(acct("cursor-ultra", "other", 9, 60, pool="ultra"), acct("v", "vals", 1, 60), acct("st", "stanford", 1, 60))
        ids, _ = self.ids(s)
        self.assertEqual(ids, ["cursor-ultra", "st", "v"])

    def test_rank_orders_within_a_group_on_ties(self):
        ids, _ = self.ids(snap(acct("b", "personal", 2, 80), acct("a", "personal", 1, 80)))
        self.assertEqual(ids, ["a", "b"])

    # --- selection ---
    def test_greedy_takes_top_score(self):
        usable, _ = self.ranked(snap(acct("small", "personal", 1, 30), acct("big", "vals", 1, 95)))
        self.assertEqual(pa.pick(usable, greedy=True)["id"], "big")

    def test_seed_is_deterministic(self):
        usable, _ = self.ranked(snap(acct("a", "personal", 1, 60), acct("b", "stanford", 1, 80), acct("c", "vals", 1, 40)))
        first = [pa.pick(usable, seed="7")["id"] for _ in range(20)]
        self.assertEqual(len(set(first)), 1)
        again = [pa.pick(usable, seed="7")["id"] for _ in range(20)]
        self.assertEqual(first, again)

    def test_weighted_random_follows_scores(self):
        usable, _ = self.ranked(snap(acct("big", "personal", 1, 80), acct("small", "stanford", 1, 35)))  # spare 60 vs 15
        counts = Counter(pa.pick(usable, seed=i)["id"] for i in range(3000))
        share = counts["big"] / 3000
        self.assertGreater(share, 0.72)
        self.assertLess(share, 0.88)  # expected 60/75 = 0.80
        self.assertGreater(counts["small"], 0)

    def test_all_zero_spare_still_picks(self):
        usable, _ = self.ranked(snap(acct("a", "personal", 1, 20), acct("b", "stanford", 1, 20)))
        self.assertIn(pa.pick(usable, seed=1)["id"], {"a", "b"})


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

    def test_seeded_cli_repeats_and_greedy_flag(self):
        s = snap(acct("a", "personal", 1, 60), acct("b", "stanford", 1, 80), acct("c", "vals", 1, 40))
        picks = {json.loads(self.run_cli(s, "--json", "--seed", "abc").stdout)["pick"]["id"] for _ in range(5)}
        self.assertEqual(len(picks), 1)
        greedy = json.loads(self.run_cli(s, "--json", "--greedy").stdout)
        self.assertEqual(greedy["pick"]["id"], "b")
        self.assertEqual([f["id"] for f in greedy["fallbacks"]], ["a", "c"])

    def test_all_under_reserve_exits_3(self):
        done = self.run_cli(snap(acct("a", "personal", 1, 5), acct("b", "vals", 1, 10)))
        self.assertEqual(done.returncode, 3)
        self.assertIn("NOTHING AVAILABLE", done.stdout)

    def test_bad_snapshot_exits_2(self):
        done = subprocess.run([sys.executable, str(HERE / "pick_account.py"), "--snapshot", "/nonexistent/accounts.json"], capture_output=True, text=True)
        self.assertEqual(done.returncode, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
