---
name: claude-app-session-sync
description: Use when restoring missing Claude skills or hooks, switching accounts, or finding terminal sessions in the Claude desktop app.
---

# Sync Claude profiles and sessions

Choose the script by what is missing. Preview its changes before applying
them. Use the same target options on both runs.

## Restore instructions and skills

Run [profile sync](scripts/sync_claude_profiles.py) from the canonical
checkout. Check the listed profiles, then repeat with `--apply` to add
the missing imports, skill links and hooks. Existing links and real
folders stay in place.

```bash
cd ~/agents-config/skills/claude-app-session-sync/scripts
python3 sync_claude_profiles.py
```

## Restore a conversation

Use [session sync](scripts/sync_claude_app_sessions.py) for a missing
desktop conversation. Check the account and organization in the preview.
Follow the [target and backup instructions](references/procedure.md)
before applying changes, then quit and reopen Claude.

Repeat the preview. It should find nothing left to add. Check the
signed-in account before resuming work because it determines billing.

**Rule aliases:** [Trigger Rule 73](references/pins-and-projects.md#trigger-rule-73), [Trigger Rule 86](references/pins-and-projects.md#trigger-rule-86).
