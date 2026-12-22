#!/usr/bin/env python3
"""Pick the AI account to run a heavy job on, from a JSON snapshot of account allowances.

Eligible accounts are fresh and above their reserve. Each is scored by its spare
allowance, boosted when its window resets soon:

    spare = pct_left - reserve
    score = spare * (1 + k / max(hours_to_reset, 1)),  k = 24 by default

The pick is a weighted random draw in proportion to score, so concurrent jobs spread
across accounts; --greedy takes the top score instead, and --seed makes the draw
reproducible. The preference order only breaks ties.

Exit codes: 0 = an account was picked, 3 = nothing available (stop or wait), 2 = bad input.
Stdlib only. See ../references/snapshot-schema.md for the snapshot format.
"""
import argparse
import json
import os
import random
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

DEFAULT_SNAPSHOT = "~/agent-sync/round-robin/accounts.json"
ENV_SNAPSHOT = "ROUND_ROBIN_SNAPSHOT"
EXIT_OK, EXIT_BAD_INPUT, EXIT_NOTHING = 0, 2, 3
DEFAULT_ORDER = ["personal", "stanford", "other", "vals"]
LEGACY_ORDERS = [["personal", "vals", "stanford", "other"]]
# Accounts the snapshot files under another group but that belong to the personal tier.
PERSONAL_TIER_IDS = {"cursor-ultra", "grok-ultra"}
BUILTIN_POLICY = {"order": DEFAULT_ORDER, "default_reserve_pct": 20, "stale_after_hours": 12, "reset_boost_k": 24, "default_reset_hours": 168}


class SnapshotError(Exception):
    pass


def parse_time(value, where):
    if value is None:
        return None
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        raise SnapshotError(f"{where}: {value!r} is not an ISO 8601 time")
    if parsed.tzinfo is None:
        raise SnapshotError(f"{where}: {value!r} has no UTC offset (write 2026-12-14T07:25:00-08:00)")
    return parsed


def load_snapshot(path):
    try:
        data = json.loads(Path(path).expanduser().read_text())
    except OSError as err:
        raise SnapshotError(f"cannot read snapshot {path}: {err}")
    except json.JSONDecodeError as err:
        raise SnapshotError(f"snapshot {path} is not valid JSON: {err}")
    if not isinstance(data, dict) or not isinstance(data.get("accounts"), list):
        raise SnapshotError(f"snapshot {path} needs an 'accounts' list")
    return data


def add_local_copilot(snapshot):
    """Only the native login on this machine can establish Copilot availability."""
    adapter = Path.home() / ".local/bin/copilot-rr"
    accounts = snapshot["accounts"]
    accounts[:] = [a for a in accounts if a.get("id") != "github-copilot"]
    if not os.access(adapter, os.X_OK):
        return
    try:
        result = subprocess.run([str(adapter), "--snapshot-row"], check=True,
                                capture_output=True, text=True, timeout=25)
        account = json.loads(result.stdout)
        if not isinstance(account, dict) or account.get("id") != "github-copilot":
            raise ValueError("unexpected account")
    except (OSError, ValueError, subprocess.SubprocessError):
        account = {"id": "github-copilot", "enabled": False,
                   "disabled_reason": "local login, plan or allowance unavailable"}
    accounts.append(account)


def ago(delta):
    hours = delta.total_seconds() / 3600
    return f"{hours:.1f}h ago" if hours < 48 else f"{hours / 24:.1f}d ago"


def resolve_policy(snapshot):
    """Merge the snapshot policy over the built-in one; an old preference order is replaced by the current default."""
    policy = {**BUILTIN_POLICY, **(snapshot.get("policy") or {})}
    notes = []
    order = policy.get("order")
    if not isinstance(order, list) or order in LEGACY_ORDERS:
        if isinstance(order, list):
            notes.append(f"snapshot policy.order {order} is the old order; using {DEFAULT_ORDER} (personal, Stanford, other keys, Vals last)")
        policy["order"] = list(DEFAULT_ORDER)
    return policy, notes


