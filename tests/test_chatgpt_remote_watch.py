"""Use synthetic app records. No live accounts, control changes or outgoing mail."""
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import chatgpt_remote_watch as watch


class RemoteWatchTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.app = self.connect(".codex-global-state.sqlite")
        self.app.execute("CREATE TABLE settings(scope, key, value)")
        self.app.execute("INSERT INTO settings VALUES ('global', ?, ?)", (watch.ENV_KEY, json.dumps("live")))
        self.app.commit()
        self.state = self.connect("state_5.sqlite")
        self.state.execute("CREATE TABLE remote_control_enrollments("
                           "app_server_client_name, environment_id, remote_control_enabled)")
        self.state.executemany("INSERT INTO remote_control_enrollments VALUES (?, ?, ?)", [
            ("Codex Desktop", "live", 1), ("Codex Desktop", "old", 0), ("", "live", None)])
        self.state.commit()
        self.logs = self.connect("logs_2.sqlite")
        self.logs.execute("CREATE TABLE logs(ts, target, level, feedback_log_body)")

    def connect(self, name):
        db = sqlite3.connect(self.folder / name)
        self.addCleanup(db.close)
        return db

    def status(self):
        return watch.settings_status(self.folder, 10000)

    def warnings(self, env, timestamps):
        text = f'failed to connect to app-server remote control websocket environment_id=Some("{env}")'
        self.logs.executemany("INSERT INTO logs VALUES (?, 'server::remote_control::websocket', 'WARN', ?)",
                              [(stamp, text) for stamp in timestamps])
        self.logs.commit()

    def test_reopen_only_when_closed_and_already_authorized(self):
        state = {}
        with patch.object(watch, "BASE", self.folder), patch.object(watch, "settings_status", return_value="enabled") as reg, \
                patch.object(watch.subprocess, "run") as run:
            for status in ("enabled", "off", "failed", "unknown"):
                watch.reopen_if_closed(state, status, 10000)
            reg.assert_not_called()
            for reason in ("off", "unknown"):
                reg.return_value = reason
                watch.reopen_if_closed(state, "closed", 10000)
            run.assert_not_called()
            reg.return_value = "enabled"
            watch.reopen_if_closed(state, "closed", 10000)
            self.assertEqual(run.call_args_list[0].args[0][0], "/usr/bin/codesign")
            self.assertEqual(run.call_args_list[1].args[0], ["/usr/bin/open", "-g", "-j", "/Applications/ChatGPT.app"])
            watch.reopen_if_closed(state, "closed", 10120)
            self.assertEqual(run.call_count, 2)
            watch.reopen_if_closed(state, "closed", 10300)
            self.assertEqual(run.call_count, 4)

    def test_pause_or_bad_signature_prevents_launch(self):
        with patch.object(watch, "BASE", self.folder), patch.object(watch, "settings_status", return_value="enabled"), \
                patch.object(watch.subprocess, "run", side_effect=OSError()), patch.object(watch.logging, "warning"):
            for flag in ("STOP", "PAUSE-REOPEN"):
                (self.folder / flag).touch()
                watch.reopen_if_closed({}, "closed", 10000)
                (self.folder / flag).unlink()
            watch.subprocess.run.assert_not_called()
            watch.reopen_if_closed({}, "closed", 10000)
            watch.subprocess.run.assert_called_once()
            self.assertEqual(watch.subprocess.run.call_args.args[0][0], "/usr/bin/codesign")

    def test_registration_independent_of_log_availability(self):
        self.logs.execute("DROP TABLE logs")
        self.logs.commit()
        self.assertEqual(watch.settings_status(self.folder, 10000, registration_only=True), "enabled")
        with self.assertRaises(sqlite3.OperationalError):
            self.status()
        self.state.execute("UPDATE remote_control_enrollments SET remote_control_enabled=0")
        self.state.commit()
        self.assertEqual(watch.settings_status(self.folder, 10000, registration_only=True), "off")

    def test_one_retry_for_transient_read_failure(self):
        with patch.object(watch.subprocess, "check_output", return_value=watch.APP + "\n"), \
                patch.object(watch.time, "sleep"), patch.object(watch, "settings_status",
                    side_effect=[sqlite3.OperationalError(), "enabled", sqlite3.OperationalError(),
                                 sqlite3.OperationalError()]) as status:
            self.assertEqual(watch.sample(), "enabled")
            self.assertEqual(watch.sample(), "unknown")
            self.assertEqual(status.call_count, 4)

    def test_other_account_and_brief_failure(self):
        self.warnings("old", [9840, 9880, 9960])
        self.warnings("live", [9960, 9970, 9980])
        self.assertEqual(self.status(), "enabled")

    def test_persistent_failure(self):
        self.warnings("live", [9800, 9840, 9940])
        self.assertEqual(self.status(), "failed")

    def test_old_failure_clears(self):
        self.warnings("live", [9710, 9780, 9820])
        self.assertEqual(self.status(), "enabled")

    def test_disabled_stays_disabled(self):
        self.state.execute("UPDATE remote_control_enrollments SET remote_control_enabled=0")
        self.state.commit()
        self.assertEqual(self.status(), "off")
        self.assertEqual(self.status(), "off")
        with watch.reader(self.folder / "state_5.sqlite") as db:
            with self.assertRaises(sqlite3.OperationalError):
                db.execute("DELETE FROM remote_control_enrollments")

    def test_no_active_registration(self):
        self.app.execute("DELETE FROM settings")
        self.app.commit()
        self.assertEqual(self.status(), "unknown")

    def test_missing_file_is_not_created(self):
        with patch.object(watch, "HOME", self.folder), patch.object(
                watch.subprocess, "check_output", return_value=watch.APP + "\n"):
            self.assertEqual(watch.sample(), "unknown")
            self.assertFalse((self.folder / ".codex").exists())

    def test_closed_or_restarting(self):
        with patch.object(watch.subprocess, "check_output", return_value=watch.APP + " Helper\n"):
            self.assertEqual(watch.sample(), "closed")
        for reason in ("closed", "unknown"):
            state = {}
            self.assertIsNone(watch.advance(state, reason, 10000))
            self.assertEqual(watch.advance(state, reason, 10300), reason)
            self.assertIsNone(watch.advance(state, "enabled", 10600))

    def test_flapping_and_rearming(self):
        state = {}
        self.assertEqual(watch.advance(state, "off", 10000), "off")
        state.update(alerted="off", last_sent=10000)
        self.assertIsNone(watch.advance(state, "off", 12100))
        self.assertIsNone(watch.advance(state, "enabled", 12400))
        self.assertIsNone(watch.advance(state, "off", 12700))
        watch.advance(state, "enabled", 13000)
        watch.advance(state, "enabled", 13300)
        self.assertEqual(watch.advance(state, "off", 13600), "off")

    def test_visible_copies_keep_sender_and_to_with_one_delivery_per_mailbox(self):
        (self.folder / "keys").mkdir()
        (self.folder / "keys/gmail_app_password.txt").write_text("test-only")
        for sender, recipient in ((watch.DEFAULT_CC[0], watch.DEFAULT_CC[1]),
                                  ("alias@example.org", "person@example.org")):
            watch.save(self.folder / "mail.json", {"sender": sender, "recipient": recipient})
            with patch.object(watch, "HOME", self.folder), patch.object(watch, "BASE", self.folder), \
                    patch.object(watch.smtplib, "SMTP_SSL") as smtp:
                watch.notify("started")
            send = smtp.return_value.__enter__.return_value.send_message
            send.assert_called_once()
            message = send.call_args.args[0]
            self.assertEqual(message["To"], recipient)
            self.assertIsNone(message["Bcc"])
            copies = set(watch.DEFAULT_CC) | {sender}
            self.assertCountEqual([a.addr_spec for a in message["Cc"].addresses], copies)
            self.assertCountEqual(send.call_args.kwargs["to_addrs"], copies | {recipient})

    def test_mail_failure_retries_once_then_deduplicates_and_stops(self):
        with patch.object(watch, "BASE", self.folder), patch.object(watch, "LOGS", self.folder), \
                patch.object(watch, "sample", return_value="off") as sample, \
                patch.object(watch, "notify", side_effect=[OSError(), None, None]) as notify, \
                patch.object(watch.subprocess, "run") as fallback, patch.object(watch.logging, "basicConfig"), \
                patch.object(watch.logging.handlers, "RotatingFileHandler"), patch.object(watch.logging, "error"):
            for _ in range(3):
                watch.check()
            fallback.assert_called_once()
            self.assertEqual(notify.call_count, 2)
            self.assertEqual(sample.call_count, 3)
            (self.folder / "STOP").touch()
            watch.check()
            watch.check()
            self.assertEqual(sample.call_count, 3)
            self.assertEqual([c.args[0] for c in notify.call_args_list], ["off", "off", "stopped"])


if __name__ == "__main__":
    unittest.main()
