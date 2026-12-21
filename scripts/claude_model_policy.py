#!/usr/bin/env python3
"""Check or install Brando's Claude Code model choices without touching account settings."""
import argparse
import json
import os
from pathlib import Path
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PROFILES = (".claude", ".claude-vals", ".claude-su")
TEMPLATE = json.loads((ROOT / "claude-code-settings.json").read_text())
ALLOWED = TEMPLATE["availableModels"]


def configure(settings):
    """Keep the chosen approved version, context size, effort and unrelated settings."""
    env = settings.get("env", {})
    if settings.get("modelOverrides") or settings.get("fallbackModel") or env.get("ANTHROPIC_MODEL"):
        raise ValueError("Review existing model overrides or fallbacks before applying.")
    if "availableModels" in settings and not set(ALLOWED) <= set(settings["availableModels"]):
        raise ValueError("Review existing model restrictions before widening them.")
    current = settings.get("model") or TEMPLATE["model"]
    base = current.removesuffix("[1m]")
    model = TEMPLATE["env"].get("ANTHROPIC_DEFAULT_" + base.upper() + "_MODEL", base)
    if model not in ALLOWED:
        model = TEMPLATE["model"]
    selected = model + ("[1m]" if current.endswith("[1m]") else "")
    return {**settings, "model": selected, "availableModels": ALLOWED,
            "switchModelsOnFlag": False,
            "env": {**env, **TEMPLATE["env"], "ANTHROPIC_DEFAULT_MODEL": selected}}


def sync(home, apply=False):
    edits = {}
    for profile in PROFILES:
        path = home / profile / "settings.json"
        if not path.is_file():
            continue
        if path.is_symlink() or path.parent.is_symlink():
            raise ValueError(f"Review linked settings at {path}")
        original = path.read_bytes()
        settings = json.loads(original)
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
        (backup / (path.parent.name + ".json")).write_bytes(original)
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
            tmp = Path(out.name)
            out.write((json.dumps(updated, indent=2, ensure_ascii=False) + "\n").encode())
        try:
            shutil.copystat(path, tmp)
            if path.read_bytes() != original or path.is_symlink():
                raise RuntimeError(f"Concurrent change at {path}, rerun the check.")
            os.replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)
    return sync(home)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Back up and update existing profiles")
    raise SystemExit(int(bool(sync(Path.home(), parser.parse_args().apply))))
