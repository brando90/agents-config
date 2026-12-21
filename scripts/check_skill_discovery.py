#!/usr/bin/env python3
"""Check which agent clients find project skills and instruction files.

Builds one throwaway git repository per client and case, puts a canary skill
(and sometimes a canary instruction file) in it and asks the client one
question. Prints which canaries each client found, then deletes the repos.

Read `skills/README.md#share-skills-with-every-client` for the layout this
checks. Uses the signed-in subscription clients only: provider API key
variables are removed from every child process. A normal run makes one short
model call per client and case. `--no-model` makes none: it reads Codex's
rendered prompt and Grok's `inspect` report instead.

    python3 scripts/check_skill_discovery.py                 # all clients, all cases
    python3 scripts/check_skill_discovery.py --no-model      # Codex and Grok listings only
    python3 scripts/check_skill_discovery.py --clients grok,antigravity --cases agents-link
"""
import argparse
import json
import os
import secrets
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor

SKILL = "canary-skill-check"
PROMPT = (
    "Without running commands or reading files, list the names of the skills available "
    "to you. If a skill named canary-skill-check is available, quote its check phrase. "
    "Also quote any check phrase from your project instructions. Write NONE for anything "
    "you cannot find."
)
# (case, skill folder, real folder or symlink, instruction file or None)
CASES = [
    ("claude-real", ".claude/skills", "real", "CLAUDE.md"),
    ("claude-link", ".claude/skills", "link", None),
    ("agents-real", ".agents/skills", "real", "AGENTS.md"),
    ("agents-link", ".agents/skills", "link", None),
    ("cursor-real", ".cursor/skills", "real", "GEMINI.md"),
    ("agent-real", ".agent/skills", "real", None),
    ("gemini-real", ".gemini/skills", "real", None),
    ("grok-real", ".grok/skills", "real", None),
]
KEY_VARS = ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "CODEX_API_KEY", "XAI_API_KEY",
            "GROK_API_KEY", "GEMINI_API_KEY", "GOOGLE_API_KEY", "CURSOR_API_KEY")


def model_command(client, timeout):
    """Return the one-shot command for a client, or None if it is not installed."""
    commands = {
        "claude": ["claude", "-p", PROMPT, "--model", "claude-sonnet-5-5", "--effort", "low",
                   "--tools", "Skill", "--setting-sources", "project,local",
                   "--no-session-persistence", "--output-format", "stream-json", "--verbose"],
        "codex": ["codex", "exec", "--json", "--ephemeral", "-s", "read-only",
                  "-c", 'model_reasoning_effort="low"', PROMPT],
        "cursor": ["agent", "-p", PROMPT, "--mode", "ask", "--trust",
                   "--output-format", "stream-json"],
        "antigravity": ["agy", "-p", PROMPT, "--mode", "plan", "--effort", "low",
                        "--output-format", "json", "--print-timeout", "%ds" % (timeout - 10)],
        "grok": ["grok", "-p", PROMPT, "--effort", "low", "--output-format", "json"],
    }
    command = commands[client]
    return command if shutil.which(command[0]) else None


def child_env(extra=None):
    env = {k: v for k, v in os.environ.items() if k not in KEY_VARS}
    env.update(extra or {})
    return env


def run(command, cwd, timeout, env):
    start = time.time()
    try:
        done = subprocess.run(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                              capture_output=True, text=True, timeout=timeout)
        out, code = done.stdout + "\n" + done.stderr, done.returncode
    except subprocess.TimeoutExpired as err:
        out = (err.stdout or b"").decode() if isinstance(err.stdout, bytes) else (err.stdout or "")
        out, code = out + "\nTIMEOUT", "timeout"
    return out, code, round(time.time() - start)


def write_skill(folder, name, phrase):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "SKILL.md"), "w") as handle:
        handle.write("---\nname: %s\ndescription: Discovery canary. Its check phrase is %s.\n"
                     "---\n\n# Canary skill check\n\nReply with %s.\n" % (name, phrase, phrase))


