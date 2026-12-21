#!/usr/bin/env python3
"""Check or install Brando's Claude Code model choices without touching account settings."""
import argparse
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PROFILES = (".claude", ".claude-vals", ".claude-su",
            ".claude-personal-node", ".claude-vals-node", ".claude-su-node")
TEMPLATE = json.loads((ROOT / "claude-code-settings.json").read_text())
ALLOWED = TEMPLATE["availableModels"]


def base_name(model):
    return model[:-4] if model.endswith("[1m]") else model


def guard(event, profile, environ):
    """Reject drift before a prompt or a switch. Never write settings from a hook."""
    if event["hook_event_name"] == "PreModelSwitch":
        if base_name(event["to_model"]) not in ALLOWED:
            raise ValueError("Pick a pinned Claude version with /model.")
        return
    if event["hook_event_name"] != "UserPromptSubmit":
        raise ValueError("Unrecognized model check.")
    settings = json.loads((profile / "settings.json").read_text())
    if (base_name(settings.get("model", "")) not in ALLOWED
            or set(settings.get("availableModels", [])) != set(ALLOWED)
            or settings.get("switchModelsOnFlag") is not False):
        raise ValueError("Claude model settings changed. Restore the approved pins before continuing.")
    for key, value in TEMPLATE["env"].items():
        for source in (settings.get("env", {}), environ):
            if key == "ANTHROPIC_DEFAULT_MODEL":
                if base_name(source.get(key, "")) not in ALLOWED:
                    raise ValueError("The default Claude model must be pinned.")
            elif source.get(key) != value:
                raise ValueError("Claude alias or fallback settings changed.")
    if settings.get("modelOverrides") or settings.get("fallbackModel"):
        raise ValueError("Remove Claude model overrides and automatic fallback chains.")
    if event.get("cwd"):
        for filename in ("settings.json", "settings.local.json"):
            path = Path(event["cwd"]) / ".claude" / filename
            if path.is_file() and path.resolve() != (profile / "settings.json").resolve():
                project = json.loads(path.read_text())
                if (project.get("fallbackModel") or project.get("modelOverrides")
                        or project.get("switchModelsOnFlag")
                        or set(project.get("availableModels", [])) - set(ALLOWED)
                        or base_name(project.get("model", settings["model"])) not in ALLOWED):
                    raise ValueError("Project settings conflict with the Claude pins.")
    if event.get("model") and base_name(event["model"]) not in ALLOWED:
        raise ValueError("Unexpected Claude session model.")
    for key in ("ANTHROPIC_MODEL", "CLAUDE_CODE_SUBAGENT_MODEL"):
        if environ.get(key) and base_name(environ[key]) not in ALLOWED:
            raise ValueError("A Claude environment override is outside the approved versions.")


def configure(settings):
    """Keep the chosen approved version, context size, effort and unrelated settings."""
    env = settings.get("env", {})
    if settings.get("modelOverrides") or settings.get("fallbackModel") or env.get("ANTHROPIC_MODEL"):
        raise ValueError("Review existing model overrides or fallbacks before applying.")
    if "availableModels" in settings and not set(ALLOWED) <= set(settings["availableModels"]):
        raise ValueError("Review existing model restrictions before widening them.")
    current = settings.get("model") or TEMPLATE["model"]
    base = base_name(current)
    model = TEMPLATE["env"].get("ANTHROPIC_DEFAULT_" + base.upper() + "_MODEL", base)
    if model not in ALLOWED:
        raise ValueError("Unknown Claude version. Select a pinned default explicitly.")
    selected = model + ("[1m]" if current.endswith("[1m]") else "")
    hooks = dict(settings.get("hooks", {}))
    for event in ("PreModelSwitch", "UserPromptSubmit"):
        check, = (group for group in TEMPLATE["hooks"][event]
                  if any("claude_model_policy.py" in h.get("command", "") for h in group["hooks"]))
        entries = hooks.get(event, [])
        if check not in entries:
            hooks[event] = [*entries, check]
    return {**settings, "hooks": hooks, "model": selected, "availableModels": ALLOWED,
            "switchModelsOnFlag": False,
            "env": {**env, **TEMPLATE["env"], "ANTHROPIC_DEFAULT_MODEL": selected}}


def sync(home, apply=False, profiles=None):
    edits = {}
    for profile in (PROFILES if profiles is None else profiles):
        path = home / profile / "settings.json"
        if not path.is_file() and profiles is None:
            continue
        if not path.parent.is_dir():
            raise ValueError(f"Missing profile directory at {path.parent}")
        if path.is_symlink() or path.parent.is_symlink():
            raise ValueError(f"Review linked settings at {path}")
        original = path.read_bytes() if path.exists() else None
        settings = json.loads(original) if original is not None else {}
        updated = configure(settings)
        state = "current"
        if settings != updated:
            edits[path] = (original, updated)
            state = "update"
        print(profile, state, updated["model"])
    if not edits or not apply:
        return len(edits)
    store = home / ".local/state/agents-config"
    store.mkdir(mode=0o700, parents=True, exist_ok=True)
    backup = Path(tempfile.mkdtemp(prefix="claude-models-", dir=store))
    print("Backup", backup)
    for path, (original, updated) in edits.items():
        if original is not None:
            with (backup / (path.parent.name + ".json")).open("xb") as saved:
                saved.write(original)
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
            tmp = Path(out.name)
            out.write((json.dumps(updated, indent=2, ensure_ascii=False) + "\n").encode())
        try:
            if original is None:
                os.link(tmp, path)
                continue
            shutil.copymode(path, tmp)
            if path.is_symlink() or path.read_bytes() != original:
                raise RuntimeError(f"Concurrent change at {path}, rerun the check.")
            os.replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)
    return sync(home, profiles=profiles)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Back up and update existing profiles")
    parser.add_argument("--profile-dir", type=Path, action="append",
                        help="Check a specific existing profile directory (repeatable)")
    parser.add_argument("--guard", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.guard:
        try:
            guard(json.load(sys.stdin), Path(os.getenv("CLAUDE_CONFIG_DIR") or Path.home() / ".claude"),
                  os.environ)
        except (ValueError, KeyError, TypeError, AttributeError, OSError):
            print("Claude model check failed. Check the selected version, profile and project "
                  "settings for overrides or automatic fallback.", file=sys.stderr)
            sys.exit(2)
    else:
        profiles = [p.absolute() for p in args.profile_dir] if args.profile_dir else None
        raise SystemExit(int(bool(sync(Path.home(), args.apply, profiles))))
