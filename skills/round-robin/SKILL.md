---
name: round-robin
description: Spreads heavy or unattended agent work across all the owner's AI accounts instead of one. Use when starting experiments, a mega QA, overnight or autonomous work, a billed batch, or any run that could use a lot of tokens, and when a running job hits a usage limit.
---

# Run heavy work on the account with room

Never default to one account, and never to Cursor cloud credits. Pick the account first, then launch.

1. **Find the snapshot.** Use the path in your `round-robin` settings, or the `ROUND_ROBIN_SNAPSHOT` environment variable. Pull its repository first (`git pull --rebase`). If the file is missing or unreadable, stop and report it; never guess an account.
2. **Ask the picker.** Run `python3 ~/agents-config/skills/round-robin/scripts/pick_account.py --snapshot <path>`. Add `--json` to parse the result and `--job writing` for writing-only routes. It skips accounts that are disabled, stale, without a reading, or under their reserve, and honors the preference order in the snapshot's `policy`.
3. **Launch on the pick.** Start the job with the CLI the picker prints (for example `codexd`, `clauded` or `agy`), under the pins your task needs (`model-budget`, `worker-dispatch`). Record the account, CLI, model and the picker's reading in the job's checkpoint.
4. **Fail over, don't stop.** When the job hits a usage limit, rerun the picker with `--exclude <account-id>` and continue the checkpoint on the next account, as [Failing over](references/failover-and-mega-qa.md#failing-over) says.
5. **Compose with mega QA.** Each reviewer stage asks the picker for its own account ([Mega QA](references/failover-and-mega-qa.md#mega-qa)).
6. **Stop when nothing is available.** Exit code 3 means every account is gated. Wait for the earliest reset the picker's reasons name, or checkpoint and report. Never use paid credits, overage, top-ups, Cursor cloud agents or a key you were not given for the job.

The picker reads numbers; it never refreshes them. Refresh a snapshot only from an account's own meter, and keep its read time ([schema](references/snapshot-schema.md)).

Run `python3 ~/agents-config/skills/round-robin/scripts/test_pick_account.py` after changing the picker. It passes when every test reports `ok`.

## Rules of engagement

- **Authorized:** reading the snapshot, running the picker, and launching on an account it picks through that account's own CLI.
- **Ask only when:** the rules name no case. Exit code 3 is a stop, not a question.
- **Ends when:** the job is launched on the picked account with the pick recorded, or the stop is reported.
