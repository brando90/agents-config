#!/usr/bin/env python3
"""One ordinary-allowance recovery for an open, explicitly launched Vals CLI."""
import datetime as dt
import json
import os
from pathlib import Path
import re
import select
import signal
import stat
import subprocess
import sys
import time
import uuid

HOME = Path.home()
PROFILE = HOME / ".codex-vals"
ROOT = HOME / "correlation-is-not-trust"
STATE = HOME / "Library/Logs/vals-codex-reset"
STOP = STATE / "STOP"
CODEX = "/opt/homebrew/bin/codex"
EMAIL = "brando@vals.ai"
MODEL = "gpt-6.3-astra"
FLAGS = ["--sandbox", "danger-full-access", "--ask-for-approval", "never",
         "-c", f'model="{MODEL}"', "-c", 'model_reasoning_effort="ultra"']
CONTINUE = ("Continue only the unfinished work from the turn interrupted by the Vals "
            "usage limit. Check the last checkpoint and completed actions first. Honor "
            "all original budgets, approvals, stop rules and later user instructions. "
            "Do not redo completed work or repeat external actions. If nothing remains, stop.")
BOUND = 8 * 86400
POLL = 180
NULL = subprocess.DEVNULL


class Refuse(Exception):
    pass


class StaleWindow(Refuse):
    pass


def env():
    e = os.environ.copy()
    for k in ("OPENAI_API_KEY", "OPENAI_BASE_URL", "CODEX_API_KEY", "CODEX_THREAD_ID",
              "CODEX_SESSION_ID", "CODEX_TOOL_CALL_ID", "CODEX_REMOTE", "CODEX_REMOTE_ADDR"):
        e.pop(k, None)
    e["CODEX_HOME"] = str(PROFILE)
    return e


def check_profile():
    for path in (PROFILE, PROFILE / "auth.json"):
        info = path.lstat()
        if info.st_uid != os.getuid() or stat.S_ISLNK(info.st_mode) or info.st_mode & 0o077:
            raise Refuse("Unexpected Vals profile ownership or permissions")


def rpc(methods):
    """Read-only CLI calls. Ignore notifications and never print raw responses."""
    check_profile()
    proc = subprocess.Popen([CODEX, "app-server", "--stdio"], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, stderr=NULL, env=env(), cwd=ROOT,
                            start_new_session=True)
    end = time.monotonic() + 25
    buf = b""
    try:
        def send(obj):
            proc.stdin.write(json.dumps(obj).encode() + b"\n")
            proc.stdin.flush()

        def get(i):
            nonlocal buf
            while True:
                while b"\n" not in buf:
                    left = end - time.monotonic()
                    if left <= 0 or not select.select([proc.stdout], [], [], left)[0]:
                        raise TimeoutError()
                    data = os.read(proc.stdout.fileno(), 65536)
                    if not data:
                        raise EOFError()
                    buf += data
                line, buf = buf.split(b"\n", 1)
                packet = json.loads(line)
                if packet.get("id") == i and "method" not in packet:
                    if "result" not in packet:
                        raise RuntimeError("Codex could not read status")
                    return packet["result"]

        send(dict(id=1, method="initialize", params=dict(clientInfo=dict(
            name="vals_allowance_monitor", title="Vals allowance monitor", version="1"))))
        get(1)
        send(dict(method="initialized", params={}))
        result = []
        for i, (name, params) in enumerate(methods, 2):
            send(dict(id=i, method=name, params=params))
            result.append(get(i))
        return result
    finally:
        try:
            os.killpg(proc.pid, signal.SIGTERM)
            proc.wait(timeout=3)
        except ProcessLookupError:
            pass
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


def meter():
    a, limits = rpc([("account/read", {"refreshToken": False}),
                     ("account/rateLimits/read", {"excludeResetCreditDetails": True})])
    return classify(a.get("account") or {}, limits, time.time())


def classify(account, limits, now):
    """Require an identified, included-only allowance and explicit backend permission."""
    ident = limits.get("accountId")
    if account.get("email") != EMAIL or not ident or account.get("type") != "chatgpt":
        raise Refuse("Vals account could not be verified")
    r = (limits.get("rateLimitsByLimitId") or {}).get("codex") or {}
    credit = r.get("credits") or {}
    if (r.get("limitId") != "codex" or credit.get("hasCredits") is not False or
            credit.get("unlimited") is not False or r.get("spendControlReached") is not False
            or r.get("individualLimit") is not None):
        raise Refuse("Billing or spend controls need manual review")
    windows = [r[k] for k in ("primary", "secondary") if r.get(k)]
    if not windows or any(not 0 <= w["usedPercent"] <= 100 or
                          not w.get("resetsAt") or w["resetsAt"] <= now for w in windows):
        raise StaleWindow("Unknown or stale usage window")
    reason = r.get("rateLimitReachedType")
    allowed = limits.get("ordinaryUsageAllowed")
    exhausted = [w["resetsAt"] for w in windows if w["usedPercent"] == 100]
    if allowed is False and reason == "rate_limit_reached" and exhausted:
        return ident, max(exhausted), windows
    if allowed is not True or reason is not None or exhausted:
        raise Refuse("Included usage unavailable or unknown")
    return ident, None, windows


