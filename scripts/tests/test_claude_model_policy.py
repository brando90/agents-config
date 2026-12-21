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
            self.assertEqual(current["hooks"]["SessionStart"], [])
            for key in ("PreModelSwitch", "UserPromptSubmit"):
                self.assertEqual(len(current["hooks"][key]), 1)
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

    def test_guard_accepts_only_pinned_switches(self):
        for model in policy.ALLOWED:
            policy.guard({"hook_event_name": "PreModelSwitch", "to_model": model+"[1m]"}, None, {})
        for bad in ("default", "opus", "claude-opus-5-6", "claude-fable-5-20"):
            with self.assertRaises(ValueError):
                policy.guard({"hook_event_name": "PreModelSwitch", "to_model": bad}, None, {})

    def test_node_profiles_and_prompt_guard(self):
        with tempfile.TemporaryDirectory() as td:
            home = Path(td)
            event = {"hook_event_name": "UserPromptSubmit"}
            for name in ("personal", "vals", "su"):
                profile = home / (".claude-" + name + "-node")
                profile.mkdir()
                (profile / "settings.json").write_text('{"model": "opus"}')
            self.assertEqual(policy.sync(home), 3)
            self.assertEqual(policy.sync(home, True), 0)
            for profile in home.glob(".claude-*-node"):
                settings = json.loads((profile / "settings.json").read_text())
                env = settings["env"]
                policy.guard(event, profile, env)
                for diff in ({"ANTHROPIC_DEFAULT_SONNET_MODEL": "sonnet"},
                             {"CLAUDE_CODE_DISABLE_MODEL_ACCESS_FALLBACK": "0"},
                             {"ANTHROPIC_MODEL": "claude-opus-5-6"}):
                    with self.assertRaises(ValueError):
                        policy.guard(event, profile, {**env, **diff})
                for diff in ({"model": "opus"}, {"switchModelsOnFlag": True},
                             {"availableModels": ["opus"]}, {"fallbackModel": [policy.ALLOWED[0]]}):
                    (profile / "settings.json").write_text(json.dumps({**settings, **diff}))
                    with self.assertRaises(ValueError):
                        policy.guard(event, profile, env)

    def test_new_account_and_unknown_version(self):
        with tempfile.TemporaryDirectory() as td:
            home = Path(td)
            profile = home / ".claude-extra"
            profile.mkdir()
            self.assertEqual(policy.sync(home, True, [profile]), 0)
            self.assertEqual(json.loads((profile / "settings.json").read_text())["model"],
                             policy.TEMPLATE["model"])
            with self.assertRaises(ValueError):
                policy.configure({"model": "claude-opus-5-6"})

    def test_project_cannot_add_automatic_fallback(self):
        with tempfile.TemporaryDirectory() as td:
            home = Path(td)
            profile = home / ".claude"
            project = home / "project" / ".claude"
            project.mkdir(parents=True)
            profile.mkdir()
            (profile / "settings.json").write_text(json.dumps(policy.TEMPLATE))
            event = {"hook_event_name": "UserPromptSubmit", "cwd": str(project.parent)}
            for bad in ({"switchModelsOnFlag": True}, {"fallbackModel": [policy.ALLOWED[1]]},
                        {"model": "sonnet"}, {"availableModels": ["claude-opus-5-6"]}):
                (project / "settings.local.json").write_text(json.dumps(bad))
                with self.assertRaises(ValueError):
                    policy.guard(event, profile, policy.TEMPLATE["env"])
