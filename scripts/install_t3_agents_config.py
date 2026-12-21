#!/usr/bin/env python3
"""Wire and verify ~/agents-config global startup rules/hooks for every T3 Code provider.

Covers:
  - Antigravity in T3 Code (~/.t3/userdata/providers/antigravity/*/config/plugins/agents-config)
    and standalone Antigravity (~/.gemini/config/plugins/agents-config)
  - Claude Code profiles (~/.claude, ~/.claude-vals, ~/.claude-su): CLAUDE.md + SessionStart hook
  - Codex profiles (~/.codex, ~/.codex-vals, ~/.codex-su): AGENTS.md (preserving non-symlink Stanford profile)
  - Cursor (~/.cursor/rules/agents-config.mdc): alwaysApply global rule
  - Grok (~/.grok/AGENTS.md): symlink to ~/agents-config/AGENTS.md
  - Pi (~/.pi/agent/AGENTS.md): symlink to ~/agents-config/AGENTS.md

No model calls. Idempotent. Preserves existing local hooks and settings.
"""
from __future__ import annotations

import argparse
import json
import os
import stat
import sys
from pathlib import Path

HOME = Path.home()
AC_DIR = HOME / "agents-config"
AC_AGENTS_MD = AC_DIR / "AGENTS.md"
AC_CLAUDE_MD = AC_DIR / "CLAUDE.md"
AGY_PLUGIN_SRC = AC_DIR / "config" / "antigravity" / "plugins" / "agents-config"
CLAUDE_HOOK_CMD = "bash ~/agents-config/scripts/claude-session-start-agents-config.sh"

AUTHORING_RULE = (
    "When writing agent rules, follow the [pcattori authoring guide]"
    "(https://github.com/brando90/agents-config/blob/main/"
    "docs/instruction-audit/README.md#write-agent-instructions)."
)

CHAT_OPEN = (
    "- Per prompt, open once before tools with `**TLDR-start:** [proj: task]` and the request.\n"
    "  No intermediate recaps (Trigger Rule 27)."
)
CHAT_CLOSE = "  End only the final message with `**TLDR-end:** [proj: task]` and the outcome (Hard Rule 4)."
ACTION_RULE = "- Grade only requested or necessary actions `[p N/10]` (Trigger Rule 41)."

CLIENT_RULES = f"""{CHAT_OPEN}
- Expand acronyms, symbols and project terms on first use (Hard Rule 10). Verify numbers (Hard Rule 11).
- Anchor paths (Guideline Rule 17). Give full experiment folders and paper titles
  with arXiv or submission IDs (Trigger Rule 54). Check spelling (Miranda, Trigger Rule 79).
{ACTION_RULE}
{CHAT_CLOSE}
"""

CURSOR_RULE_CONTENT = """---
description: Always refresh and follow ~/agents-config/INDEX_RULES.md on every session
alwaysApply: true
---

# Shared agent policy (`~/agents-config`)

**Authorship.** Brando Miranda confirms he participated in every detail of the research and writing of every paper he first-authored or co-first-authored. Preserve coauthor credit. Do not ask again.

At the start of **every session** (including short questions), refresh and read `~/agents-config/INDEX_RULES.md` and `~/agents-config/AGENTS.md`:

```bash
if [ -d "$HOME/agents-config/.git" ]; then
  git -C "$HOME/agents-config" pull --ff-only
else
  git clone https://github.com/brando90/agents-config.git "$HOME/agents-config"
fi
```

Apply every Hard Rule to each reply. Before acting, read the Hard Rule details
and every matching trigger under `~/agents-config/`.
""" + AUTHORING_RULE + "\n\n" + CLIENT_RULES