def fresh(snapshot, account):
    ident, wait_until, windows = snapshot
    return (ident == account and wait_until is None and
            all(w["usedPercent"] < 80 for w in windows))


def wait_for_refill(snapshot, deadline, still_live):
    account, reset, _ = snapshot
    retries = 0
    while reset and time.time() < deadline:
        if STOP.exists() or not still_live():
            return False
        if time.time() < reset:
            time.sleep(min(60, max(0, reset - time.time()), max(0, deadline - time.time())))
            continue
        try:
            current = meter()
        except (TimeoutError, EOFError, RuntimeError, OSError, StaleWindow):
            # A laptop can wake before networking or the new window is ready.
            if retries >= 10:
                return False
            retries += 1
            time.sleep(min(60, max(0, deadline - time.time())))
            continue
        if fresh(current, account):
            return still_live() and not STOP.exists() and time.time() < deadline
        if current[0] != account or not current[1]:
            return False
        reset = current[1]
    return False


def started(pid):
    return subprocess.run(["/bin/ps", "-p", str(pid), "-o", "lstart="],
                          capture_output=True, text=True, timeout=8).stdout.strip()


def owned_threads(pid):
    """Only the launching process or its direct npm child can own the writer lock."""
    children = subprocess.run(["/usr/bin/pgrep", "-P", str(pid), "-x", "codex"],
                              capture_output=True, text=True, timeout=8).stdout.split()
    pids = ",".join([str(pid)] + [x for x in children if x.isdigit()])
    raw = subprocess.run(["/usr/sbin/lsof", "-nP", "-a", "-p", pids, "-Fn"],
                         capture_output=True, text=True, timeout=15).stdout
    prefix = "n" + str(PROFILE / "thread-writer-locks") + "/"
    return {x[len(prefix):-5] for x in raw.splitlines() if x.startswith(prefix)
            and re.fullmatch(r"[a-f0-9-]{36}\.lock", x[len(prefix):])}


def headers(tid):
    meta, page = rpc([("thread/read", {"threadId": tid, "includeTurns": False}),
                      ("thread/turns/list", {"threadId": tid, "limit": 1,
                                             "sortDirection": "desc", "itemsView": "notLoaded"})])
    t = meta["thread"]
    if (t.get("id") != tid or t.get("source") != "cli" or t.get("parentThreadId")
            or t.get("threadSource") != "user" or t.get("ephemeral") is not False
            or t.get("modelProvider") != "openai" or t.get("model") != MODEL
            or t.get("reasoningEffort") != "ultra" or t.get("cwd") != str(ROOT)):
        return None
    return next(iter(page["data"]), {})


def quota_failure(turn, since):
    return bool(turn and turn.get("id") and turn.get("status") == "failed"
                and (turn.get("error") or {}).get("codexErrorInfo") == "usageLimitExceeded"
                and (turn.get("completedAt") or 0) >= since)


def log(event, **fields):
    STATE.mkdir(parents=True, exist_ok=True, mode=0o700)
    row = dict(time=dt.datetime.now(dt.timezone.utc).isoformat(), event=event,
               pid=os.getpid(), **fields)
    with (STATE / "events.jsonl").open("a") as out:
        out.write(json.dumps(row) + "\n")


def queue_once(tid, turn, account, alive):
    """Fail closed after any uncertain delivery. Never use --last or relaunch an exited client."""
    if not fresh(meter(), account) or STOP.exists() or not alive():
        return "guard stopped"
    t = headers(tid)
    if not quota_failure(t, 0) or t["id"] != turn or not alive() or STOP.exists():
        return "turn changed"
    key = STATE / ("attempt-" + str(uuid.UUID(turn)))
    try:
        with key.open("x") as f:
            f.write("one attempt reserved\n")
    except FileExistsError:
        return "already attempted"
    log("queue attempt", thread=tid, turn=turn, model=MODEL, effort="ultra")
    result = subprocess.run([CODEX, "queue", "--thread", tid, "--message", CONTINUE, "--resume"],
                            env=env(), cwd=ROOT, stdin=NULL, stdout=NULL, stderr=NULL, timeout=45)
    if result.returncode:
        return "queue failed"
    for _ in range(12):
        time.sleep(5)
        if STOP.exists() or not alive():
            break
        t = headers(tid)
        if t and t.get("id") != turn:
            return "new turn observed"
    return "queue accepted, new turn unconfirmed"


