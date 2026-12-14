---
name: round-robin
description: Spreads heavy or unattended agent work across all the owner's AI accounts by spare credits, Cursor/Grok included. Use when starting experiments (key-project experiments never wait for an account), a mega QA, overnight or autonomous work, a billed batch, or any run that could use a lot of tokens, and when a running job hits a usage limit.
---

# Spread heavy work across the accounts that have credits

**Quick rules (Brando, Dec 14 2026; details under [Defaults](#defaults-brando-dec-14-2026)):**

- Run the picker, launch on its pick, fail over to the next pick on a limit. Never wait while any account has included usage.
- Key projects (vb, vb-priv, corr vs ce, anarres) never stall; with a plan router, launch them with `--urgent`.
- "Included plan usage only" means no overage, credits or top-ups. It is not a cap on experiments.
- A stale or missing reading is not "no allowance": re-read the account's own meter before reporting every account gated.
- Cursor/Grok is one ordinary lane; the picker takes it when it scores.

Use whichever accounts have credits, Cursor/Grok included. Pick the account first, then launch.

1. **Find the snapshot.** Use the path in your `round-robin` settings, or the `ROUND_ROBIN_SNAPSHOT` environment variable. Pull its repository first (`git pull --rebase`). If the file is missing or unreadable, stop and report it; never guess an account.
2. **Ask the picker.** Run `python3 ~/agents-config/skills/round-robin/scripts/pick_account.py --snapshot <path>`. Add `--json` to parse the result and `--job writing` for writing-only routes. It skips accounts that are disabled, stale, without a reading, or under their reserve, then picks among the rest by spare credits, as [How it picks](#how-it-picks) says. `--greedy` takes the top score; `--seed <value>` repeats a draw.
3. **Launch on the pick.** Start the job with the CLI the picker prints (for example `codexd`, `clauded`, `agy` or `agent`), under the pins your task needs (`model-budget`, `worker-dispatch`). Record the account, CLI, model and the picker's reading in the job's checkpoint.
4. **Fail over, don't stop.** When the job hits a usage limit, rerun the picker with `--exclude <account-id>` and continue the checkpoint on the next account, as [Failing over](references/failover-and-mega-qa.md#failing-over) says.
5. **Compose with mega QA.** Each reviewer stage asks the picker for its own account ([Mega QA](references/failover-and-mega-qa.md#mega-qa)).
6. **Stop when nothing is available.** Exit code 3 means every account is gated. First read the picker's reasons: an account skipped as stale, never read or past its reset window may have room, so re-read its own meter, update the snapshot from it (see [Failing over](references/failover-and-mega-qa.md#failing-over)), then rerun the picker. If every account is still gated, checkpoint and report the earliest reset the reasons name; for a key project also say which account returns first so the job resumes there. Never use paid credits, overage, top-ups or a key you were not given for the job.

## How it picks

- **Eligible:** fresh (read within the staleness limit, 12 h by default) and every live window at or above its reserve (20% left by default; the Cursor/Grok pool 30%).
- **Score:** `spare = pct_left - reserve` on the account's tightest window, and `score = spare * (1 + k / max(hours_to_reset, 1))` with `k = 24`. `hours_to_reset` is the soonest upcoming reset among the account's live windows, so credits that would expire unused are favored; a missing reset time counts as 168 h.
- **Draw:** weighted random in proportion to score, so many jobs running at once spread across accounts instead of piling onto one. `--greedy` takes the top score.
- **Ties:** the preference order breaks ties: personal accounts first (the Cursor/Grok pool included), then Stanford, then other keys, then Vals last. It does not override the score. This is the picker's order; a fixed-priority plan router (`tools/plan-router`, Vals and Stanford lanes first, personal lanes after) is a separate tool with its own order. Both honor reserves and the no-extra-charges rule.
- **Fallbacks** are listed by score, highest first.

Details: [snapshot schema](references/snapshot-schema.md#how-the-picker-decides).

The picker reads numbers; it never refreshes them. Refresh a snapshot only from an account's own meter, and keep its read time ([schema](references/snapshot-schema.md)).

Run `python3 ~/agents-config/skills/round-robin/scripts/test_pick_account.py` after changing the picker. It passes when every test reports `ok`.

## Defaults (Brando, Dec 14 2026)

- **"Included plan usage only"** means no overage, credits or top-ups on any account. It is a billing limit, never a cap on experiments. Brando, Dec 14: "experiments don't stall for key projects, especially if we have accounts that still have usage."
- **Key projects never stall:** jobs for vb, vb-priv, corr vs ce and anarres run on any account that still has included usage and fail over to the next one that has room (step 4) instead of waiting. With the plan router (`tools/plan-router`), launch these jobs with `plan-rr --urgent`: without it a personal lane waits up to 3 hours for a Vals or Stanford lane to return. Reserves still hold; a gated pool is skipped, not exceeded.
- **Cursor/Grok is one ordinary lane** in the same rotation: its shared pool and its own reserve are in the snapshot. It gets no special routing; the picker takes it whenever it scores.

## Rules of engagement

- **Authorized:** reading the snapshot, running the picker, and launching on an account it picks through that account's own CLI.
- **Ask only when:** the rules name no case. Exit code 3 is a stop, not a question.
- **Ends when:** the job is launched on the picked account with the pick recorded, or the stop is reported.
