"""Exercise Claude version restrictions without making model calls."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("policy", ROOT / "scripts/claude_model_policy.py")
policy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(policy)


class ClaudeModelPolicy(unittest.TestCase):
    def test_template(self):
        self.assertCountEqual(policy.ALLOWED, ["claude-opus-5-5", "claude-sonnet-5-5",
                                               "claude-fable-5-2", "claude-fable-5-1"])
        self.assertEqual(policy.configure(policy.TEMPLATE), policy.TEMPLATE)
        for key, model in policy.TEMPLATE["env"].items():
            if key.startswith("ANTHROPIC_DEFAULT_"):
                self.assertIn(model, policy.ALLOWED)
        self.assertEqual(policy.TEMPLATE["env"]["CLAUDE_CODE_DISABLE_MODEL_ACCESS_FALLBACK"], "1")
        self.assertIs(policy.TEMPLATE["switchModelsOnFlag"], False)

    def test_profile_sync(self):
        with tempfile.TemporaryDirectory() as td:
            home = Path(td)
            path = home / ".claude-su/settings.json"
            path.parent.mkdir()
            original = {"model": "opus[1m]", "env": {"KEEP": "1"}, "hooks": {"SessionStart": []}}
            path.write_text(json.dumps(original))
            self.assertEqual(policy.sync(home), 1)
            self.assertEqual(json.loads(path.read_text()), original)
            self.assertEqual(policy.sync(home, True), 0)
            self.assertEqual(policy.sync(home, True), 0)
            self.assertEqual(len(list(home.glob(".local/state/agents-config/claude-models-*"))), 1)
            current = json.loads(path.read_text())
            self.assertEqual(current["model"], "claude-opus-5-5[1m]")
            self.assertEqual(current["hooks"], original["hooks"])
            self.assertEqual(current["env"]["KEEP"], "1")
            self.assertFalse((home / ".claude").exists())

    def test_preserve_stricter_settings(self):
        for data in ({"availableModels": []}, {"availableModels": ["claude-opus-5-5"]},
                     {"modelOverrides": {"sonnet": "custom"}}, {"fallbackModel": "custom"}):
            with self.assertRaises(ValueError):
                policy.configure(data)

    def test_pins(self):
        for name in policy.ALLOWED:
            self.assertEqual(policy.configure({"model": name})["model"], name)
        self.assertEqual(policy.configure({"model": "sonnet"})["model"], "claude-sonnet-5-5")
