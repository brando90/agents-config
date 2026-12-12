# Master checkpoint and agent board

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/worker-board/references/master-checkpoint.md>

**TLDR:** Full rule text for the `worker-board` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 45

**Keep a stable master checkpoint at the project's `experiments/` root.**

_Trigger: ongoing coordination of other sessions or workers, with dispatches (Rule 42),
watches, a ranked dispatch list (Rule 41) and decisions waiting for Brando. A single
experiment, short lookup, delegated review or ranked list alone does not qualify.
A project can have several masters._

**Use a unique filename based on the agent-board row.**
`<repo>/experiments/CKPT_MASTER_tmux<N>_<agent>_<sid8>.md` uses these fields:

- `<N>` is the numeric or named tmux/byobu session without window or pane. Replace
  characters outside letters, digits, `_` and `-` with `-`. Use `none` outside tmux.
- `<agent>` is `cc` (personal Claude Code), `ccv` (Vals Claude Code) or `cxd` (Codex).
- `<sid8>` is the first eight characters of the full Claude conversation or Codex thread
  ID. Extend it on collision.

For example, `~/veribench/experiments/CKPT_MASTER_tmux2_cc_857b13e6.md`. Keep the name
stable across moves and resumes. Update the header, and designate one writer if a
conversation is resumed twice. Never use a generic `CKPT_MASTER.md` or dated duplicates.

**Keep Rule 44's plain-text state and timestamps.** Use one or two screens and link to
worker `CKPT_<task>.md` files and Rule 37 `results.md` ledgers. Keep these sections in order:

1. **Identity and recovery** — Host, absolute working directory, full conversation/thread
   ID, profile, model/effort, current tmux session/window and the resume command.
   Use `clauded --resume <id>`, `clauded-vals --resume <id>` or
   `codex resume <thread-id>` for the corresponding client. The board's
   `--resume-dead` covers Claude Code only.
2. **Hazards** — Shared-checkout divergence, memory or quota pressure, idle sessions,
   and hook issues a successor needs first.
3. **Owned workers** — Session name, ID, runbook, state and landed work.
4. **Watches** — What each reports, when it ends, whether it survives the session and
   the command to restart it.
5. **Brando's decisions** — Use Rule 41 tags.
6. **Ranked dispatch list** — Follow Rules 41 and 42. Keep the model/effort recommendation
   outside the linked prompt (Rule 36).
7. **Landings** — Commits per affected repository.
8. **Next commands** — The exact continuation steps.

**Stage only owned files in shared checkouts.** Name them explicitly, for example
`git add a.tex b.tex`. Never use `git add -A`, `git add .` or `git add <dir>`
to stage a shared checkout. Check the staged set with `git diff --stat --cached` and read
the staged diff before committing. If another session's work is pushed and anyone has
built on it, leave history intact. Correct the record with `git notes add`, push
`refs/notes/commits`, credit the actual author and tell the affected session.

**Refresh after landings, dispatches, decisions and hand-backs.** Keep `Created:` fixed
and reread the real clock for `Last updated:` with `MM-DD-YYYY HH:MM TZ` (Rule 53,
for example `09-13-2026 19:16 PDT`). Existing `YYYY-MM-DD` stamps remain valid.
Commit and push updates and include the path in your reply. Record shared allowance,
selected roles and the remote recovery owner under Rule 48. Never leave active work
without a recovery owner if the master sleeps or retires.

**Retire and archive only after verifying ownership.** Set
`**Status:** RETIRED (successor: <file>)` at the top on retirement. Verify explicit
retirement and completion, cancellation or successor acknowledgement of every owned
worker, watch and pending recovery duty. Keep active, blocked and ownership-uncertain
records at the root. An old timestamp or idle badge is insufficient. Move a verified
retired record with `git mv` to `experiments/archive/master_checkpoints/` or the
established equivalent, preserving filename and evidence. Keep an index of old path, new
path, retirement reason and successor. Update live and relative links while preserving
frozen evidence's historical identity. Leave no root placeholder and never delete the
record. Add `Retired:` or `Archived:` at the verified date, keep the latest recovery
state at the top and mark earlier chronology historical.

## Trigger Rule 52

**Keep agent-board status current with receipts and independent liveness.**

_Trigger: any Claude Code, Codex or other agent starts, resumes, supervises or reports
work shown on the board._

1. **Write run-bound receipts.** The execution owner writes small atomic status receipts
   on meaningful changes and a non-model liveness update about every 120 seconds.
   Share a stable run ID across acknowledgements and progress, driver and watchdog
   receipts. Keep it across coordinator restarts and create a new ID for a distinct
   run. Include canonical experiment path, observed time, coordinator and driver
   process IDs, start times and boot identities, phase, completed/missing counts and
   blockers. Never include credentials or full prompts.
2. **Poll deterministically through the shared collector.** Poll about every
   120 seconds while the host and app are available. Local rendering can stay at
   20 seconds. Use a bounded reasoning check only for ambiguity, failure, recovery
   or a meaningful milestone within the current model, effort and budget limits.
   Avoid competing renderers and per-poll model calls.
3. **Verify the actual row after launch or a status change.** Confirm the canonical
   experiment and real receipt/process. Show coordinator activity, worker/driver
   activity and result progress separately. Keep workstream labels such as E4 intact.
   Base generation, scoring and completion on their own evidence.
4. **Mark stale or unverified evidence with timestamps.** Apply this to failed polls,
   missing identities, old receipts, disconnected hosts and workers without
   compatible receipts. Show last-known counts as such. Never infer zeros,
   freshness or completion from cached evidence. A sleeping Mac interrupts local
   updates. The execution owner supplies missing receipts.
5. **Route the contract through both entry points and dispatch instructions.** Record
   which live agents and hosts acknowledged it.
   [Board implementation contract](../../../machine/mac.md#agent-board-which-agent-is-in-which-tmux-window)
