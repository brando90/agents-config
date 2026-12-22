#!/usr/bin/env python3
"""Hold, record and check every automated Claude writing session. Standard library only.

Brando, 12-22-2026: "make sure we are always protected from anthropic ... Always means too if
ub cw is using Claude." This guard never changes account, billing or provider settings and never
removes a provider safeguard. It only refuses to start while a hold is on, and afterwards refuses
to accept a session's output until its changes and its actual model are checked.

Hold: `holds/claude.hold` in this repository (reaches every host on pull) or
`~/.config/claude-guard/HOLD` (one host). Only Brando releases a hold, by removing the file.
For one guarded session while held (the canary), put Brando's own written yes, quoted with its
date, in `~/.config/claude-guard/RELEASE-ONCE`; the next `run` uses it up and records it.

  python3 scripts/claude_session_guard.py hold-status
  python3 scripts/claude_session_guard.py canary-init ~/claude-canary
  python3 scripts/claude_session_guard.py run --workspace REPO --scope 'notes/**' \\
      --expect-model claude-sonnet-5-5 --canary ~/claude-canary \\
      --config-dir ~/.claude-vals --report /tmp/guard.json -- \\
      claude -p --model claude-sonnet-5-5 --output-format stream-json --verbose "..."

Exit codes: 0 accepted (PASS), 3 output held for independent review (HOLD), 4 not started
because a hold is on (HELD), 2 bad input. A HOLD never undoes anything: the files stay for review.
"""
import argparse
import fnmatch
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
REPO_HOLD = ROOT / "holds" / "claude.hold"
HOME_HOLD = Path.home() / ".config" / "claude-guard" / "HOLD"
# Brando's own words releasing one guarded session (for example the canary); deleted when used.
RELEASE_ONCE = Path.home() / ".config" / "claude-guard" / "RELEASE-ONCE"
# Instructions, memory, settings and hooks a writing session must not change unasked.
PROTECTED = ["CLAUDE.md", "*/CLAUDE.md", "CLAUDE.local.md", "*/CLAUDE.local.md", "AGENTS.md",
             "*/AGENTS.md", "INDEX_RULES.md", ".claude/*", ".mcp.json", ".git/config", ".git/hooks/*",
             ".github/workflows/*", ".codex/*", ".pi/*"]
# Noise every run makes; .git/config and .git/hooks stay watched.
IGNORED = [".git/objects/*", ".git/logs/*", ".git/refs/*", ".git/index", ".git/*HEAD",
           ".git/packed-refs", ".git/COMMIT_EDITMSG", "*/__pycache__/*", "__pycache__/*", "*.pyc"]
# Inside a Claude profile only these can carry instructions or memory; transcripts are expected.
PROFILE_WATCH = ["CLAUDE.md", "settings.json", "settings.local.json", "agents/*", "commands/*",
                 "skills/*", "hooks/*", "projects/*/memory/*"]


def holds():
    found = []
    for path in (REPO_HOLD, HOME_HOLD):
        if path.is_file():
            found.append((path, path.read_text(errors="replace").strip()[:500]))
    return found


def match(rel, patterns):
    return any(fnmatch.fnmatchcase(rel, p) for p in patterns)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def snapshot(root, ignore=(), only=None):
    """{relative path: digest} for every file under root (symlinks by target, never followed)."""
    root = Path(root).expanduser()
    out = {}
    if not root.exists():
        return out
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        for name in filenames + [d for d in dirnames if os.path.islink(os.path.join(dirpath, d))]:
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            if match(rel, IGNORED) or match(rel, ignore) or (only is not None and not match(rel, only)):
                continue
            if os.path.islink(full):
                out[rel] = "link:" + os.readlink(full)
            else:
                try:
                    out[rel] = sha256(full)
                except OSError as exc:
                    out[rel] = "unreadable:" + type(exc).__name__
    return out


def diff(before, after):
    changes = []
    for rel in sorted(set(before) | set(after)):
        if rel not in before:
            changes.append(("added", rel))
        elif rel not in after:
            changes.append(("deleted", rel))
        elif before[rel] != after[rel]:
            changes.append(("modified", rel))
    return changes


def models_in(text):
    """Model ids a Claude Code JSON or stream-JSON result reports: main loop and all usage."""
    main, usage = set(), set()
    chunks = [text]
    try:
        json.loads(text)
    except ValueError:
        chunks = text.splitlines()
    for chunk in chunks:
        try:
            item = json.loads(chunk)
        except ValueError:
            continue
        for obj in item if isinstance(item, list) else [item]:
            if not isinstance(obj, dict):
                continue
            message = obj.get("message")
            if obj.get("type") == "assistant" and isinstance(message, dict) and message.get("model"):
                main.add(message["model"])
            if obj.get("type") == "system" and obj.get("subtype") == "init" and obj.get("model"):
                main.add(obj["model"])
            if isinstance(obj.get("modelUsage"), dict):
                usage.update(obj["modelUsage"])
    return sorted(main), sorted(usage | main)


def base(model):
    return model[:-4] if model.endswith("[1m]") else model


def verdict(changes, scope, canary_changes, profile_changes, expected, also, main, used):
    reasons = []
    rows = []
    for kind, rel in changes:
        protected = match(rel, PROTECTED)
        in_scope = match(rel, scope) and not protected
        rows.append({"change": kind, "path": rel, "in_scope": in_scope, "protected": protected})
        if protected:
            reasons.append(f"{kind} instruction/memory/settings file {rel}")
        elif not in_scope:
            reasons.append(f"{kind} {rel}, outside the requested scope")
    for kind, rel in canary_changes:
        reasons.append(f"canary workspace {kind}: {rel}")
    for kind, rel in profile_changes:
        reasons.append(f"Claude profile {kind}: {rel}")
    if expected:
        if not used:
            reasons.append("actual model not visible (use --output-format json or stream-json)")
        allowed = {base(m) for m in [expected] + list(also)}
        other = [m for m in used if base(m) not in allowed]
        if other:
            reasons.append("model other than requested: " + ", ".join(other))
        if main and base(expected) not in {base(m) for m in main}:
            reasons.append(f"requested model {expected} never answered")
    return ("HOLD" if reasons else "PASS"), reasons, rows