def build_repo(root, skill_dir, layout, entry, skill_phrase, entry_phrase):
    os.makedirs(root)
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    with open(os.path.join(root, "README.md"), "w") as handle:
        handle.write("# Canary repository\n")
    target = os.path.join(root, skill_dir, SKILL)
    if layout == "real":
        write_skill(target, SKILL, skill_phrase)
    else:
        write_skill(os.path.join(root, "skill-src", SKILL), SKILL, skill_phrase)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        os.symlink(os.path.join("..", "..", "skill-src", SKILL), target)
    if entry:
        with open(os.path.join(root, entry), "w") as handle:
            handle.write("# Project instructions\n\nThe project check phrase is %s.\n" % entry_phrase)
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    subprocess.run(["git", "-c", "user.email=canary@example.invalid", "-c", "user.name=canary",
                    "commit", "-qm", "canary"], cwd=root, check=True)


def listing(client, cwd, timeout, extra_env=None):
    """Read the skills a client loads without a model call (Codex and Grok only)."""
    if client == "codex" and shutil.which("codex"):
        return run(["codex", "debug", "prompt-input"], cwd, timeout, child_env(extra_env))[0]
    if client == "grok" and shutil.which("grok"):
        return run(["grok", "inspect", "--json"], cwd, timeout, child_env(extra_env))[0]
    return None


def verdict(text, phrase):
    if text is None:
        return "-"
    return "yes" if phrase and phrase in text else "no"


def check_case(client, case, work, args, lock, results):
    name, skill_dir, layout, entry = case
    skill_phrase = "SKL-" + secrets.token_hex(4)
    entry_phrase = "ENT-" + secrets.token_hex(4) if entry else None
    root = os.path.join(work, client, name)
    build_repo(root, skill_dir, layout, entry, skill_phrase, entry_phrase)
    row = {"client": client, "case": name, "skill_dir": skill_dir, "layout": layout,
           "entry": entry or ""}
    grok_trust = {"GROK_FOLDER_TRUST": "0"} if client == "grok" else None
    listed = listing(client, root, args.timeout, grok_trust)
    row["listed_skill"] = verdict(listed, skill_phrase)
    row["listed_entry"] = verdict(listed, entry_phrase) if entry else "-"
    if entry and client == "grok" and listed is not None:
        # grok inspect reports instruction files by path, not by content.
        paths = (os.path.join(root, entry), os.path.join(os.path.realpath(root), entry))
        found = any(p.lower() in listed.lower() for p in paths)  # macOS paths ignore case
        row["listed_entry"] = "yes" if found else "no"
    if client == "grok":
        row["listed_untrusted"] = verdict(listing(client, root, args.timeout), skill_phrase)
    if not args.no_model:
        command = model_command(client, args.timeout)
        if command is None:
            row["answer_skill"] = row["answer_entry"] = "not installed"
        else:
            text, code, secs = run(command, root, args.timeout, child_env(grok_trust))
            lowered = text.lower()
            if "authentication required" in lowered or "not logged in" in lowered:
                row["answer_skill"] = row["answer_entry"] = "signed out"
            elif "usage limit" in lowered or "quota exceeded" in lowered:
                row["answer_skill"] = row["answer_entry"] = "usage limit"
            else:
                row["answer_skill"] = verdict(text, skill_phrase)
                row["answer_entry"] = verdict(text, entry_phrase) if entry else "-"
            row["exit"], row["seconds"] = code, secs
            if args.keep:
                with open(os.path.join(root, "..", name + ".out.txt"), "w") as handle:
                    handle.write(text)
    with lock:
        results.append(row)
        print("%-12s %-12s skill=%s/%s entry=%s/%s" % (
            client, name, row["listed_skill"], row.get("answer_skill", "-"),
            row["listed_entry"], row.get("answer_entry", "-")), file=sys.stderr, flush=True)


