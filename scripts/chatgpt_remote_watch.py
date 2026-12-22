#!/usr/bin/env python3
"""Check this Mac's ChatGPT remote settings without changing them or launching a model.

Install with the system Python on macOS. The local config holds only mail addresses.
App data is read-only. A passing sample is never proof that a phone can connect.
With --reopen, check every minute and launch the signed app in the background
only if closed and already registered. Touch PAUSE-REOPEN in BASE for maintenance.
This setting also reopens the app after an ordinary Quit. Never interrupt a live
app, re-enable permissions, perform login or restart model jobs.
"""
import argparse
import contextlib
import json
import logging
import logging.handlers
import os
import plistlib
import shutil
import signal
import smtplib
import sqlite3
import ssl
import subprocess
import time
from email.message import EmailMessage
from email.utils import formatdate, make_msgid
from pathlib import Path

LABEL = "com.brando.chatgpt-remote-watch"
HOME = Path.home()
BASE = HOME / "Library/Application Support/ChatGPT Remote Watch"
LOGS = HOME / "Library/Logs/ChatGPT Remote Watch"
PLIST = HOME / "Library/LaunchAgents" / (LABEL + ".plist")
APP = "/Applications/ChatGPT.app/Contents/MacOS/ChatGPT"
ENV_KEY = "electron-local-remote-control-environment-id"
INTERVAL = 300  # Warning window and minimum interval between launch attempts.
REOPEN_INTERVAL = 60
BUNDLE = str(Path(APP).parents[2])
REQUIREMENT = ('anchor apple generic and identifier "com.openai.codex" '
               'and certificate leaf[subject.OU] = "2DC432GLL2"')
# The installed monitor runs standalone, without a checkout. Keep in sync with Rule 26.
DEFAULT_CC = ("brandojazz@gmail.com", "brando.science@gmail.com", "brando@vals.ai", "brando9@stanford.edu")
REASONS = {
    "off": "Allow connections is off.",
    "closed": "The ChatGPT desktop app is closed.",
    "failed": "The current desktop connection repeatedly failed to reconnect.",
    "unknown": "The monitor could not verify the active desktop connection settings.",
}


@contextlib.contextmanager
def reader(path):
    with contextlib.closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True, timeout=2)) as db:
        db.execute("PRAGMA query_only=ON")
        yield db


def settings_status(folder, now, *, registration_only=False):
    # The app can retain several registrations on one Mac, including stale accounts.
    with reader(folder / ".codex-global-state.sqlite") as db:
        row = db.execute("SELECT value FROM settings WHERE scope='global' AND key=?", (ENV_KEY,)).fetchone()
        env = json.loads(row[0]) if row else None
    if not isinstance(env, str) or not env:
        return "unknown"
    with reader(folder / "state_5.sqlite") as db:
        rows = db.execute(
            "SELECT remote_control_enabled FROM remote_control_enrollments "
            "WHERE app_server_client_name='Codex Desktop' AND environment_id=?", (env,)
        ).fetchall()
    if rows == [(0,)]:
        return "off"
    if rows != [(1,)]:
        return "unknown"
    if registration_only:
        return "enabled"
    # Count only warnings for this registration. Never export log bodies or identifiers.
    with reader(folder / "logs_2.sqlite") as db:
        count, first, last = db.execute(
            "SELECT count(*), min(ts), max(ts) FROM logs WHERE ts BETWEEN ? AND ? "
            "AND target LIKE '%::remote_control::websocket' AND level IN ('WARN','ERROR') "
            "AND instr(feedback_log_body, ?) > 0 "
            "AND feedback_log_body LIKE '%failed to connect%'",
            (now - INTERVAL, now, 'environment_id=Some("' + env + '")'),
        ).fetchone()
    return "failed" if count >= 3 and last - first >= 60 and now - last <= 90 else "enabled"


