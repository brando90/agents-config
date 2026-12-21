"""Render the actual smart-mode prompt locally, without invoking SSH or sending mail."""
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from chatgpt_remote_watch import DEFAULT_CC


def render(to, cc=""):
    shell = (ROOT / "scripts/ssh-submit.sh").read_text()
    renderer = shell.split("<<'PY'\n", 1)[1].split("\nPY\n", 1)[0]
    env = {f"{k}_FILLED": "test" for k in ("HOSTNAME", "JOB_PATH", "ORIGINAL_NAME", "LOG_PATH", "EXEC_CMD")}
    env.update(TMPL_PATH=str(ROOT / "workflows/smart-job-agent-prompt.md"),
               NOTIFY_EMAIL_FILLED=to, NOTIFY_CC_FILLED=cc)
    return subprocess.check_output([sys.executable, "-I", "-c", renderer], text=True, env=env)


class PromptMailTests(unittest.TestCase):
    def test_copies_are_visible_and_additions_are_deduplicated(self):
        for extra, expected in [("", DEFAULT_CC),
                                ("Brando <BRANDO@vals.ai>, extra@example.org", (*DEFAULT_CC, "extra@example.org"))]:
            text = render(DEFAULT_CC[1], extra)
            self.assertIn("To: " + DEFAULT_CC[1], text)
            self.assertNotIn("{{NOTIFY_", text)
            self.assertNotIn("Bcc:", text)
            headers = [s.strip() for s in text.splitlines() if s.strip().startswith("CC:")]
            self.assertEqual(headers, ["CC: " + ", ".join(expected)])

    def test_cc_alone_does_not_enable_email(self):
        text = render("", "extra@example.org")
        self.assertIn("Do not send email.", text)
        self.assertNotIn("extra@example.org", text)
        self.assertNotIn("CC:", text)


if __name__ == "__main__":
    unittest.main()
