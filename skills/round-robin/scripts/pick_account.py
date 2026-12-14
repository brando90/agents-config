#!/usr/bin/env python3
"""Pick the AI account to run a heavy job on, from a JSON snapshot of account allowances.

Exit codes: 0 = an account was picked, 3 = nothing available (stop or wait), 2 = bad input.
Stdlib only. See ../references/snapshot-schema.md for the snapshot format.
"""
import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

DEFAULT_SNAPSHOT = "~/agent-sync/round-robin/accounts.json"
ENV_SNAPSHOT = "ROUND_ROBIN_SNAPSHOT"
EXIT_OK, EXIT_BAD_INPUT, EXIT_NOTHING = 0, 2, 3
BUILTIN_POLICY = {"order": ["personal", "vals", "stanford", "other"], "default_reserve_pct": 20, "stale_after_hours": 12}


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


def ago(delta):
    hours = delta.total_seconds() / 3600
    return f"{hours:.1f}h ago" if hours < 48 else f"{hours / 24:.1f}d ago"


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
        (expired if resets is not None and resets <= now else live).append((label, float(left)))
    if not live:
        if expired:
            return "only readings from windows that have since reset; re-read before use", None
        return "no percentage reading", None
    low = [f"{label} {left:g}% left" for label, left in live if left < reserve]
    if low:
        return f"{', '.join(low)} (reserve {reserve:g}%)", None
    tightest = min(live, key=lambda item: item[1])
    detail = {"window": tightest[0], "left_pct": tightest[1], "reserve_pct": reserve, "read": read.isoformat(), "age": ago(age), "expired_windows": [label for label, _ in expired]}
    return None, detail


def choose(snapshot, now, job="general", exclude=(), stale_hours=None):
    policy = {**BUILTIN_POLICY, **(snapshot.get("policy") or {})}
    order = policy["order"]
    group_index = {group: i for i, group in enumerate(order)}
    accounts = sorted(snapshot["accounts"], key=lambda a: (group_index.get(a.get("group"), len(order)), a.get("rank", 10**6)))
    usable, skipped = [], []
    for account in accounts:
        name = account.get("id", "?")
        if name in exclude:
            skipped.append({"id": name, "reason": "excluded by --exclude (hit a limit this run)"})
            continue
        reason, detail = evaluate(account, policy, now, job, stale_hours)
        if reason:
            skipped.append({"id": name, "reason": reason})
        else:
            usable.append({"id": name, "label": account.get("label", name), "cli": account["cli"], "how": account.get("how"), "group": account.get("group"), **detail})
    return usable, skipped, policy


def render(result):
    lines = []
    if result["pick"]:
        p = result["pick"]
        lines.append(f"USE: {p['id']} ({p['label']}) with cli: {p['cli']}")
        lines.append(f"why: {p['window']} {p['left_pct']:g}% left (reserve {p['reserve_pct']:g}%), read {p['read']} ({p['age']})")
        if p.get("how"):
            lines.append(f"how: {p['how']}")
        if result["fallbacks"]:
            lines.append("fallbacks, in order: " + ", ".join(f"{f['id']} ({f['cli']})" for f in result["fallbacks"]))
    else:
        lines.append("NOTHING AVAILABLE: stop or wait. Do not fall back to paid credits, overage or a Cursor cloud agent.")
    if result["skipped"]:
        lines.append("skipped:")
        lines += [f"  {s['id']}: {s['reason']}" for s in result["skipped"]]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Pick the best AI account for a heavy or unattended job.")
    parser.add_argument("--snapshot", help=f"snapshot JSON path (default: env var {ENV_SNAPSHOT}, else {DEFAULT_SNAPSHOT})")
    parser.add_argument("--job", default="general", help="job kind; accounts with a 'jobs' list only serve those kinds (for example writing)")
    parser.add_argument("--exclude", default="", help="comma-separated account ids to skip, for failover after a limit hit")
    parser.add_argument("--stale-hours", type=float, help="override the staleness limit for every account")
    parser.add_argument("--now", help="ISO 8601 time to treat as now (tests)")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    args = parser.parse_args(argv)
    path = args.snapshot or os.environ.get(ENV_SNAPSHOT) or DEFAULT_SNAPSHOT
    try:
        snapshot = load_snapshot(path)
        now = parse_time(args.now, "--now") if args.now else datetime.now(timezone.utc)
        usable, skipped, policy = choose(snapshot, now, args.job, {s for s in args.exclude.split(",") if s}, args.stale_hours)
    except SnapshotError as err:
        print(f"pick_account: {err}", file=sys.stderr)
        return EXIT_BAD_INPUT
    result = {"snapshot": str(Path(path).expanduser()), "now": now.isoformat(), "job": args.job, "order": policy["order"], "pick": usable[0] if usable else None, "fallbacks": usable[1:], "skipped": skipped}
    print(json.dumps(result, indent=2) if args.json else render(result))
    return EXIT_OK if usable else EXIT_NOTHING


if __name__ == "__main__":
    sys.exit(main())