def sample():
    try:
        processes = subprocess.check_output(
            ["/bin/ps", "-ax", "-o", "comm="], text=True, errors="replace", timeout=5
        )
        if APP not in (line.strip() for line in processes.splitlines()):
            return "closed"
        try:
            return settings_status(HOME / ".codex", int(time.time()))
        except sqlite3.OperationalError:
            time.sleep(0.5)
            return settings_status(HOME / ".codex", int(time.time()))
    except (OSError, ValueError, TypeError, sqlite3.Error, subprocess.SubprocessError) as exc:
        logging.info("sample=unavailable reason=%s", type(exc).__name__)
        return "unknown"


def reopen_if_closed(state, status, now):
    """Use the normal macOS launch service. A launch request is not a connection."""
    if status != "closed" or (BASE / "PAUSE-REOPEN").exists() or (BASE / "STOP").exists():
        return
    if 0 <= now - state.get("last_launch", -INTERVAL) < INTERVAL:
        return
    try:
        # A closed app may have rotated away its diagnostic log. Permissions
        # must still be explicitly enabled in the current desktop registration.
        permission = settings_status(HOME / ".codex", now, registration_only=True)
        if permission != "enabled":
            logging.info("reopen=skipped registration=%s", permission)
            return
        state["last_launch"] = now
        subprocess.run(["/usr/bin/codesign", "--verify", "--strict", "-R=" + REQUIREMENT, BUNDLE],
                       check=True, capture_output=True, timeout=10)
        if (BASE / "STOP").exists() or (BASE / "PAUSE-REOPEN").exists():
            return
        subprocess.run(["/usr/bin/open", "-g", "-j", BUNDLE],
                       check=True, capture_output=True, timeout=8)
        logging.info("reopen=requested")
    except (OSError, ValueError, TypeError, sqlite3.Error, subprocess.SubprocessError) as exc:
        logging.warning("reopen=unavailable reason=%s", type(exc).__name__)


def advance(state, status, now):
    """Debounce transient exits, require two clean samples to rearm, limit mail on flaps."""
    if state.get("status") != status:
        state.update(status=status, since=now)
    stable = now - state["since"] >= INTERVAL - 10
    if status == "enabled":
        if stable:
            state.pop("alerted", None)
        return None
    if status in ("closed", "unknown") and not stable:
        return None
    if state.get("alerted") == status or now - state.get("last_sent", 0) < 1800:
        return None
    return status


def notify(kind):
    config = json.loads((BASE / "mail.json").read_text())
    sender, recipient = config["sender"], config["recipient"]
    message = EmailMessage()
    message["From"], message["To"] = sender, recipient
    copies = list(DEFAULT_CC)
    sender_address = message["From"].addresses[0].addr_spec
    if sender_address.lower() not in copies:
        copies.append(sender_address)
    message["Cc"] = ", ".join(copies)
    message["Date"], message["Message-ID"] = formatdate(localtime=True), make_msgid()
    if kind == "started":
        subject = "[RUN START] ChatGPT remote access monitor"
        body = (
            "This Mac now checks ChatGPT regularly while you are logged in and the Mac is awake.\n"
            "Codex installed chatgpt_remote_watch.py as com.brando.chatgpt-remote-watch for Brando. "
            "It runs locally until stopped, without a model or paid calls ($0).\n"
            "It checks the app, saved setting and repeated connection failures. Only a phone test confirms access."
        )
    elif kind == "stopped":
        subject = "[RUN DONE] ChatGPT remote access monitor: stopped"
        body = "The Mac monitor saw its stop file. Checks have stopped. Remote permissions are unchanged."
    else:
        subject = "Check ChatGPT remote access on your Mac"
        body = (
            REASONS[kind] + " If you did this intentionally, no action is needed. "
            "Otherwise, open ChatGPT on the Mac and check Settings > Connections > Control this Mac. "
            "Confirm the account and workspace, then try your phone again. No permissions were changed."
        )
    message["Subject"] = subject
    message.set_content(
        f"{body}\nLog on this Mac: ~/Library/Logs/ChatGPT Remote Watch/watch.log\n"
        f"TLDR-end: [Codex: reliable remote access] {REASONS.get(kind, 'Monitoring ' + kind + '.')}\n"
        f"Assistant: Codex wrote this notice. The Mac sent it from {sender}."
    )
    # The scheduled process has no chat connector. Use the owner's existing Gmail route.
    # Keep every visible copy, but deliver once per mailbox, even when To overlaps Cc.
    envelope = {a.addr_spec.lower(): a.addr_spec for a in message["To"].addresses + message["Cc"].addresses}
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=12, context=ssl.create_default_context()) as mail:
        mail.login(sender, (HOME / "keys/gmail_app_password.txt").read_text().strip())
        mail.send_message(message, from_addr=sender, to_addrs=list(envelope.values()))