def evaluate(account, policy, now, job, stale_override):
    """Return (reason_skipped, detail). reason_skipped is None when the account is usable."""
    name = account.get("id", "?")
    if account.get("enabled", True) is False:
        return account.get("disabled_reason") or "disabled in snapshot", None
    jobs = account.get("jobs")
    if jobs and job not in jobs:
        return f"only for {'/'.join(jobs)} jobs, not {job}", None
    if not account.get("cli"):
        return "no CLI to launch it with", None
    read = parse_time(account.get("read"), f"{name}.read")
    if read is None:
        return "no read time", None
    if account.get("stale"):
        return "marked stale: " + (account.get("stale_note") or "no reason given"), None
    limit_hours = stale_override or account.get("stale_after_hours") or policy["stale_after_hours"]
    age = now - read
    if age > timedelta(hours=limit_hours):
        return f"stale: read {ago(age)}, limit {limit_hours}h", None
    reserve = account.get("reserve_pct")
    reserve = policy["default_reserve_pct"] if reserve is None else reserve
    live, expired = [], []
    for label, window in (account.get("windows") or {}).items():
        left = (window or {}).get("left_pct")
        if left is None:
            continue
        resets = parse_time(window.get("resets"), f"{name}.windows.{label}.resets")
        (expired if resets is not None and resets <= now else live).append((label, float(left), resets))
    if not live:
        if expired:
            return "only readings from windows that have since reset; re-read before use", None
        return "no percentage reading", None
    low = [f"{label} {left:g}% left" for label, left, _ in live if left < reserve]
    if low:
        return f"{', '.join(low)} (reserve {reserve:g}%)", None
    tightest = min(live, key=lambda item: item[1])
    # Credits expire at the soonest upcoming reset among the live windows.
    resets = [r for _, _, r in live if r is not None]
    if resets:
        soonest = min(resets)
        hours_to_reset = max((soonest - now).total_seconds() / 3600, 0.0)
        reset_source = soonest.isoformat()
    else:
        hours_to_reset = float(policy["default_reset_hours"])
        reset_source = None
    spare = tightest[1] - float(reserve)
    k = float(policy["reset_boost_k"])
    score = spare * (1 + k / max(hours_to_reset, 1.0))
    detail = {
        "window": tightest[0], "left_pct": tightest[1], "reserve_pct": reserve,
        "spare_pct": spare, "hours_to_reset": round(hours_to_reset, 2), "reset": reset_source,
        "reset_assumed": reset_source is None, "score": round(score, 3),
        "read": read.isoformat(), "age": ago(age), "expired_windows": [label for label, _, _ in expired],
    }
    return None, detail


def preference_key(order):
    group_index = {group: i for i, group in enumerate(order)}

    def key(item):
        return (group_index.get(item["group"], len(order)), item["rank"], item["id"])
    return key


def choose(snapshot, now, job="general", exclude=(), stale_hours=None):
    """Return (usable sorted by score desc then preference, skipped, policy, notes)."""
    policy, notes = resolve_policy(snapshot)
    order = policy["order"]
    usable, skipped = [], []
    for account in snapshot["accounts"]:
        name = account.get("id", "?")
        if name in exclude:
            skipped.append({"id": name, "reason": "excluded by --exclude (hit a limit this run)"})
            continue
        reason, detail = evaluate(account, policy, now, job, stale_hours)
        if reason:
            skipped.append({"id": name, "reason": reason})
            continue
        group = account.get("group")
        if name in PERSONAL_TIER_IDS or account.get("pool") == "ultra":
            group = "personal"
        try:
            rank = float(account.get("rank", 10**6))
        except (TypeError, ValueError):
            rank = 10**6
        usable.append({"id": name, "label": account.get("label", name), "cli": account["cli"], "how": account.get("how"), "group": group, "rank": rank, **detail})
    usable.sort(key=preference_key(order))
    usable.sort(key=lambda u: -u["score"])
    total = sum(u["score"] for u in usable)
    for u in usable:
        u["weight"] = round(u["score"] / total, 4) if total > 0 else round(1 / len(usable), 4)
    return usable, skipped, policy, notes