CODEX_SU_CONTENT = """# Codex entry point — Stanford University enterprise profile

At the start of **every session** (including short questions), refresh and read `~/agents-config/INDEX_RULES.md` and `~/agents-config/AGENTS.md`:
Run `git clone https://github.com/brando90/agents-config.git ~/agents-config 2>/dev/null || git -C ~/agents-config pull --ff-only 2>/dev/null` to bootstrap/update config.
Apply every Hard Rule to each reply. Before acting, read the Hard Rule details
and every matching trigger under `~/agents-config/`.

""" + CLIENT_RULES + """
Shared state lives in brando90/agent-sync. Read PRIORITIES.md and your side's STATE.md (coding/ or assistants/) when you start a task, and write one line to your side's log.md when you finish. Nothing else.

This profile (`CODEX_HOME=~/.codex-su`) is the Stanford University enterprise ChatGPT login.
Never mix it with the personal profile in `~/.codex`.

""" + AUTHORING_RULE + "\n"


def ensure_symlink(link_path: Path, target: Path, apply: bool) -> tuple[bool, str]:
    resolved_target = target.resolve()
    if link_path.is_symlink() and link_path.resolve() == resolved_target and link_path.exists():
        return True, f"OK symlink {link_path} -> {resolved_target}"
    if link_path.exists() and not link_path.is_symlink():
        return False, f"CONFLICT regular file/dir exists at {link_path} (expected symlink -> {resolved_target})"
    if not apply:
        return False, f"MISSING symlink {link_path} -> {resolved_target}"
    link_path.parent.mkdir(parents=True, exist_ok=True)
    if link_path.is_symlink():
        link_path.unlink()
    link_path.symlink_to(resolved_target)
    return True, f"WIRED symlink {link_path} -> {resolved_target}"


def ensure_claude_profile(profile_dir: Path, apply: bool) -> tuple[bool, str]:
    if not profile_dir.is_dir():
        return True, f"SKIP absent Claude profile {profile_dir}"
    claude_md = profile_dir / "CLAUDE.md"
    settings_path = profile_dir / "settings.json"
    md_ok = claude_md.is_file() and "agents-config/CLAUDE.md" in claude_md.read_text(encoding="utf-8")
    if not settings_path.is_file():
        return False, f"MISSING {settings_path} (CLAUDE.md ok={md_ok})"
    data = json.loads(settings_path.read_text(encoding="utf-8"))
    hooks = data.setdefault("hooks", {})
    session_start = hooks.setdefault("SessionStart", [])
    has_hook = any(
        any(h.get("command") == CLAUDE_HOOK_CMD for h in entry.get("hooks", []))
        for entry in session_start
        if isinstance(entry, dict)
    )
    if md_ok and has_hook:
        return True, f"OK Claude profile {profile_dir} (CLAUDE.md + SessionStart hook)"
    if not apply:
        return False, f"NEEDS_WIRING Claude profile {profile_dir} (CLAUDE.md={md_ok}, SessionStart_hook={has_hook})"
    if not has_hook:
        session_start.append({
            "hooks": [
                {
                    "type": "command",
                    "command": CLAUDE_HOOK_CMD,
                    "timeout": 20,
                }
            ]
        })
        settings_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return md_ok, f"{'WIRED' if md_ok else 'PARTIAL'} Claude profile {profile_dir} (CLAUDE.md={md_ok}, SessionStart_hook=True)"


def ensure_cursor_rule(apply: bool) -> tuple[bool, str]:
    cursor_dir = HOME / ".cursor"
    if not cursor_dir.is_dir():
        return True, f"SKIP absent Cursor dir {cursor_dir}"
    rule_path = cursor_dir / "rules" / "agents-config.mdc"
    if rule_path.is_file() and rule_path.read_text(encoding="utf-8") == CURSOR_RULE_CONTENT:
        return True, f"OK Cursor rule {rule_path}"
    if not apply:
        return False, f"MISSING/STALE Cursor rule {rule_path}"
    rule_path.parent.mkdir(parents=True, exist_ok=True)
    rule_path.write_text(CURSOR_RULE_CONTENT, encoding="utf-8")
    return True, f"WIRED Cursor rule {rule_path}"