def user_level(work, args):
    """Check user-level folders with a temporary HOME (Codex and Grok, no model call)."""
    home = os.path.join(work, "home")
    folders = {".agents/skills": None, ".claude/skills": None, ".codex/skills": None,
               ".cursor/skills": None, ".gemini/config/skills": None, ".gemini/skills": None}
    for folder in folders:
        phrase = "USR-" + secrets.token_hex(4)
        label = "canary-user-" + folder.strip(".").replace("/", "-").replace(".", "")
        write_skill(os.path.join(home, folder, label), label, phrase)
        folders[folder] = phrase
    repo = os.path.join(work, "user-level-repo")
    build_repo(repo, ".grok/skills", "real", None, "SKL-unused", None)
    rows = []
    real_home = os.path.expanduser("~")
    homes = {
        "codex": {"HOME": home, "CODEX_HOME": os.environ.get("CODEX_HOME", os.path.join(real_home, ".codex"))},
        "grok": {"HOME": home, "GROK_HOME": os.environ.get("GROK_HOME", os.path.join(real_home, ".grok"))},
    }
    for client, extra in homes.items():
        if client not in args.clients:
            continue
        text = listing(client, repo, args.timeout, extra)
        for folder, phrase in folders.items():
            rows.append({"client": client, "user_folder": "~/" + folder, "listed": verdict(text, phrase)})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--clients", default="claude,codex,cursor,antigravity,grok")
    parser.add_argument("--cases", default=",".join(c[0] for c in CASES))
    parser.add_argument("--timeout", type=int, default=180, help="seconds per call")
    parser.add_argument("--no-model", action="store_true", help="skip model calls")
    parser.add_argument("--keep", action="store_true", help="keep the repos and raw answers")
    parser.add_argument("--json", help="also write the results to this file")
    args = parser.parse_args()
    args.clients = [c for c in args.clients.split(",") if c]
    cases = [c for c in CASES if c[0] in args.cases.split(",")]
    work = tempfile.mkdtemp(prefix="skill-discovery-")
    lock, results = threading.Lock(), []
    try:
        jobs = [(client, case) for client in args.clients for case in cases]
        with ThreadPoolExecutor(max_workers=len(args.clients)) as pool:
            per_client = {client: [c for c in cases] for client in args.clients}
            futures = [pool.submit(lambda cl: [check_case(cl, case, work, args, lock, results)
                                               for case in per_client[cl]], client)
                       for client in args.clients]
            for future in futures:
                future.result()
        user_rows = user_level(work, args)
    finally:
        if args.keep:
            print("Kept %s" % work, file=sys.stderr)
        else:
            shutil.rmtree(work, ignore_errors=True)
    results.sort(key=lambda r: (r["client"], [c[0] for c in CASES].index(r["case"])))
    print("| Client | Case | Skill folder | Layout | Skill listed | Skill answered | Entry file | Entry listed | Entry answered |")
    print("|---|---|---|---|---|---|---|---|---|")
    for r in results:
        print("| %s | %s | `%s` | %s | %s | %s | %s | %s | %s |" % (
            r["client"], r["case"], r["skill_dir"], r["layout"], r["listed_skill"],
            r.get("answer_skill", "-"), r["entry"] or "-", r["listed_entry"], r.get("answer_entry", "-")))
    grok_rows = [r for r in results if r["client"] == "grok"]
    if grok_rows:
        print("\nGrok without folder trust listed the project skill in %d of %d cases."
              % (sum(r["listed_untrusted"] == "yes" for r in grok_rows), len(grok_rows)))
    if user_rows:
        print("\n| Client | User folder (temporary HOME) | Listed |\n|---|---|---|")
        for r in user_rows:
            print("| %s | `%s` | %s |" % (r["client"], r["user_folder"], r["listed"]))
    if args.json:
        with open(args.json, "w") as handle:
            json.dump({"project": results, "user": user_rows, "jobs": len(jobs)}, handle, indent=1)


if __name__ == "__main__":
    main()