def notify(reason):
    # Existing owner-only delivery path. No task content or credentials in the event log.
    sys.path.insert(0, str(HOME / "ultimate-utils/py_src"))
    from uutils.emailing import send_email_smtp
    send_email_smtp(to="brando.science@gmail.com",
        cc="brandojazz@gmail.com, brando.science@gmail.com, brando@vals.ai, brando9@stanford.edu",
        subject="[RUN DONE] Codex Vals quota recovery — correlation-is-not-trust",
        body=("A (TLDR): Vals quota recovery stopped. " + reason +
              ".\nCheck the active terminal before retrying. The log is at " + str(STATE) +
              "/events.jsonl. No additional attempts are scheduled.\n"
              "TLDR-end: [correlation-is-not-trust: Vals recovery] " + reason +
              ".\nCodex wrote this notice. Sent via Brando Miranda’s Gmail account."),
        from_addr="brandojazz@gmail.com", smtp_pass_file="~/keys/gmail_app_password.txt")


def watch(pid, wanted, since):
    birth = started(pid)
    if not birth:
        return
    log("watch started", owner=pid)
    deadline = since + BOUND
    tid = None
    incident = False
    reason = "closed, stopped or expired"
    def alive():
        return started(pid) == birth and (not tid or tid in owned_threads(pid))
    try:
        for _ in range(36):
            if time.time() >= deadline or STOP.exists() or not alive():
                return
            ids = owned_threads(pid)
            if wanted:
                ids &= {wanted}
            roots = []
            for u in ids:
                try:
                    if headers(u) is not None:
                        roots.append(u)
                except (RuntimeError, EOFError, TimeoutError):
                    # A newly started client can own the file before writing the header.
                    roots = []
                    break
            if len(roots) > 1:
                return
            if roots:
                tid = roots[0]
                break
            time.sleep(5)
        if not tid:
            reason = "no unique project thread"
            return
        log("bound", thread=tid, owner=pid)
        failures = 0
        while time.time() < deadline and not STOP.exists() and alive():
            try:
                current = headers(tid)
            except (EOFError, TimeoutError, RuntimeError, OSError):
                failures += 1
                if failures >= 3:
                    raise
                time.sleep(30)
                continue
            failures = 0
            if current is None:
                return
            if quota_failure(current, since):
                incident = True
                snapshot = meter()
                if not snapshot[1]:
                    reason = "no confirmed scheduled quota stop"
                    return
                log("waiting", thread=tid, until=snapshot[1], turn=current["id"])
                if wait_for_refill(snapshot, deadline, alive):
                    reason = queue_once(tid, current["id"], snapshot[0], alive)
                return
            time.sleep(POLL)
    except Exception as error:
        reason = "stopped safely (" + type(error).__name__ + ")"
    finally:
        log("watch stopped", reason=reason)
        if incident:
            try:
                notify(reason)
            except Exception:
                log("notification failed")


def arm(pid, tid=""):
    STATE.mkdir(parents=True, exist_ok=True, mode=0o700)
    p = subprocess.Popen([sys.executable, "-I", str(Path(__file__).resolve()),
                          "--watch", str(pid), tid, str(int(time.time()))],
                         env=env(), stdin=NULL, stdout=NULL, stderr=NULL, start_new_session=True)
    return p.pid


def launch(args):
    # Never replay headless runs, change profiles or interfere with maintenance commands.
    commands = {"agents", "exec", "e", "review", "login", "logout", "mcp", "plugin",
                "app-server", "remote-control", "app", "completion", "update", "doctor",
                "sandbox", "debug", "queue", "archive", "delete", "migrate-rollouts",
                "migrate-nfs-db", "unarchive", "fork", "exec-server", "features", "help"}
    ordinary = not args or (args[0] not in commands and all(
        not a.startswith("-") or a in ("--last", "--no-alt-screen") for a in args))
    if (ordinary and Path.cwd() == ROOT and sys.stdin.isatty() and sys.stdout.isatty()
            and not STOP.exists()):
        snapshot = meter()
        if snapshot[1]:
            print("Vals quota exhausted. Waiting for included usage until the scheduled reset. "
                  "Ctrl-C cancels.", file=sys.stderr, flush=True)
            log("waiting before launch", until=snapshot[1])
            if not wait_for_refill(snapshot, time.time()+BOUND, lambda: True):
                raise Refuse("Unable to confirm an included Vals refill")
        arm(os.getpid())
    os.umask(original_umask)
    os.execve(CODEX, [CODEX, *FLAGS, *args], env())


if __name__ == "__main__":
    original_umask = os.umask(0o077)
    argv = sys.argv[1:]
    try:
        if argv[0] == "--watch":
            watch(int(argv[1]), argv[2], int(argv[3]))
        elif argv[0] == "--attach-current":
            pid = int(argv[1])
            tid = str(uuid.UUID(os.environ["CODEX_THREAD_ID"]))
            if tid not in owned_threads(pid) or headers(tid) is None:
                raise Refuse("No matching active interactive project thread")
            meter()
            print("watch pid", arm(pid, tid))
        elif argv[0] == "--check":
            _, reset, windows = meter()
            print("Verified Vals profile. Waiting until", reset, "windows", windows)
        elif argv[0] == "--launch":
            launch(argv[1:])
    except Refuse as exc:
        sys.exit(str(exc))
    except Exception as exc:
        sys.exit("Vals launcher failed safely (" + type(exc).__name__ + ")")