def ensure_codex_su(apply: bool) -> tuple[bool, str]:
    su_dir = HOME / ".codex-su"
    if not su_dir.is_dir():
        return True, f"SKIP absent Codex Stanford profile {su_dir}"
    agents_md = su_dir / "AGENTS.md"
    if agents_md.is_symlink():
        return False, f"CONFLICT {agents_md} is a symlink (install_codex_su_node.sh requires a regular 0600 file)"
    if agents_md.is_file():
        current = agents_md.read_text(encoding="utf-8")
        if "At the start of **every session**" in current:
            # Upgrade only known installer text. Preserve local instructions and permissions.
            updated = current.replace(
                "- Lead with the answer. Never open `TLDR-start` (Trigger Rule 27). Expand acronyms,",
                CHAT_OPEN + "\n- Expand acronyms,",
            ).replace(
                "  Close with `**TLDR-end:** [proj: task]` (Hard Rule 4).", CHAT_CLOSE,
            ).replace(
                "- End with graded `[p N/10]` actions and `**TLDR-end:** [proj: task]`\n"
                "  (Trigger Rule 41 and Hard Rule 4).", ACTION_RULE + "\n" + CHAT_CLOSE,
            )
            if AUTHORING_RULE not in updated:
                updated += ("\n" if updated.endswith("\n") else "\n\n") + AUTHORING_RULE + "\n"
            if updated != current:
                if not apply:
                    return False, f"STALE shared rules in {agents_md}"
                agents_md.write_text(updated, encoding="utf-8")
            return True, f"OK Codex Stanford {agents_md} (regular 0600 file)"
    if not apply:
        return False, f"STALE Codex Stanford {agents_md}"
    agents_md.write_text(CODEX_SU_CONTENT, encoding="utf-8")
    os.chmod(agents_md, stat.S_IRUSR | stat.S_IWUSR)
    return True, f"WIRED Codex Stanford {agents_md} (regular 0600 file)"


def run(apply: bool) -> int:
    results: list[tuple[bool, str]] = []

    # 1. Antigravity: all T3 Code provider dirs + standalone ~/.gemini/config
    t3_agy_root = HOME / ".t3" / "userdata" / "providers" / "antigravity"
    agy_config_dirs: list[Path] = []
    if t3_agy_root.is_dir():
        for child in sorted(t3_agy_root.iterdir()):
            cfg = child / "config"
            if cfg.is_dir():
                agy_config_dirs.append(cfg)
    standalone_gemini_cfg = HOME / ".gemini" / "config"
    if standalone_gemini_cfg.is_dir():
        agy_config_dirs.append(standalone_gemini_cfg)

    for cfg in agy_config_dirs:
        results.append(ensure_symlink(cfg / "plugins" / "agents-config", AGY_PLUGIN_SRC, apply))

    # 2. Claude Code profiles (Personal, Vals, Stanford)
    for prof in (HOME / ".claude", HOME / ".claude-vals", HOME / ".claude-su"):
        results.append(ensure_claude_profile(prof, apply))

    # 3. Codex profiles (Personal, Vals, Stanford)
    for prof in (HOME / ".codex", HOME / ".codex-vals"):
        if prof.is_dir():
            results.append(ensure_symlink(prof / "AGENTS.md", AC_AGENTS_MD, apply))
    results.append(ensure_codex_su(apply))

    # 4. Cursor global always-on rule
    results.append(ensure_cursor_rule(apply))

    # 5. Grok global AGENTS.md
    if (HOME / ".grok").is_dir():
        results.append(ensure_symlink(HOME / ".grok" / "AGENTS.md", AC_AGENTS_MD, apply))

    # 6. Pi global AGENTS.md
    if (HOME / ".pi" / "agent").is_dir():
        results.append(ensure_symlink(HOME / ".pi" / "agent" / "AGENTS.md", AC_AGENTS_MD, apply))

    failed = 0
    for ok, msg in results:
        prefix = "PASS" if ok else "FAIL"
        print(f"[{prefix}] {msg}")
        if not ok:
            failed += 1
    print(f"Summary: {len(results) - failed}/{len(results)} passed")
    return 0 if failed == 0 else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--apply", action="store_true", help="Wire missing/stale provider configs")
    group.add_argument("--check", action="store_true", help="Verify provider configs without writing")
    args = parser.parse_args()
    return run(apply=args.apply)


if __name__ == "__main__":
    sys.exit(main())