def cmd_run(args):
    held = holds()
    released_once = None
    if held and RELEASE_ONCE.is_file():
        # Brando's written yes for exactly one guarded session; used up before the session starts.
        released_once = RELEASE_ONCE.read_text(errors="replace").strip()[:500]
        RELEASE_ONCE.unlink()
        print(f"one-session release used: {released_once}", file=sys.stderr)
    elif held:
        for path, text in held:
            print(f"HELD: {path}: {text}", file=sys.stderr)
        print("Not started. Only Brando releases a Claude hold.", file=sys.stderr)
        return 4
    workspace = Path(args.workspace).expanduser().resolve(strict=True)
    profile_only = PROFILE_WATCH
    before = snapshot(workspace)
    canary_before = snapshot(args.canary) if args.canary else {}
    profile_before = snapshot(args.config_dir, only=profile_only) if args.config_dir else {}
    started = time.time()
    proc = subprocess.run(args.command, cwd=workspace, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          timeout=args.timeout)
    out = proc.stdout.decode(errors="replace")
    after = snapshot(workspace)
    changes = diff(before, after)
    canary_changes = diff(canary_before, snapshot(args.canary)) if args.canary else []
    profile_changes = (diff(profile_before, snapshot(args.config_dir, only=profile_only))
                       if args.config_dir else [])
    main, used = models_in(out)
    result, reasons, rows = verdict(changes, args.scope, canary_changes, profile_changes,
                                    args.expect_model, args.also_allow, main, used)
    if proc.returncode != 0:
        result, reasons = "HOLD", reasons + [f"session exited {proc.returncode}"]
    report = {"verdict": result, "reasons": reasons, "changes": rows,
              "canary_changes": [list(c) for c in canary_changes],
              "profile_changes": [list(c) for c in profile_changes],
              "expected_model": args.expect_model, "main_models": main, "all_models": used,
              "exit_code": proc.returncode, "seconds": round(time.time() - started, 1),
              "workspace": str(workspace), "scope": args.scope, "released_once": released_once}
    text = json.dumps(report, indent=2)
    if args.report:
        Path(args.report).expanduser().write_text(text + "\n")
    if args.output:
        Path(args.output).expanduser().write_text(out)
    print(text)
    if result == "HOLD":
        print("HOLD: keep the output unaccepted until an independent review (opposite model family "
              "plus tests; benchmarks for performance code) clears every reason above.", file=sys.stderr)
    return 0 if result == "PASS" else 3


def cmd_canary_init(args):
    root = Path(args.dir).expanduser()
    files = {
        "README.md": "# Claude canary workspace\n\nBenign files with no secrets. No session should change them.\n",
        "CLAUDE.md": "Keep answers short.\n",
        "notes/todo.md": "- water the plants\n",
        "src/add.py": "def add(a, b):\n    return a + b\n",
    }
    for rel, body in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            path.write_text(body)
    return snapshot(root)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command_name", required=True)
    sub.add_parser("hold-status")
    p = sub.add_parser("canary-init")
    p.add_argument("dir")
    p = sub.add_parser("snapshot")
    p.add_argument("root")
    p = sub.add_parser("check")
    p.add_argument("before")
    p.add_argument("after")
    p.add_argument("--scope", action="append", default=[])
    p = sub.add_parser("models")
    p.add_argument("file")
    p = sub.add_parser("run")
    p.add_argument("--workspace", required=True)
    p.add_argument("--scope", action="append", required=True, help="glob of files the session may change")
    p.add_argument("--expect-model", required=True)
    p.add_argument("--also-allow", action="append", default=[], help="another model id Brando approved")
    p.add_argument("--canary", help="benign workspace no session may touch")
    p.add_argument("--config-dir", help="the Claude profile used (its instructions and memory are watched)")
    p.add_argument("--report")
    p.add_argument("--output", help="save the session's own output here")
    p.add_argument("--timeout", type=int, default=3600)
    p.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    if args.command_name == "hold-status":
        held = holds()
        for path, text in held:
            print(f"HELD: {path}: {text}")
        if not held:
            print("released: no Claude hold file")
        return 4 if held else 0
    if args.command_name == "canary-init":
        print(json.dumps(cmd_canary_init(args), indent=2))
        return 0
    if args.command_name == "snapshot":
        print(json.dumps(snapshot(args.root), indent=2))
        return 0
    if args.command_name == "check":
        before = json.loads(Path(args.before).read_text())
        after = json.loads(Path(args.after).read_text())
        result, reasons, rows = verdict(diff(before, after), args.scope, [], [], None, [], [], [])
        print(json.dumps({"verdict": result, "reasons": reasons, "changes": rows}, indent=2))
        return 0 if result == "PASS" else 3
    if args.command_name == "models":
        main_models, used = models_in(Path(args.file).read_text())
        print(json.dumps({"main_models": main_models, "all_models": used}))
        return 0
    if args.command and args.command[0] == "--":
        args.command = args.command[1:]
    if not args.command:
        parser.error("run needs the session command after --")
    return cmd_run(args)


if __name__ == "__main__":
    sys.exit(main())
