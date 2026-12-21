#!/usr/bin/env python3
"""Run one QA prompt through the four Mega QA seats and collate the verdicts (12-07-2026).

The four slots follow skills/mega-qa/references/procedure.md: agy (Gemini), claude (Claude Code),
codex (Codex) and cursor-grok (Cursor or Grok, together one seat). Every slot always appears in
the summary. A slot that is not ok (not-installed, gated, timeout, crash, no-verdict, truncated,
not-run) is a MISSING SEAT: it is never filled by a second review from another provider, and
only Brando can waive it. A run with a missing seat is INCOMPLETE and exits 2.

Each seat runs on a throwaway snapshot of --workdir (tracked and non-ignored files only, no .git,
no links leaving the tree), copied fresh for every launch form, in its own process group, with
an environment allowlist (no GitHub tokens, no provider API keys, nothing named like a secret),
a hard deadline and an output cap. Every helper process (preflight, version probe, git) runs in
a tracked process group too, and the runner is a Linux child subreaper, so a descendant that
left its group is still found and killed. Reviewers are told to return text only; this is not a
sandbox, and the config file and environment are trusted input (see README). Output files are
private to the user (umask 077).

Exit codes: 0 all four seats MERGE; 1 some reporting seat says DO-NOT-MERGE (even if another seat
is missing); 2 INCOMPLETE (no blocker, but a seat is missing); 3 runner error or stopped by a
signal. A SIGKILL or an out-of-memory kill of the runner cannot be caught: run it under `timeout`
or a service scope if that matters.

Example: mega_qa_runner.py --prompt-file q.md --workdir ~/.worktrees/p/qa --out ~/qa-runs/12-07-2026-a
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

SLOTS = ["agy", "claude", "codex", "cursor-grok"]

PROMPT_SUFFIX = """

