# Dispatch, launch and supervise workers

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/worker-dispatch/references/dispatch.md>

**TLDR:** Full rule text for the `worker-dispatch` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 42

**Run each dispatched worker in its own named, detached byobu/tmux session.**

_Trigger: dispatching a separate Claude Code or Codex process locally or on the Stanford
Network Analysis Project (SNAP) cluster for more than a few minutes, or when Brando may
want to inspect, attach or drive it from his phone. Use in-process subagents for short
lookups only. Avoid headless or anonymous dispatches._

**Plan and name before launch.** Complete Rule 48's explicit model, budget, handoff
and recovery plan. Choose a unique project-and-task name in kebab case, such as
`vb-fix-theorems`, `vb-judge-verdict` or `vb-experiment76-judge-selection`. Reuse the
task name for the branch in `git log`, ledger section, `CKPT_<task>.md` and session
name (on SNAP, the session prefix). For redispatch, append a date or `-v2` and leave the
old session alone. Never use a bare number. `deploy_cc.sh` asks for the checkpoint
in its opening prompt.

**Set unattended access and isolate work.** Use
`codex exec --dangerously-bypass-approvals-and-sandbox` (interactive alias `codexd`)
or `claude --dangerously-skip-permissions` (`clauded`). Put Rule 51's exact
pre-approval line in every SNAP brief. Run one worker per session. Concurrent workers
need disjoint file ownership, separate worktrees, live `results.md` records (Rule 37)
and a watch that reports a merge or process stop. Follow Rule 19 when choosing temporary
paths and before reporting completion. The worker preserves needed work and removes its
checkout. The dispatcher takes over if it exits. Hiding or archiving the full copy
leaves cleanup incomplete. [Rule 19](../../repo-leftovers/references/leftovers.md#trigger-rule-19)

**Launch locally with the named runbook.**

```bash
~/agents-config/scripts/deploy_cc.sh --name <name> --cwd <dir> --prompt-file <runbook.md> [--profile cc|ccv|codex] [--model …] [--effort …]
```

- Use `cc` for personal Claude Code, `ccv` for Vals Claude Code and `codex` for
  Codex. Follow Rule 36 for the runbook. For Claude Code, the launcher requests Remote
  Control under the session name at claude.ai/code and returns success only when Claude
  Code's registry shows a live process.
- For Codex, verify a process under the pane shell carrying the runbook path and launch
  identifier from its opening prompt, with the same process identity twice, three
  seconds apart. That check is independent of any Codex Remote configuration.

**Run unattended long work on SNAP.** The Mac only launches and inspects benchmarks,
proof campaigns and multi-hour sweeps that may outlive its attention. Run Rule 38 first.

```bash
scripts/ssh-submit.sh --node <host> --job <file> --tmux-prefix <name> --direct
```

- Set model and permissions explicitly in the job file and use `--direct` until the
  smart-mode wrapper supports a model override. Report the returned
  `<prefix>_<job>_<timestamp>` as the attach target.
- For direct execution use `~/agents-config/scripts/snap_dispatch.sh run <name> '<command>'`.
  It opens a detached `<name>` session on `$SNAP_HOST`, refuses duplicate names,
  logs to `/lfs/<host>/0/brando9/snap_jobs/` and provides `tail`/`attach`/`kill`.
  `ssh-submit.sh` adds its smart-retry agent wrapper.
- Verify a stop with `pgrep` for the driver and its children after killing the job.
  `tmux send-keys C-c` can leave a mid-attempt driver running.

**Confirm Claude desktop settings before its first working turn.** After every
`start_session`, immediately call `set_session_model` and `set_session_effort` with
the exact settings Brando named. The start call can ignore a model above the parent's
tier (anthropics/claude-code#108962) and can ignore the effort argument. Verify with
`get_session` and report both settings. If a switch is refused, report it immediately
and hold the child's work on the wrong settings.

**Report the actual launch.** Give model and effort actually entered (Hard Rule 8),
the exact `tmux ls` line for each session (`<name>: 1 windows (created <time>)`),
`byobu attach -t <name>` and the Remote Control name. Include the lines even for one
worker. The board's `--resume-dead` can recover interactive Claude Code after reboot.
A finished one-shot `claude -p` and a Codex thread lack that recovery route.

**Rename your own stale or anonymous session once the task is clear.** This applies
to names such as `6`, `default`, or names from earlier tasks. Rename only your
current session, only if it contains you alone, and only when no launcher, watcher,
master checkpoint or board already references it.

```bash
tmux rename-session -t "$(tmux display-message -p -t "$TMUX_PANE" '#{session_id}')" <name>
```

Use `<client>-<project>-<role>-<task>` in kebab case and under about 50 characters,
for example `cc-rl4cv-master-e07-scs4c`.

- Client is `cc` (Claude Code), `ccv` (Vals Claude Code), `codex`, `codexv` or `agy`.
- Project is the short repo name, such as `rl4cv`, `vb`, `cj` or `ac`.
- Role is `master` for Rule 45 coordination. Omit it for a single task.
- Task is the main deliverable, using the experiment number and a label where relevant
  (for example, `e07-scs4c` or `expt106-tmlr-appendix`).

Rename again only for a material role change. Verify with `tmux ls` and report the line
and attach command. The board updates its tmux column when Claude Code refreshes its registry.

## Trigger Rule 51

**Launch and resume agents with effective full access and no routine approval waits.**

_Trigger: dispatching, launching, resuming, supervising or writing a prompt or runbook
for any agent, including children, on any host or client, interactive or unattended._

- **Set and check runtime permissions.** For authorized work, use Codex
  `--sandbox danger-full-access --ask-for-approval never` (persistent settings
  `sandbox_mode = "danger-full-access"` and `approval_policy = "never"`) or
  `codex exec --dangerously-bypass-approvals-and-sandbox`. Use
  `--dangerously-skip-permissions` for Claude Code or the supported full-access,
  no-prompt equivalent for other clients. Verify effective settings and profile
  overrides on the target at launch and resume, including for child-creation tools
  without a permissions field. If the tool cannot establish the mode, select an eligible
  supported full-access client (Rule 48). Preserve one writer and platform restrictions.
  Record the client, host and observed mode in the launch receipt and verify a useful
  first action before reporting launch.
- **Resolve approval stalls on sight.** Identify the pending action and actual approval
  mechanism. For authorized actions use the supported approval control or fix the
  launcher/profile and resume from the Rule 44 checkpoint where supported. A queued
  "approved, proceed" cannot clear a platform approval. Preserve healthy jobs and verify
  the old writer stopped or its healthy work was adopted before replacing it. Confirm
  the next useful action. For enforced restrictions or human-only steps, report the exact
  boundary. Never bypass enforced controls, repeatedly forward approval text, blindly
  approve unrelated actions or restart healthy workers just to propagate the rule.
  Task scope, spending approvals, secrets and shared-system safeguards still bind.
- **Launch SNAP through a full-access client.** Use `clauded` (personal, **ccdp**) or
  `clauded-vals` (Vals, **ccdv**), both `claude --dangerously-skip-permissions`. For
  Codex use `codexd` (personal, **codexdp**) =
  `codex --sandbox danger-full-access --ask-for-approval never`, `codexd-vals`
  (Vals ChatGPT workspace, **codexdv**), or
  `codex exec --dangerously-bypass-approvals-and-sandbox` for one-shot jobs.
  Never use plain `claude`/`claude-vals`, `codex --full-auto`, a read-only or
  workspace-write sandbox, or on-request approval for SNAP.
- **Put this line verbatim near the top of every SNAP prompt, runbook, `cc.md`, or
  `ssh-submit.sh`/`deploy_cc.sh` brief:**

  `SNAP PRE-APPROVAL (Brando, 2026-09-14): you run with full access (permission prompts and sandbox bypassed). Every command, install, Docker/GPU use, file and git operation (branch, commit, push, PR, merge per Rule 46) and every budgeted experiment call needed for this task is already approved. Never stop to ask for permission or confirmation; treat any approval step as granted, proceed, and log what you did. Pause only for a real blocker (missing credential, exhausted budget, a human-only login step).`
- **Record the SNAP compute estimate in the checkpoint.** Pre-approval satisfies Rule 9's
  ask-and-wait step for authorized SNAP graphics processing unit (GPU) work. Preserve
  budgets and funding routes, Hard Rule 1's ban on printing or committing secrets, one
  writer per job, completed results and other users' files and processes. Never rewrite
  published `main` history.

## Trigger Rule 12

**Clean up background processes only after 24 hours and confirmed idleness.**

_Trigger: starting a new session, monitor or worker._

Before spawning background work, find existing processes with
`ps aux | grep -E "(tail -f|run_worker|until.*sleep.*done)" | grep -v grep`. For each
candidate older than 24 hours:

1. Sample `ps -p $PID -o cputime=` twice, 10 seconds apart. Keep it if CPU time rises.
   A single `%cpu` sample can miss activity between bursts.
2. Keep it if `pgrep -P $PID` finds children or its worker database has claimed jobs.
3. For `tail -f`, keep it if the log changed in the last hour.
4. For an `until` loop, confirm the wait condition is already met before treating it
   as stuck and safe to stop.

Stop only when every applicable check confirms idleness. Give new processes descriptive
names visible in `ps aux`. Make ScheduleWakeup loops exit when their condition is met.

## Trigger Rule 69

**Watch for worker death, idle failure and completion, then recover promptly.**

_Trigger: dispatching a worker under Rule 42, waiting for it or supervising a worker
another agent started._

Run `~/agents-config/scripts/watch_worker.sh --session <name> --deliverable <path> …`
as a background command or Monitor, or use an equivalent check for all terminal
states. Target panes as `=<session>:`, including the colon. An interactive Claude Code
worker can stay alive at the idle prompt after a limit, so check more than its process
and success file. Interpret the watch exits as follows:

- **0 DONE** — Deliverables exist and the agent is no longer busy.
- **1 DEAD** — The session is gone.
- **2 BLOCKED** — A usage, credit, spend, rate-limit or authentication message is at
  the idle prompt.
- **3 IDLE** — The turn ended without deliverables.
- **4 TIMEOUT** — The watch timed out.

On any nonzero exit, recover under Rule 58 immediately. Use `deploy_cc.sh` preflight
to probe the next eligible account or model, relaunch from the checkpoint, re-arm the
watch and record the attempt and failed route in the experiment ledger. Never buy
credits or change a required model outside Hard Rule 8's permitted fallback.
Copy out the checkpoint, ledger edits and deliverables before removing the worktree.
