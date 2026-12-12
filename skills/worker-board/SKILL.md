---
name: worker-board
description: Use when coordinating several workers from one master checkpoint, or reporting a job's status on the agent board.
---

# Keep the master checkpoint and board current

**When you coordinate other workers over time** (dispatches, watches, a ranked dispatch list, decisions waiting for the user; one experiment, a lookup or a delegated review does not count), keep one master at `<repo>/experiments/CKPT_MASTER_tmux<N>_<agent>_<sid8>.md`. `<N>` is the tmux or byobu session name (no window or pane; characters outside letters, digits, `_` and `-` become `-`; `none` outside tmux). `<agent>` is your client's label in your `worker-board` settings. `<sid8>` is the first eight characters of the full conversation or thread ID (extend on collision). Keep the name across moves and resumes, never use `CKPT_MASTER.md` or dated duplicates, and designate one writer if a conversation is resumed twice.

**Write it** as plain text with timestamps ([Rule 44](../worker-recovery/references/limits-and-recovery.md#trigger-rule-44)) in one or two screens, linking worker `CKPT_<task>.md` files and [Rule 37](../expt-results/references/live-results.md#trigger-rule-37) `results.md` ledgers. Sections, in order: Identity and recovery (full conversation or thread ID, absolute working directory, resume command; the board's `--resume-dead` covers Claude Code only), Hazards, Owned workers, Watches, Decisions waiting for the user ([Rule 41](../reply-format/references/reply-format.md#trigger-rule-41) tags), Ranked dispatch list, Landings, Next commands. Section fields: Rule 45.

**After every landing, dispatch, decision and hand-back,** keep `Created:` fixed, set `Last updated:` from the real clock as `MM-DD-YYYY HH:MM TZ` ([Rule 53](../doc-conventions/references/documents.md#trigger-rule-53); older `YYYY-MM-DD` stamps stay valid), commit, push and give the path in your reply. Record the shared allowance, selected roles and remote recovery owner; never leave active work without one.

**Before you stage in a shared checkout,** name each owned file (`git add a.tex b.tex`), never `git add -A`, `git add .` or `git add <dir>`. Check `git diff --stat --cached` and read the staged diff. If another session's pushed work has been built on, keep history and correct the record with `git notes add` (steps: Rule 45).

**When a master retires,** set `**Status:** RETIRED (successor: <file>)` at the top. Archive it with `git mv` to `experiments/archive/master_checkpoints/` only after verifying every owned worker, watch and recovery duty is retired, completed, cancelled or acknowledged by the successor. Never delete it or leave a root placeholder (steps: Rule 45).

**Whenever you start, resume, supervise or report work the board shows** (Rule 52):

1. **Write receipts** as the execution owner: small atomic ones on each meaningful change plus a non-model liveness update about every 120 seconds, under one stable run ID (kept across coordinator restarts, new per run). Never include credentials or full prompts. Fields: Rule 52.
2. **Poll deterministically** through the shared collector about every 120 seconds (local rendering may stay at 20), with no competing renderers. Use a model only in a bounded check for ambiguity, failure, recovery or a milestone, never per poll.
3. **After a launch or status change,** verify the actual row (canonical experiment, real receipt or process). Show coordinator, worker or driver, and result progress separately.
4. **Mark stale or unverified evidence** with timestamps and show last-known counts as such. Never infer zeros, freshness or completion from cache. The execution owner supplies missing receipts.
5. **Route the contract** through both entry points and the dispatch instructions; record which live agents and hosts acknowledged it ([board contract](../../machine/mac.md#agent-board-which-agent-is-in-which-tmux-window)).

## Rules of engagement

**Authorized:** commit and push checkpoint updates; archive a verified retired record.
**Ask only when:** the rules name no case; decisions for the user go in the Decisions section.
**Ends when:** the update is pushed and the board row shows the real receipt or process.

**Rule aliases:** [Trigger Rule 45](references/master-checkpoint.md#trigger-rule-45), [Trigger Rule 52](references/master-checkpoint.md#trigger-rule-52)