Return text only: do not edit files, commit, push, or write to GitHub.
Give a concrete counterexample or evidence for each finding, ordered Blocker, Major, Minor,
each naming a file or line. If there are no findings, say "No findings" and why.
Then end with one last line of plain text (no backticks, bold or other formatting) that is exactly
{ok}
or exactly
{bad}
with nothing after it."""

# Launch forms from skills/mega-qa/references/procedure.md. "{prompt}" is the prompt as one argv
# item (small prompts only), "{prompt_file}" a private file, "stdin": true pipes it in. A seat is
# a list of launch forms tried in order inside one deadline; "preflight" (optional) is a command
# that must exit 0 before the form starts, e.g. a host's included-usage check.
DEFAULT_SEATS = {
    "agy": [{"label": "Gemini via agy, model gemini-4-carbon, effort high (requested)",
             "cmd": ["agy", "-p", "{prompt}", "--model", "gemini-4-carbon", "--effort", "high"]}],
    "claude": [{"label": "Claude Code, model claude-opus-5-5, effort max (requested)",
                "cmd": ["claude", "-p", "--model", "claude-opus-5-5", "--effort", "max"], "stdin": True}],
    "codex": [{"label": "Codex, model_reasoning_effort=xhigh (requested)",
               "cmd": ["codex", "exec", "--skip-git-repo-check", "-c", "model_reasoning_effort=xhigh", "-"], "stdin": True}],
    "cursor-grok": [{"label": "Cursor agent, print mode (requested)",
                     "cmd": ["agent", "-p", "--trust", "{prompt}"]},
                    {"label": "Grok, single-turn, reasoning effort low (requested)",
                     "cmd": ["grok", "--prompt-file", "{prompt_file}", "--reasoning-effort", "low"]}],
}
ENV_PREFIX = {"codex": "MEGA_QA_CODEX_CMD", "claude": "MEGA_QA_CLAUDE_CMD"}
# The executable of a launch command must match its slot (whole name), so a slot is never filled by another provider.
SLOT_EXE = {"agy": r"agy", "claude": r"claude(-[\w.-]+)?", "codex": r"(vals-)?codex(-[\w.-]+)?",
            "cursor-grok": r"agent|cursor|cursor-agent|grok"}
ENV_ALLOW = re.compile(r"^(PATH|HOME|USER|LOGNAME|SHELL|LANG|LC_.*|TERM|TZ|TMPDIR|XDG_.*|SSL_CERT_.*|NODE_EXTRA_CA_CERTS|NVM_DIR|NVM_BIN|NVM_INC)$")
# Variables only the seat that owns them receives.
ENV_SEAT_ONLY = {"CODEX_HOME": "codex", "CLAUDE_CONFIG_DIR": "claude"}
SECRET_NAME = re.compile(r"(?i)(token|secret|passw|credential|auth|api_?key|private)")
SECRET_ARG = re.compile(r"(?i)(token|secret|passw|bearer|auth|api[-_]?key|sk-[A-Za-z0-9]|gh[pousr]_[A-Za-z0-9]|xai-|AIza)")
COPY_SKIP = re.compile(r"(?i)^(\.env.*|.*\.(pem|key|p12|pfx|kdbx|tfstate(\..*)?)|id_(rsa|ed25519|ecdsa)(\.pub)?|\.netrc|\.npmrc|\.pypirc|\.git-credentials|\.git|\.ssh|\.aws|\.gnupg|\.docker|credentials(\..*)?|.*secrets?(\..*)?)$")
MAX_ARGV_PROMPT = 100_000
ANSI = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]|\x1b\][^\x07\x1b]*(\x07|\x1b\\)|\x1b[()][0-9A-Za-z]|\x1b[=>78]")


def allowed_env(seat, extra):
    """Environment for one seat. extra is {seat: set(names)} from --pass-env; a name is passed on
    only to the seat it is scoped to."""
    env = {k: v for k, v in os.environ.items()
           if ENV_ALLOW.match(k) and not SECRET_NAME.search(k)}
    for k, owner in ENV_SEAT_ONLY.items():
        if owner == seat and k in os.environ:
            env[k] = os.environ[k]
    for k in extra.get(seat, ()):
        if k in os.environ:
            env[k] = os.environ[k]
    if seat:
        env["MEGA_QA_SEAT"] = seat  # lets the runner tell which seat an orphaned helper belongs to
    return env


def redact(argv):
    """argv for the record: anything that looks like a credential is replaced. A flag that looks
    like one hides the next item (its value); `--flag=value` hides the value."""
    out, hide_next = [], False
    for a in argv:
        if hide_next:
            out.append("<redacted>"); hide_next = False
        elif SECRET_ARG.search(a):
            if a.startswith("-") and "=" in a:
                out.append(a.split("=", 1)[0] + "=<redacted>")
            elif a.startswith("-"):
                out.append(a); hide_next = True
            else:
                out.append("<redacted>")
        elif re.match(r"^[A-Z_][A-Z0-9_]*=", a):
            out.append(a.split("=", 1)[0] + "=<redacted>")
        else:
            out.append(a)
    return out


FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
# Any line that has the word "verdict" followed, after at most 24 non-alphanumeric characters (markup, bullets,
# check boxes, quotes), by a vote word looks like a verdict. Bounded repetition: linear time on any input.
LOOSE = r"verdict[^A-Za-z0-9]{0,24}(?:%s)"


def parse_verdict(text, words, min_chars=400):
    """Return (verdict, note). Valid: the very last non-empty line of the reply is exactly
    `VERDICT: <word>` (after removing terminal colour codes), that line is not inside a code fence,
    no other verdict-looking line stands outside a code fence, and at least min_chars of
    prose stand outside code fences (a bare verdict or a pasted log is not a review)."""
    text = ANSI.sub("", text).replace("\r\n", "\n").replace("\r", "\n")
    alts = "|".join(re.escape(w) for w in words)
    rx = re.compile(r"^VERDICT: (%s)$" % alts)
    loose = re.compile(LOOSE % alts, re.I)
    raw = [ln.rstrip() for ln in text.split("\n")]
    while raw and not raw[-1].strip():
        raw.pop()
    if not raw:
        return None, "empty reply"
    fence, prose, found = None, 0, []
    for i, ln in enumerate(raw):
        m = FENCE.match(ln)
        if m and m.group(1)[0] == "`" and "`" in m.group(2):
            m = None  # a backtick fence's info string has no backtick: this is inline code
        if fence is None and m:
            fence = (m.group(1)[0], len(m.group(1)))
            continue
        if fence is not None:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= fence[1] and not m.group(2).strip():
                fence = None
            continue
        v = rx.match(ln)
        if v:
            found.append((i, v.group(1)))
        elif loose.search(ln):
            found.append((i, None))  # a verdict-looking line that is not the exact form
        elif ln.strip():
            prose += len(ln.strip())
    if fence is not None:
        return None, "unclosed code fence"
    if not found:
        return None, "no VERDICT line"
    if len(found) > 1:
        return None, "more than one VERDICT line"
    if found[0][1] is None or found[0][0] != len(raw) - 1:
        return None, "VERDICT is not the last line"
    if prose < min_chars:
        return None, "less than %d characters of review outside code fences" % min_chars
    return found[0][1], ""


def _subreaper():
    """Make this process the parent of orphaned descendants (Linux), so a process that left its
    group by setsid is still ours to find. Returns False where that is not possible."""
    try:
        import ctypes
        return ctypes.CDLL(None, use_errno=True).prctl(36, 1, 0, 0, 0) == 0  # PR_SET_CHILD_SUBREAPER
    except (OSError, AttributeError):
        return False


def _seat_of(pid):
    """The seat named in the environment a process inherited (MEGA_QA_SEAT), or None."""
    try:
        for item in Path("/proc/%d/environ" % pid).read_bytes().split(b"\0"):
            if item.startswith(b"MEGA_QA_SEAT="):
                return item[13:].decode("utf-8", "replace")
    except OSError:
        pass
    return None


def _holds(pid, paths):
    """True if the process has one of these files open (a helper that cleared its environment still
    holds the seat's log descriptors)."""
    if not paths:
        return False
    try:
        for fd in os.listdir("/proc/%d/fd" % pid):
            try:
                if os.readlink("/proc/%d/fd/%s" % (pid, fd)) in paths:
                    return True
            except OSError:
                pass
    except OSError:
        pass
    return False


def _ppid_map():
    out = {}
    for d in os.listdir("/proc"):
        if d.isdigit():
            try:
                f = Path("/proc/%s/stat" % d).read_text()
                out[int(d)] = int(f[f.rindex(")") + 2:].split()[1])
            except (OSError, ValueError, IndexError):
                pass
    return out


class Children:
    """Every started process group. Launch and registration happen under one lock with signals
    blocked, and once closed nothing new starts, so a signal can never miss a child."""
    def __init__(self):
        self.procs, self.lock, self.closed = [], threading.RLock(), False
        self.reaper = _subreaper()

    def launch(self, argv, **kw):
        old = signal.pthread_sigmask(signal.SIG_BLOCK, {signal.SIGINT, signal.SIGTERM, signal.SIGHUP, signal.SIGQUIT})
        try:
            with self.lock:
                if self.closed:
                    raise InterruptedError("runner is shutting down")
                # the child must not inherit the blocked signals (it would ignore SIGTERM until SIGKILL)
                proc = subprocess.Popen(argv, start_new_session=True,
                                        preexec_fn=lambda: signal.pthread_sigmask(signal.SIG_SETMASK, old), **kw)
                self.procs.append(proc)
                return proc
        finally:
            signal.pthread_sigmask(signal.SIG_SETMASK, old)

    def sweep(self, seat=None, logs=()):
        """Kill every process that is a descendant of the runner but not a tracked live group
        leader's subtree (orphans reparented to the runner after their parent died)."""
        if not self.reaper:
            return
        for _ in range(3):
            with self.lock:  # a process being launched is registered before this can look at it
                ppid = _ppid_map()
                known = {p.pid for p in self.procs}
                orphans = [pid for pid, pp in ppid.items() if pp == os.getpid() and pid not in known
                           and (seat is None or _seat_of(pid) == seat or _holds(pid, logs))]
            if not orphans:
                return
            doomed = set(orphans)
            grew = True
            while grew:
                grew = False
                for pid, pp in ppid.items():
                    if pp in doomed and pid not in doomed:
                        doomed.add(pid); grew = True
            for pid in doomed:
                try:
                    os.kill(pid, signal.SIGKILL)
                except OSError:
                    pass
            time.sleep(0.05)
            for pid in orphans:
                try:
                    os.waitpid(pid, os.WNOHANG)
                except OSError:
                    pass

    def kill_all(self):
        with self.lock:
            self.closed = True
            procs = [p for p in self.procs if not getattr(p, "killed", False)]
        kill_groups(procs)
        self.sweep()


def kill_groups(procs, graceful=True):
    """SIGTERM every group, wait once for all of them, then SIGKILL what is left
    (graceful=False: SIGKILL at once, for a seat that is flooding its output)."""
    for sig in ((signal.SIGTERM, signal.SIGKILL) if graceful else (signal.SIGKILL,)):
        live = [p for p in procs if not getattr(p, "killed", False)]
        for p in live:
            try:
                os.killpg(p.pid, sig)
            except (ProcessLookupError, PermissionError):
                pass
        end = time.monotonic() + 5
        while sig == signal.SIGTERM and time.monotonic() < end and any(p.poll() is None for p in live):
            time.sleep(0.05)
    for p in procs:
        try:
            p.wait(timeout=5)
        except subprocess.TimeoutExpired:
            pass
        try:  # reap members still in the group after the leader exited
            os.killpg(p.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
        p.killed = True


def kill_group(proc, graceful=True):
    """End the process group of proc and mark it done, so a later shutdown never signals a group
    id that may have been reused."""
    if not getattr(proc, "killed", False):
        kill_groups([proc], graceful)


def run_helper(argv, env, kids, timeout, limit=4096):
    """Run a short helper (preflight, version probe, git) in a tracked process group, output in a
    private temp file. Returns (returncode, first `limit` bytes of output); returncode None on timeout."""
    with tempfile.TemporaryFile() as out:
        proc = kids.launch(argv, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT)
        try:
            proc.wait(timeout=timeout)
            rc = proc.returncode
        except subprocess.TimeoutExpired:
            rc = None
        kill_group(proc)  # stragglers the helper left behind
        out.seek(0)
        return rc, out.read(limit).decode(errors="surrogateescape" if limit > 4096 else "replace")


def provider_exe(cmd):
    """Name of the program a launch command runs: the first word that is not `env`, an option
    of env or a NAME=value assignment."""
    for c in cmd:
        if c == "env" or c.startswith("-") or re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", c):
            continue
        return os.path.basename(c)
    return ""


def build_argv(seat, form, prompt, prompt_file):
    cmd = list(form["cmd"])
    if not re.fullmatch(SLOT_EXE[seat], provider_exe(cmd)):
        raise ValueError("launch command for %s must run %s, not another provider" % (seat, SLOT_EXE[seat]))
    if any(a == "{prompt}" for a in cmd) and len(prompt.encode()) > MAX_ARGV_PROMPT:
        raise ValueError("prompt too large for argv; use stdin or {prompt_file}")
    return [prompt if a == "{prompt}" else str(prompt_file) if a == "{prompt_file}" else a for a in cmd]


def open_private(path, flags):
    return os.fdopen(os.open(path, flags | os.O_CREAT, 0o600), "r+b" if flags & os.O_RDWR else "wb")


def run_form(seat, idx, form, prompt, prompt_file, copy_dir, out_dir, deadline, env, kids, max_bytes):
    tag = seat if idx == 0 else "%s.alt%d" % (seat, idx)
    res = {"label": form["label"], "log": "%s.log" % tag, "stderr_log": "%s.stderr.log" % tag,
           "exit_code": None, "status": "not-run"}
    t0 = time.monotonic()
    try:
        argv = build_argv(seat, form, prompt, prompt_file)
        res["command"] = redact(["<prompt>" if a == prompt else a for a in argv])
        if form.get("preflight"):
            rc, _ = run_helper(form["preflight"], env, kids, max(1, deadline - time.monotonic()))
            if rc != 0:
                res["status"] = "gated"
                res["note"] = "preflight timed out" if rc is None else "preflight exit %d" % rc
                return res
        with open_private(out_dir / res["log"], os.O_WRONLY | os.O_TRUNC) as so, \
                open_private(out_dir / res["stderr_log"], os.O_WRONLY | os.O_TRUNC) as se, \
                open(prompt_file, "rb") if form.get("stdin") else open(os.devnull, "rb") as si:
            proc = kids.launch(argv, cwd=copy_dir, env=env, stdin=si, stdout=so, stderr=se)

            def over_cap():
                return os.fstat(so.fileno()).st_size + os.fstat(se.fileno()).st_size > max_bytes
            while proc.poll() is None:
                if time.monotonic() > deadline:
                    kill_group(proc); res["status"] = "timeout"; break
                if over_cap():
                    kill_group(proc, graceful=False); res["status"] = "truncated"; break
                time.sleep(0.1)
            else:
                res["status"] = "exited"
            res["exit_code"] = proc.returncode
            kill_group(proc)  # stragglers in the seat's group
            kids.sweep(seat, (str(out_dir.resolve() / res["log"]), str(out_dir.resolve() / res["stderr_log"])))  # and this seat's helpers that left it: nothing may keep writing to the log being read
            if res["status"] == "exited" and over_cap():  # exited between two polls
                res["status"] = "truncated"
            elif res["status"] == "exited" and time.monotonic() > deadline:
                res["status"] = "timeout"
            if res["status"] == "truncated":
                res["note"] = "output over %d bytes" % max_bytes
    except (FileNotFoundError, PermissionError) as e:  # not found, or on a PATH entry/file that cannot be executed
        res["status"] = "not-installed"; res["note"] = type(e).__name__
    except InterruptedError:
        res["status"] = "cancelled"; res["note"] = "runner stopped"
    except (ValueError, OSError, subprocess.SubprocessError) as e:
        res["status"] = "crash"; res["note"] = type(e).__name__ + ": " + str(e)[:120] if not isinstance(e, ValueError) else str(e)[:160]
    res["seconds"] = round(time.monotonic() - t0, 1)
    return res


def snapshot(workdir, dest, kids, env, skip=()):
    """Copy what a reviewer may see: tracked and non-ignored files of a git work tree (no .git),
    or, for a folder that is not a git work tree, everything. Secret-looking names are left out.
    A link is copied only if it is relative and points at a file that is itself copied. Any git
    failure other than "not a git repository" stops the seat instead of copying more."""
    workdir, dest = Path(workdir).resolve(), Path(dest)
    dest.mkdir(parents=True)
    rc, out = run_helper(["git", "-C", str(workdir), "rev-parse", "--is-inside-work-tree"], env, kids, 60)
    if rc == 0 and out.strip() == "true":
        rc, listing = run_helper(["git", "-C", str(workdir), "ls-files", "-z", "-c", "-o", "--exclude-standard"],
                                 env, kids, 60, limit=50_000_000)
        if rc != 0:
            raise RuntimeError("git ls-files failed in the workdir (exit %s)" % rc)
        files = [f for f in listing.split("\0") if f]
    elif rc is not None and "not a git repository" in out:
        files = [str(p.relative_to(workdir)) for p in workdir.rglob("*") if not p.is_dir()]
    else:
        raise RuntimeError("git could not examine the workdir (exit %s)" % rc)

    def excluded(rel):
        return any(COPY_SKIP.match(part) for part in Path(rel).parts) or any(
            workdir / rel == sk or sk in (workdir / rel).parents for sk in skip)
    for rel in files:
        if excluded(rel):
            continue
        src = workdir / rel
        try:
            real = Path(os.path.realpath(src))
            if workdir not in real.parents or excluded(str(real.relative_to(workdir))):
                continue  # an intermediate directory link leaves the tree or reaches an excluded name
            if src.is_symlink():
                target = os.readlink(src)
                tgt = Path(os.path.normpath(os.path.join(os.path.dirname(src), target)))
                if os.path.isabs(target) or workdir not in tgt.parents or excluded(str(tgt.relative_to(workdir))):
                    continue
            elif not src.is_file():
                continue
            (dest / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest / rel, follow_symlinks=False)
        except OSError:
            continue


def run_seat(seat, forms, prompt, prompt_file, workdir, out_dir, timeout, words, env, kids, results, min_chars, max_bytes):
    start = time.monotonic()
    final = {"seat": seat, "status": "not-run", "verdict": None, "note": "", "attempts": []}
    try:
        for idx, form in enumerate(forms):
            if time.monotonic() - start >= timeout or kids.closed:
                break
            copy_dir = Path(tempfile.mkdtemp(prefix="mega-qa-%s-" % seat))  # fresh snapshot per launch form
            try:
                snapshot(workdir, copy_dir / "work", kids, env, skip=(out_dir,))
                att = run_form(seat, idx, form, prompt, prompt_file, copy_dir / "work", out_dir, start + timeout, env, kids, max_bytes)
            finally:
                shutil.rmtree(copy_dir, ignore_errors=True)
            final["attempts"].append(att)
            st = att["status"]
            if st == "cancelled":
                final.update(status=st, note=att.get("note", "")); break
            if st in ("not-installed", "gated", "not-run", "crash"):  # never ran: the next form may try
                final.update(status=st, note=att.get("note", "")); continue
            # A form that ran ends the seat: its answer is never replaced by another form's.
            final["log"] = att["log"]
            with open(out_dir / att["log"], "rb") as fh:  # at most the cap, however much a flooder wrote
                raw = fh.read(max_bytes)
            final["log_size"] = os.path.getsize(out_dir / att["log"])
            final["stderr_log"] = att["stderr_log"]
            final["err_size"] = os.path.getsize(out_dir / att["stderr_log"])
            final["log_sha256"] = hashlib.sha256(raw).hexdigest()
            text = ANSI.sub("", raw.decode("utf-8", "replace"))
            final["text"] = text
            final["blocker_hint"] = block_hint(text, words[1])
            if st in ("timeout", "truncated"):
                final.update(status=st, note=att.get("note", "killed at the deadline")); break
            if kids.closed:
                final.update(status="cancelled", note="runner stopped"); break
            verdict, note = parse_verdict(text, words, min_chars)
            att["verdict"] = verdict
            if att["exit_code"] != 0 and verdict != words[1]:
                final.update(status="crash", note="exit code %s" % att["exit_code"]); break
            if verdict is None:
                final.update(status="no-verdict", note=note); break
            final.update(status="ok", verdict=verdict, note="", chosen=att["label"])
            break
    except Exception as e:  # a runner-side failure never counts as a pass
        final.update(status="crash", note="%s: %s" % (type(e).__name__, str(e)[:120]))
    final["seconds"] = round(time.monotonic() - start, 1)
    results[seat] = final


def block_hint(text, bad_word):
    """True if the reply's last non-empty line says the blocking verdict in any formatting: a seat
    whose format failed must not hide a blocker."""
    lines = [ln for ln in text.splitlines() if ln.strip()]
    return bool(lines) and bool(re.search(LOOSE % re.escape(bad_word), lines[-1], re.I))


def git_state(workdir, kids, env):
    def g(*a):
        rc, out = run_helper(["git", "-C", str(workdir), *a], env, kids, 60)
        return out.strip() if rc == 0 else None
    return {"revision": g("rev-parse", "HEAD"), "dirty": bool(g("status", "--porcelain"))}


def cli_version(form, kids, env):
    """Version of the provider's own binary (the one after `--` for a wrapper), allowlisted env."""
    cmd = form["cmd"]
    exe = cmd[cmd.index("--") + 1] if "--" in cmd[:-1] else cmd[0]
    if not shutil.which(exe):
        return None
    try:
        rc, out = run_helper([exe, "--version"], env, kids, 15)
    except (OSError, InterruptedError):
        return None
    out = out.strip()
    if rc != 0 or not out or SECRET_ARG.search(out.splitlines()[0]):
        return None
    return out.splitlines()[0][:80]


def write_atomic(path, text):
    tmp = path.with_suffix(path.suffix + ".tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(text)
    os.replace(tmp, path)


def collate(results, requested, words, meta, out_dir):
    """Return (summary, exit_code). The exit code comes from the seat statuses, never from the
    wording of the verdict words."""
    ok_word, bad_word = words
    for s in SLOTS:
        results.setdefault(s, {"seat": s, "status": "not-run", "verdict": None, "attempts": [], "seconds": 0,
                               "note": "not requested" if s not in requested else "not run"})
    texts = {s: results[s].pop("text", "") for s in SLOTS}  # the exact text that was judged
    missing = [s for s in SLOTS if results[s]["status"] != "ok"]
    verdicts = {s: results[s]["verdict"] for s in SLOTS if results[s]["status"] == "ok"}
    hinted = [s for s in missing if results[s].get("blocker_hint")]
    if bad_word in verdicts.values() or hinted:
        overall, code = bad_word, 1
    elif not missing:
        overall, code = ok_word, 0
    else:
        overall, code = "INCOMPLETE", 2
    summary = dict(meta, seats_ok=len(verdicts), missing_seats=missing, overall=overall,
                   waiver="only Brando can waive a missing seat", results=results)
    write_atomic(out_dir / "summary.json", json.dumps(summary, indent=2) + "\n")
    lines = ["# Mega QA run %s, %s" % (meta["run_id"], meta["started_utc"]), "",
             "**Overall: %s** (%d of 4 seats reported%s)" % (
                 overall, len(verdicts),
                 "; missing: " + ", ".join(missing) + ". Only Brando can waive a missing seat" if missing else ""),
             *(["", "A seat whose reply failed the format check still ended with %s: %s. It counts as a blocker; read its text below."
                % (bad_word, ", ".join(hinted))] if hinted else []),
             "", "Model and effort below are what the runner requested; none is confirmed by the provider (unverified).", "",
             "| Seat | Requested harness, model, effort | CLI version | Status | Verdict | Seconds |", "|---|---|---|---|---|---|"]
    for s in SLOTS:
        r = results[s]
        what = r.get("chosen") or "; ".join(a["label"] for a in r["attempts"]) or "not launched"
        ver = meta["cli_versions"].get(s) or "unknown"
        lines.append("| %s | %s | %s | %s%s | %s | %s |" % (s, what, ver, r["status"], " (%s)" % r["note"] if r["note"] else "",
                                                          r["verdict"] or "-", r["seconds"]))
    for s in SLOTS:
        if results[s]["status"] == "ok":
            lines += ["", "## %s findings" % s, "", texts[s].strip()]
        elif texts[s].strip():
            lines += ["", "## %s reply (seat not ok: %s; not counted as a verdict)" % (s, results[s]["status"]), "", texts[s].strip()]
    write_atomic(out_dir / "collated.md", "\n".join(lines) + "\n")
    return summary, code


def effective_table(table):
    """Validate the launch forms and apply MEGA_QA_<SEAT>_CMD overrides, so the recorded config
    hash, label and version probe describe what really runs."""
    out = {}
    for seat in SLOTS:
        forms = table[seat]
        if not isinstance(forms, list) or not forms:
            raise ValueError("%s needs a non-empty list of launch forms" % seat)
        out[seat] = []
        for f in forms:
            if not isinstance(f, dict) or not isinstance(f.get("cmd"), list) or not f["cmd"] \
                    or not all(isinstance(c, str) for c in f["cmd"]) or not isinstance(f.get("label"), str):
                raise ValueError("%s: each form needs a string label and a non-empty list cmd of strings" % seat)
            pre = f.get("preflight")
            if pre is not None and (not isinstance(pre, list) or not pre or not all(isinstance(c, str) for c in pre)):
                raise ValueError("%s: preflight must be a non-empty list of strings" % seat)
            f = dict(f)
            prefix = os.environ.get(ENV_PREFIX.get(seat, ""), "")
            if prefix:
                f["cmd"] = shlex.split(prefix) + f["cmd"][1:]
                f["label"] += " [command replaced by %s]" % ENV_PREFIX[seat]
            out[seat].append(f)
    return out


def parse_pass_env(spec):
    """'seat:NAME,seat:NAME' -> {seat: {NAME}}; every name is scoped to one seat."""
    out = {}
    for item in [x.strip() for x in spec.split(",") if x.strip()]:
        seat, _, name = item.partition(":")
        if seat not in SLOTS or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
            raise ValueError("--pass-env items look like <seat>:<NAME>, seat one of " + ", ".join(SLOTS))
        out.setdefault(seat, set()).add(name)
    return out


def main(argv=None):
    os.umask(0o077)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, allow_abbrev=False)
    ap.add_argument("--prompt-file", required=True)
    ap.add_argument("--workdir", required=True, help="clean worktree pinned to the commit under review (snapshotted per seat)")
    ap.add_argument("--out", required=True, help="new or empty folder, keep it outside any repository")
    ap.add_argument("--seats", default=",".join(SLOTS), help="subset only for tests; a missing slot makes the run INCOMPLETE")
    ap.add_argument("--timeout", type=int, default=900, help="seconds per seat, all launch forms together")
    ap.add_argument("--config", help="JSON {slot: [{label, cmd, stdin?, preflight?}]} replacing the default forms of those slots")
    ap.add_argument("--verdict-words", default="MERGE,DO-NOT-MERGE", help="ok word, then blocking word")
    ap.add_argument("--min-chars", type=int, default=400, help="least prose (outside code fences) that counts as a review, at least 1")
    ap.add_argument("--max-bytes", type=int, default=20_000_000, help="output cap per seat")
    ap.add_argument("--pass-env", default="", help="comma list of <seat>:<NAME> environment variables to pass to that seat only")
    try:
        a = ap.parse_args(argv)
    except SystemExit:
        return 3  # argparse's own codes (0 for -h, 2 for bad flags) must not look like verdicts
    words = tuple(w.strip() for w in a.verdict_words.split(","))
    if len(words) != 2 or words[0] == words[1] or "INCOMPLETE" in words or not all(re.fullmatch(r"[A-Z][A-Z-]*", w) for w in words):
        print("--verdict-words needs two different upper-case words, neither INCOMPLETE", file=sys.stderr); return 3
    if a.min_chars < 1 or a.timeout < 1 or a.max_bytes < 1:
        print("--min-chars, --timeout and --max-bytes must be at least 1", file=sys.stderr); return 3
    requested = [s.strip() for s in a.seats.split(",") if s.strip()]
    if len(set(requested)) != len(requested) or any(s not in SLOTS for s in requested):
        print("--seats must be unique names from: " + ", ".join(SLOTS), file=sys.stderr); return 3
    try:
        pass_env = parse_pass_env(a.pass_env)
    except ValueError as e:
        print(e, file=sys.stderr); return 3
    table = dict(DEFAULT_SEATS)
    if a.config:
        extra = json.loads(Path(a.config).read_text())
        if any(k not in SLOTS for k in extra):
            print("--config may only set: " + ", ".join(SLOTS), file=sys.stderr); return 3
        table.update(extra)
    try:
        table = effective_table(table)
    except ValueError as e:
        print(e, file=sys.stderr); return 3
    out_dir = Path(a.out).resolve()
    a.workdir = str(Path(a.workdir).resolve())
    if out_dir.exists() and any(out_dir.iterdir()):
        print("--out must be new or empty (reuse would mix runs)", file=sys.stderr); return 3
    out_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(out_dir, 0o700)
    write_atomic(out_dir / ".gitignore", "*\n")
    prompt = "QA review request.\n\n" + Path(a.prompt_file).read_text().rstrip() + PROMPT_SUFFIX.format(ok="VERDICT: %s" % words[0], bad="VERDICT: %s" % words[1])
    prompt_file = out_dir / "prompt.txt"
    write_atomic(prompt_file, prompt + "\n")
    kids, results = Children(), {}

    def on_signal(signum, _frame):
        kids.kill_all()
        sys.exit(3)
    for sig in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP, signal.SIGQUIT):
        signal.signal(sig, on_signal)
    base_env = allowed_env("", {})
    now = dt.datetime.now(dt.timezone.utc)
    threads = []
    try:
        meta = {"run_id": "%s-%s" % (now.strftime("%Y%m%dT%H%M%SZ"), hashlib.sha256(prompt.encode()).hexdigest()[:8]),
                "started_utc": now.isoformat(timespec="seconds"), "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
                "config_sha256": hashlib.sha256(json.dumps(table, sort_keys=True).encode()).hexdigest(),
                "source": git_state(a.workdir, kids, base_env), "seats_requested": requested,
                "cli_versions": {s: cli_version(table[s][0], kids, allowed_env(s, pass_env)) for s in SLOTS}}
        threads = [threading.Thread(target=run_seat, args=(s, table[s], prompt, prompt_file, a.workdir, out_dir, a.timeout, words,
                                                           allowed_env(s, pass_env), kids, results, a.min_chars, a.max_bytes),
                                    daemon=True) for s in requested]
        for t in threads:
            t.start()
        for t in threads:
            while t.is_alive():
                t.join(0.5)
    finally:
        kids.kill_all()
        for t in threads:
            t.join(10)
    recheck_logs(results, out_dir, a.max_bytes, words[1])
    summary, code = collate(results, requested, words, meta, out_dir)
    print((out_dir / "collated.md").read_text().split("\n## ")[0])
    return code


def recheck_logs(results, out_dir, max_bytes, bad_word=None):
    """After every process is gone: a log (stdout or stderr) that changed since its verdict was read (a
    detached helper kept writing) or that outgrew the cap is not the reply that was judged, so its seat
    does not count. What the log says now replaces the stale text, so a late blocker is shown."""
    for r in results.values():
        if r.get("status") != "ok":
            continue
        path = out_dir / r["log"]
        try:
            with open(path, "rb") as fh:
                raw = fh.read(max_bytes)
            now, size = hashlib.sha256(raw).hexdigest(), os.path.getsize(path)
            err = os.path.getsize(out_dir / r["stderr_log"]) if r.get("stderr_log") else None
        except OSError:
            raw, now, size, err = b"", None, -1, None
        if (size != r.get("log_size") or now != r.get("log_sha256") or size > max_bytes
                or (r.get("stderr_log") and (err != r.get("err_size") or err > max_bytes))):
            text = ANSI.sub("", raw.decode("utf-8", "replace"))
            r.update(status="changed", verdict=None, text=text, note="log changed or grew after the verdict was read")
            if bad_word:
                r["blocker_hint"] = block_hint(text, bad_word)


def safe_main(argv=None):
    try:
        return main(argv)
    except SystemExit:
        raise
    except Exception as e:  # a runner failure is exit 3, never the DO-NOT-MERGE code
        print("runner error: %s: %s" % (type(e).__name__, str(e)[:200]), file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(safe_main())