def pick(usable, greedy=False, seed=None):
    """Choose one eligible account: the top score if greedy, else weighted random by score."""
    if not usable:
        return None
    if greedy:
        return usable[0]
    weights = [u["score"] for u in usable]
    if sum(weights) <= 0:
        weights = [1.0] * len(usable)
    return random.Random(seed).choices(usable, weights=weights, k=1)[0]


def render(result):
    lines = []
    if result.get("notes"):
        lines += [f"note: {n}" for n in result["notes"]]
    if result["pick"]:
        p = result["pick"]
        lines.append(f"USE: {p['id']} ({p['label']}) with cli: {p['cli']}")
        reset = f"reset in {p['hours_to_reset']:g}h" + (" (assumed, no reset time)" if p["reset_assumed"] else "")
        lines.append(f"why: {p['window']} {p['left_pct']:g}% left (reserve {p['reserve_pct']:g}%), spare {p['spare_pct']:g}, {reset}, score {p['score']:g}, chance {p['weight'] * 100:.0f}%; read {p['read']} ({p['age']})")
        lines.append(f"mode: {result['mode']}")
        if p.get("how"):
            lines.append(f"how: {p['how']}")
        if result["fallbacks"]:
            lines.append("fallbacks, by score: " + ", ".join(f"{f['id']} ({f['cli']}, score {f['score']:g})" for f in result["fallbacks"]))
    else:
        lines.append("NOTHING AVAILABLE: stop or wait for the earliest reset named below. Do not fall back to paid credits, overage or top-ups.")
    if result["skipped"]:
        lines.append("skipped:")
        lines += [f"  {s['id']}: {s['reason']}" for s in result["skipped"]]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Pick an AI account for a heavy or unattended job, weighted by spare credits and how soon they reset.")
    parser.add_argument("--snapshot", help=f"snapshot JSON path (default: env var {ENV_SNAPSHOT}, else {DEFAULT_SNAPSHOT})")
    parser.add_argument("--job", default="general", help="job kind; accounts with a 'jobs' list only serve those kinds (for example writing)")
    parser.add_argument("--exclude", default="", help="comma-separated account ids to skip, for failover after a limit hit")
    parser.add_argument("--stale-hours", type=float, help="override the staleness limit for every account")
    parser.add_argument("--greedy", action="store_true", help="take the top score instead of a weighted random draw")
    parser.add_argument("--seed", help="seed for the weighted random draw (reproducible picks)")
    parser.add_argument("--now", help="ISO 8601 time to treat as now (tests)")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    args = parser.parse_args(argv)
    path = args.snapshot or os.environ.get(ENV_SNAPSHOT) or DEFAULT_SNAPSHOT
    try:
        snapshot = load_snapshot(path)
        if not args.now and Path(path).expanduser().resolve() == Path(DEFAULT_SNAPSHOT).expanduser().resolve():
            add_local_copilot(snapshot)
        now = parse_time(args.now, "--now") if args.now else datetime.now(timezone.utc)
        usable, skipped, policy, notes = choose(snapshot, now, args.job, {s for s in args.exclude.split(",") if s}, args.stale_hours)
    except SnapshotError as err:
        print(f"pick_account: {err}", file=sys.stderr)
        return EXIT_BAD_INPUT
    chosen = pick(usable, args.greedy, args.seed)
    mode = "greedy (top score)" if args.greedy else (f"weighted random by score (seed {args.seed})" if args.seed is not None else "weighted random by score")
    result = {
        "snapshot": str(Path(path).expanduser()), "now": now.isoformat(), "job": args.job, "mode": mode,
        "order": policy["order"], "reset_boost_k": policy["reset_boost_k"], "notes": notes,
        "pick": chosen, "fallbacks": [u for u in usable if u is not chosen], "ranked": usable, "skipped": skipped,
    }
    print(json.dumps(result, indent=2) if args.json else render(result))
    return EXIT_OK if chosen else EXIT_NOTHING


if __name__ == "__main__":
    sys.exit(main())