def save(path, state):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, sort_keys=True) + "\n")
    tmp.replace(path)


def check(reopen=False):
    handler = logging.handlers.RotatingFileHandler(LOGS / "watch.log", maxBytes=256000, backupCount=2)
    logging.basicConfig(handlers=[handler], level=logging.INFO, format="%(asctime)s %(message)s")
    path = BASE / "state.json"
    try:
        state = json.loads(path.read_text())
    except (FileNotFoundError, ValueError):
        state = {}
    if (BASE / "STOP").exists():
        event = None if state.get("stopped") else "stopped"
        status = "stopped"
    elif state.get("stopped"):
        return
    else:
        status = sample()
        now = int(time.time())
        if reopen:
            reopen_if_closed(state, status, now)
        event = advance(state, status, now)
        if not event and not state.get("started") and status == "enabled":
            event = "started"
    logging.info("status=%s event=%s", status, event or "none")
    save(path, state)
    if not event:
        return
    try:
        notify(event)
    except (OSError, smtplib.SMTPException, ValueError, KeyError) as exc:
        logging.error("mail unavailable (%s), retry next check", type(exc).__name__)
        if state.get("local_notice") != event:
            subprocess.run(["/usr/bin/osascript", "-e",
                            'display notification "Check ChatGPT remote access and monitor email delivery." '
                            'with title "ChatGPT Remote Watch"'], timeout=8, check=False)
            state["local_notice"] = event
            save(path, state)
        return
    state.pop("local_notice", None)
    if event in REASONS:
        state.update(alerted=event, last_sent=int(time.time()))
    else:
        state[event] = True
    save(path, state)
    logging.info("mail accepted event=%s", event)


def install(sender, recipient, reopen=False):
    script = BASE / "chatgpt_remote_watch.py"
    if PLIST.exists() or BASE.exists():
        raise SystemExit("Existing installation found. No files changed.")
    for directory in (BASE, LOGS, PLIST.parent):
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    shutil.copyfile(__file__, script)
    save(BASE / "mail.json", {"sender": sender, "recipient": recipient})
    with PLIST.open("xb") as fp:
        plistlib.dump({
            "Label": LABEL, "ProgramArguments": ["/usr/bin/python3", "-I", str(script), "check"] + (["--reopen"] if reopen else []),
            "RunAtLoad": True, "StartInterval": REOPEN_INTERVAL if reopen else INTERVAL, "ProcessType": "Background",
            "LimitLoadToSessionType": "Aqua", "Umask": 0o077,
        }, fp)
    subprocess.run(["/usr/bin/plutil", "-lint", str(PLIST)], check=True)
    subprocess.run(["/bin/launchctl", "bootstrap", f"gui/{os.getuid()}", str(PLIST)], check=True)


if __name__ == "__main__":
    os.umask(0o077)
    signal.alarm(50)
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("status", help="Print one local check without sending mail")
    run = actions.add_parser("check", help="Run one scheduled check")
    setup = actions.add_parser("install", help="Install once for this macOS user")
    setup.add_argument("sender")
    setup.add_argument("recipient")
    for action in (run, setup):
        action.add_argument("--reopen", action="store_true", help="Reopen the previously authorized desktop app after exit")
    args = parser.parse_args()
    if args.action == "install":
        install(args.sender, args.recipient, args.reopen)
    elif args.action == "status":
        print(sample())
    else:
        check(args.reopen)
