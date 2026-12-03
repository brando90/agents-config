---
name: claude-app-session-sync
description: Use when terminal sessions are missing from the Claude desktop app after using clauded, clauded-vals, or clauded-su, when switching app accounts, or when syncing Claude profiles on a new Mac or after adding a skill.
---

<a id="claude-app-session-sync-all-claude-accounts-in-sync"></a>

# Bring Claude profiles and terminal sessions into sync

Use the profile script for missing instructions, skills or hooks. Use the
session script when a terminal conversation is missing from the desktop app.
Both use Python 3, discover local profiles by directory, and preview changes
when run without `--apply`.

<a id="profiles-same-agents-config-everywhere"></a>

## Give each profile the shared instructions

Run the [profile sync](scripts/sync_claude_profiles.py) from the canonical checkout.
It discovers `~/.claude`, `~/.claude-<name>` and `CLAUDE_CONFIG_DIR`. Supply
`--profile-dir <path>` for an additional profile (repeatable).

```bash
python3 ~/agents-config/skills/claude-app-session-sync/scripts/sync_claude_profiles.py
python3 ~/agents-config/skills/claude-app-session-sync/scripts/sync_claude_profiles.py --apply
```

It appends the shared `CLAUDE.md` import, links missing repo skills and adds
the `auto-update-tools.sh` and `refresh-agents-config.sh` hooks where missing.
Existing text, skills, hooks and account-specific settings (model, effort,
theme and the personal Herdr hook) stay in place. Each existing file the
script edits gets a `<file>.bak-ac-sync-<date>` backup.

A pull updates linked skills for every account. Rerun the script when adding
a skill or a profile, then start a new session. A clean preview reports
`already in sync` for each profile.

<a id="use"></a>

## Make terminal sessions appear in the app

The app displays the index for its signed-in account and organization.
Interactive terminal sessions can have transcripts without index records. The
[session sync](scripts/sync_claude_app_sessions.py) adds missing records and copies
missing non-default transcripts to `~/.claude/projects` so the app can resume
them. It moves only session metadata and transcripts and leaves existing
records, transcripts and credentials alone.

```bash
python3 ~/agents-config/skills/claude-app-session-sync/scripts/sync_claude_app_sessions.py
python3 ~/agents-config/skills/claude-app-session-sync/scripts/sync_claude_app_sessions.py --apply
```

**Choose the target.** The preview shows the target folder, counts and a
sample. The script uses `CLAUDE_CODE_ACCOUNT_UUID` and
`CLAUDE_CODE_ORGANIZATION_UUID` if they identify an existing index. Otherwise
it picks the most recently modified account/org folder. Use the same options
on the preview and apply runs.

| To | Option |
|---|---|
| Fill a particular app index | `--target <account>/<org>` |
| Fill every signed-in account/org index | `--all-accounts` |
| Also list headless workers (e.g. `sdk-cli`, `claude -p`) | `--include-headless` |
| Omit the non-default profile prefix, e.g. `[vals]` | `--no-tag` |

The script takes the title from the transcript, then the first prompt. It
indexes profiles with a `projects` directory under `~/.claude*`. It also
considers `CLAUDE_CONFIG_DIR`, but looks up transcripts under the directory's
basename in the home folder. Only the profile script accepts `--profile-dir`.

**Reload and verify.** Quit Claude with Cmd+Q and reopen it to reread the
index. Closing the window alone leaves the app running. A second preview
should show zero records to create. Before writing each target, the script
copies its index to `claude-code-sessions-backup-<date-time>/` in the Claude
application support folder. Restore that copy to its original target if
needed. If two targets hit the same second-stamped backup name, rerun the
preview and apply the remaining `--target` individually after the second changes.

<a id="limits"></a>

## Resume under the intended account

New turns from the desktop app are written to `~/.claude/projects`. The
original profile keeps its transcript. Billing follows the app's signed-in
account, so switch to the Vals account in the app for Vals-funded work.

<a id="sessions-why-vals-sessions-were-missing-found-11-02-2026"></a>

For an app upgrade or a recurring Vals issue, compare the index with a native
record. The [index layout and observed versions](references/session-index.md)
give the baseline for that comparison.
