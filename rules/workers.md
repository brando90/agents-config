# Workers: detailed rules

**Doc link:** <https://github.com/brando90/agents-config/blob/main/rules/workers.md>

**TLDR:** Read the matching sections when routed here by `~/agents-config/INDEX_RULES.md`.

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

## Trigger Rule 36

**Recommend model and effort outside the prompt and summarize the prompt at its end.**

_Trigger: creating a prompt for another coding agent, including any copy-paste prompt
for Claude Code, Codex, Cursor or Antigravity, or editing a saved scheduled-task prompt.
Examples include `cc.md`, `agents_v2.md`, `PROMPT_*.md` and `coding_agent_prompt.md`._

**(a) Give Brando a one-line reason first, then the model and effort.** Put both in the
reply outside the prompt block or file. Do this in every channel, including chat,
WhatsApp, Slack and email, even for one-line prompts.

- Match the size and risk under Hard Rule 8. For most work suggest Codex GPT-5.6 Sol at
  `high`, with `xhigh` only for hard reasoning, or the matching Claude Code tier.
  For well-specified bulk experiments use a regular thinking tier such as
  `claude-sonnet-5` or GPT-5.6 Terra. For reasoning-critical work use Codex
  `gpt-6-astra` with `model_reasoning_effort="ultra"` or Claude Code
  `claude-fable-5-1` with `"effortLevel": "max"`. Explain which level the task needs.
- For self-dispatched calls such as `codex exec …` or `clauded -p …`, follow Hard Rule 8
  without a recommendation block. Explain any departure from its defaults.
  Scheduled-task prompt formatting also requires no separate recommendation.
- Put selected provider/model/effort, exact launch command, eligible fallback order,
  immutable experiment pins and recovery/notification instructions in the self-contained
  remote runbook or adjacent verified dispatch manifest (Rule 48). These are execution
  instructions for the worker.

**(b) End handoff prompts and prompts saved for reuse with a `TL;DR:`** of 1–2
sentences covering what the prompt does, its models/tools and its output. For prompt
files, also keep Rule 16's opening `# Title` and `**TLDR:**`. The opening summary
for a `cc.md`-style file takes 2–6 sentences on the action, success criterion,
deliverable and any essential constraint. Keep that fuller opening even when the ending
fits in one line. Rule 16's ordinary-document default stays 1–2 sentences.
[Agent Prompt format](../workflows/expts-and-results.md)

**For saved automation, scheduled-task and heartbeat prompts, use the end-only format.**
Open with a descriptive `# Title`. Put exactly one closing `**TLDR-end:**` inside the
prompt, with Hard Rule 4's project/task tags and the purpose, action, update destination
and existing stopping condition. Say if it is ongoing or if no stop condition is
specified. Use 1–2 sentences by default and preserve any longer specialized summary.
This closing replaces (b)'s ending and overrides Rule 16's opening summary. Omit
`**TLDR-start:**` and `**TLDR:**` at the top. Base the summary on the body, which
governs any conflict. For a readability edit preserve the operational instructions,
target, cadence, model, notifications and enabled or paused state.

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
leaves cleanup incomplete. [Rule 19](maintenance.md#trigger-rule-19)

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

## Trigger Rule 44

**Keep a dated, resumable checkpoint on disk.**

_Trigger: starting a campaign, sweep, multi-phase experiment or dispatched worker,
anticipating or hitting an account, provider, context or coordinator-turn limit, or
ending any session that touched an experiment folder. An ordinary multi-step task outside
an experiment folder needs no checkpoint on that basis alone._

**Create `CKPT_<task>.md` in the experiment or working directory.** Name it for the task
so concurrent tasks have separate files. For example,
`~/veribench/experiments/75_gold_sorry_closure/CKPT_gold_reference_repair.md`.
Set `Created:` once and take `Last updated:` from a fresh
`date "+%m-%d-%Y %H:%M %Z"` on every edit (Rule 53). Use brief bullets for current
state, landings, exact next command and blockers.

**Keep these six headings in order below the timestamps.** Each
`experiments/<NN>_<setup>/` folder needs at least one checkpoint. Every session that
changed anything in it updates, commits and pushes the checkpoint with its work before
ending. Leave it untouched when nothing changed.

1. **Goal** — One line on the question the experiment answers.
2. **What ran** — Dated runs, sweeps, commits and sessions since the last update.
3. **Results** — Measured numbers with denominators and uncertainty (Hard Rule 11),
   or `none yet`.
4. **Stuck / blocked** — What is blocked, by whom or what, and since when, or `nothing`.
5. **Next steps** — Ranked, with the exact next command for the first step.
6. **Brando to-do** — Decisions and actions only Brando can take, or `none`.

**Update on meaningful events.** When a run starts or ends, a result changes, a blocker
appears or clears, a step lands or a session ends with changes, edit the state block
in place and append exactly one line to `## Log` in
`MM-DD-YYYY HH:MM TZ -- what changed` format. Keep the timestamps and six headings to
about 30 lines. Trim the state block only. Never rewrite the whole file, alter old log
lines, or make clock-driven or "nothing new" updates.

**Keep recovery and result records usable.** The checkpoint supplies state and commands
for a successor. Rule 37's `results.md` supplies measured results and a summary for
Brando. Short runs may combine both in one file if resume information exists on disk.
Rule 48 adds input/policy revisions, actual model/effort, attempt identity and budget,
quota/error state, ownership transfer and the verified next step. Record meaningful
recovery events in live results. The dated weekly update and daily to-do read checkpoints
from GitHub. Master checkpoints link to them under Rule 45.

**Continue through limits.** Before an imminent limit, preserve the owned diff and
artifacts, exact next step, native failure scope, remaining allocation and live child
identities. After abrupt exit reconstruct only evidenced state. Hand off the hashed
checkpoint to an eligible existing account or agent without asking again, using
Rule 48. Verify hash acknowledgement, effective permissions and first useful output.
Keep scientific bounds and failed gates in force.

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

## Trigger Rule 48

**Budget through completion and verify continuation when a route is blocked.**

_Trigger: dispatching or supervising a long worker, inheriting a master role, or
anticipating or hitting authentication, allowance, credit, context or coordinator-turn
exhaustion._

Brando's existing eligible OpenAI work/Vals, personal and Stanford/school accounts,
analogous Claude accounts and other supported clients across Macs and SNAP are authorized
without asking again (10-09-2026). The text `master agent:` designates the coordinator.
Infer ongoing coordination under Rule 45 without asking. Read the canonical classification,
inventory and bounded handoff procedure.
[Reliable agent dispatch](../workflows/reliable-agent-dispatch.md)

**Choose the model and budget by phase.** Keep the master capable, normally at the
strongest tier and maximum effort. Use direct commands or regular workers for specified
execution and select model and effort explicitly. For heavy generic jobs, use tested
native clients, difficulty-based selection and shared quota meters while preserving
scientific pins. Get personal account status from agent-sync.
[Subscription routing](../workflows/subscription-plan-routing.md)

- Record shared-account usage/reset evidence or unknown, a conservative next-phase
  estimate, finishing and review reserve, concurrency and a short verified fallback order.
- Reconsider at 25% remaining by default and start no new expensive batch at 10%.
  These are planning heuristics. Unknown usage does not authorize unmeasured fan-out.

**Deliver a verified, resumable handoff.** Save the runbook, dated `CKPT_<task>.md`,
live `results.md` and dispatch manifest in the owned work or experiment directory.
Push scanned task-owned material, fetch the exact revision on the target and verify
hashes or durable artifact transfer. Check worker acknowledgement of inputs, model and
process plus a real first action. Preserve private runtime paths and immutable inputs.

**Make recovery survive the master.** Assign one named remote recovery owner and a
non-model watchdog for actual processes, child jobs, errors and completion evidence.
Record and verify executable, state, cadence, notifications, stop/retry conditions and
reboot behavior. Simulate harmless failure before relying on unattended recovery.
Keep observation-only launchers or monitors in their verified role. A laptop-only watch
is insufficient.

**Recover authorized sign-in autonomously.** Classify transport, authentication,
model entitlement, included allowance, prepaid balance and administrator limits
separately. Use vendor-supported sign-in or refresh with the authorized account, including
the signed-in Mac browser for a remote worker. Serialize by credential profile, preserve
healthy child jobs and never clone active refresh credentials across machines.
Verify target login and the next useful bounded action. Ask only for a required human
step or materially new access. Never bypass passwords or verification. Treat a sleeping
Mac or inaccessible browser as a recovery dependency.
[Authentication recovery](../workflows/reliable-agent-dispatch.md#authentication-recovery)

**Inventory actual routes.** Use nonsecret account/profile, client and usage evidence and
deduplicate shared allowance and aliases. Rank first by role, intelligence and funding
eligibility, then supported autonomy/tools and effective full access, then remaining
allowance and finishing reserve. Verify candidates such as Codex, Claude, Cursor, Grok
and Antigravity before counting them as installed clients or independent accounts.
Record unknown or unreachable routes. Verify target policy revision and leave offline
hosts marked unsynchronized.

**Replace one writer and finish the smallest missing unit.** Preserve partial work and
findings, lock recovery and fence the old writer or adopt healthy children before
transfer. Use the exact hashed checkpoint and an eligible existing account or agent.
Verify account, model, effort, permissions, hash acknowledgement and first useful
output. For context or turn limits, use an eligible fresh or native continuation when
supported. Check subscription capacity separately.

- Apply the workflow's finite inventory, candidate attempts and deadline. Three failed
  probes do not exhaust six known accounts. Preserve scientific and reviewer launch caps,
  measured turn/call/resource budgets, deadlines, failed gates and user stops across
  every replacement.
- Use in-scope provider keys with a cost cap where eligible (Hard Rule 9). Never buy
  access, create accounts, borrow credentials, weaken acceptance or reopen a failed
  study through account switching.
- Record verified continuation or the exact blocker, skipped candidates and remaining
  bounds. Arrange a real bounded wake-up only when permitted.

**Notify and finish.** Record meaningful quota-risk and failover events durably. Use
authorized master and user channels. Existing unattended email authorization uses
`brando.science@gmail.com` with all four inboxes explicitly in BCC under Rule 26,
including sender and To addresses. Honor task restrictions including no-email.
Deduplicate by job, incident and state, and report delivery failures. Finish verified
outputs, checks, required review and authorized publication to main with its completion
record. Rule 46 owns the landing receipt.

**Arm both layers for `ac-scheduler`.** When Brando asks for `ac-scheduler`, a
scheduler, check-ins or done/critical emails for running work, record both layers'
paths, cadences and stop conditions in the experiment checkpoint.

1. **Host watchdog.** Run without model calls on the execution host. Use cron about
   every 15 minutes for runs under about 6 hours, 30 minutes up to about 2 days,
   and 60 minutes beyond. Check each loop's tmux/process liveness, done/blocked
   markers, progress freshness and disk. Relaunch a dead or blocked loop at most
   once per incident. Email `brando.science@gmail.com` with all four inboxes in BCC
   under Rule 26 only on completion or an event needing Brando. Deduplicate. Remove
   the cron line when all jobs finish. Verify mail and simulate failures with a fake
   mailer. SNAP `mail` reached a Gmail inbox on 10-05-2026. See VeriBench experiment
   106's `scripts/watchdog_v5.sh`.
2. **Master check-in.** About hourly, verify watchdog health, handle authorized
   Mac-side command-line re-login (computer use last), dispatch dependent work
   and send the final results email. Never duplicate watchdog emails. Use the native
   same-conversation heartbeat: the Codex Desktop existing-chat heartbeat (clock icon,
   Scheduled tab) or a Claude Code session task (CronCreate or `/loop`). Claude Code
   has no sidebar icon for this task. Ask "show my scheduled tasks" to list it.
   It fires only while the session is open and expires after 7 days. Host watchdogs
   appear in neither scheduler. Claude Desktop local routines and cloud routines
   (`/schedule`) each start a fresh session. Cloud routines cannot SSH into SNAP.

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
   [Board implementation contract](../machine/mac.md#agent-board-which-agent-is-in-which-tmux-window)

## Trigger Rule 57

**Choose the recommended route and keep going.**

_Trigger: about to gate work on clarification, approval, an `AskUserQuestion` menu,
an A/B choice, or a worker's routing, configuration or scope escalation._

- **Make and record the decision.** Choose what you would label **(Recommended)**.
  Say what you chose and why in one or two lines, keep going and record it in the
  experiment ledger, `CKPT_<task>.md`, commit message or worker state. If the choice
  requires judgment you lack, delegate the choice to a subagent with the options,
  evidence and constraints. Ask it for a pick and one paragraph of rationale, then
  act on the pick.
- **Use the route that needs no human step first.** Try an available desktop connector,
  authorized account or Rule 58 agent before asking for OAuth approval, sign-in or
  CAPTCHA. Fix recurring causes, such as a Google OAuth app in Testing mode issuing
  refresh tokens that expire after 7 days (publishing the app fixes that cause).
- **Apply only sourced gates.** Check the rule, person's instruction or contract for
  confidentiality, approval or clearance gates. Leave release-only questions for
  release. For clear direction on a rule, skill, refactor or experiment, skip draft
  approval, feedback gates and calibration menus. Document, verify and land the
  recommended choice (Rules 8 and 51).
- **Pause for Brando only at binding decisions.** This covers destructive or irreversible
  actions on shared systems (deleting data or evidence, force-pushing, rotating a
  credential, killing another owner's live run), new spend beyond a cap or a new
  purchase, outward publication in Brando's name (email, collaborator Slack, public
  repo, arXiv, tweet), or an action that breaks a Hard Rule. Finish independent work
  first. Present the exact proposed action.
- **Keep status and Brando's to-do factual.** Check the repo's records before calling
  status unverifiable. Include material results and only actions or decisions he
  alone can take. Drop optional, resolved or already answered items and omit
  instructions for steps he finished.

## Trigger Rule 58

**Continue through an eligible existing account or agent when your route stops.**

_Trigger: quota, context or coordinator-turn exhaustion, rate limits, missing tools
or permissions, insufficient executor capability or time._

1. Checkpoint under Rule 44 and use Rule 48's inventory, classification and verified
   handoff. Brando's existing eligible accounts need no further approval. Prefer
   supported autonomy and sufficient intelligence, including an appropriate already-owned
   agent. Check the full finite inventory within its bounds and deduplicate aliases.
2. For cross-provider recovery, verify tools, actual model/effort, effective full
   access, account/payer and remaining allocation. Keep one writer, adopt healthy
   children and verify hashed checkpoint acknowledgement and first useful output.
   Record attribution and explicit blocked or unverified states.
3. Keep any applicable approved-client or no-provider-key constraints, Hard Rule 9's
   provider-key rules, project funding rules for measured calls, scientific caps,
   failed gates, user stops and Hard Rule 8 acceptance in force. Never create accounts,
   borrow credentials, buy credits or incur new charges.
4. At a true blocker, continue independent authorized deterministic work and preserve
   the exact continuation boundary. Claim all accounts are exhausted only with
   evidence. Apply Rules 48, 51 and 57.

## Trigger Rule 67

**Brief only binding limits and default to allowed.**

_Trigger: writing a worker brief, runbook, prompt or handoff, or explaining permissions
to Brando._

Give the worker full access and let it choose methods, including approved model routes,
subagents, scripts and commits from its own checkout. State each actual rule, person
or task limit once with its reason. Check uncertain limits before imposing them.
Preserve secrets, sealed or private data, budgets, approvals, scientific pins and other
owners' work. Omit precautionary limits such as "no model calls", "read-only" or
"no subprocesses" unless required. Skip safeguards as reassurance in the reply.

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

## Trigger Rule 73

**Pin sessions only while they run work Brando cares about or need his input.**

_Trigger: pinning, unpinning, renaming, finishing, handing off or resuming a pinnable
session, or a coordinator check-in._

- **Title each pin with the last-active date and one status.** Use `MM-DD-YYYY`
  (Rule 53), `[RUNNING]`, `[NEEDS YOU]` or `[DONE]`, then the project and deliverable.
  Example: `10-20-2026 [RUNNING] free-CC: private authoring plan`. Update the date
  when useful work resumes on a new day. Keep `[RUNNING]` for live remote work and
  `[NEEDS YOU]` for a required decision, even while chat is idle.
- **Set final status and unpin in the same turn** when the session finishes, hands
  off or stops with nothing running on its behalf. Coordinators also unpin sessions
  idle for more than a day with nothing running for them. Keep Projects pinned
  under Rule 86.
- **Use supported client controls.** In Claude desktop use `ccd_sidebar`
  `set_pinned` false. `mark_completed` clears a needs-input or failed dot without
  archiving. Use Codex's own controls in Codex and report unavailable tools.
  Name scheduled-task runs for Brando because routine runs cannot be pinned.
  For out-of-reach Remote Control rows on other machines or cloud sessions, list exact
  titles on Brando's to-do so he can unpin them.
- **Explain markers when needed.** Blue dot means unread, yellow dot means input
  needed, and a triangle means the last turn failed.

## Trigger Rule 74

**Grade next steps out of 10 and complete the 9s and 10s in the same turn.**

_Trigger: suggesting next steps, options or follow-ups to Brando, including each
substantive coordinator report._

Grade how clearly each action is right and worth doing now. Act without asking on
every 9/10 or higher and report what you completed. List remaining items in descending
order with a grade and one-line reason. Keep grades honest. Preserve spending,
outward-facing, destructive and other approval requirements at every grade.

## Trigger Rule 75

**Try every reachable cluster before reporting a run stuck.**

_Trigger: a run is pending, capped or failed on a cluster such as Sherlock, FarmShare,
SNAP, skampere, mercury or Delta/ACCESS, or Brando asks why it has not started._

In the same turn, without asking which host to use:

1. List idle GPUs on every reachable cluster. Match each pending job to GPU memory,
   driver and CUDA version, disk and tensor-parallel size.
2. Launch what fits on empty GPUs using free hardware only. Never trigger Duo, use
   paid cloud or application programming interface (API) spend, take a non-empty GPU
   or change a frozen protocol's analysis.
3. Log checkpoint, quantization, thinking mode, serving version and hardware/serving
   deviations in the experiment's GitHub notes. Release idle allocations when done.
4. If a launch is blocked, for example because detached execution is refused,
   report the exact blocker and provide a ready one-line launcher.

## Trigger Rule 86

**Keep every Project in every Claude account pinned.**

_Trigger: starting a Claude desktop or claude.ai session, creating, renaming, moving
or looking up a Project, Brando switching to another Claude account, or a report of
missing Projects or sessions in the left sidebar._

1. **Compare the Projects list and Pinned in each account.** Use the app's own
   pin control the same turn. The desktop app blocks computer use, so use Claude in
   Chrome on https://claude.ai/projects where available. Scroll until every row loads.
   Open each row's `...` menu and choose `Pin`. An already pinned row starts
   with `Unpin`. Ignore the hidden `Unpin project` button on every row, which can
   bump the timestamp of an unpinned Project without pinning it.
2. **Verify what renders.** The sidebar displays 20 pinned Projects before
   `Show N more`. Expand it and compare the rendered names with the full list. If a
   pinned Project is missing, select `Unpin`, then `Pin` and verify it appears
   without dropping another. Skip the two starter `How to use Claude` Projects.
   Rule 73 unpins finished sessions only.
3. **Check the correct profile.** The verified mappings (11-04-2026) are Chrome
   `Default` for `brandojazz@gmail.com`, `Profile 4` for `brando9@stanford.edu`
   and `Profile 7` for `brando@vals.ai`. Only `Default` had Claude in Chrome
   connected. Pinning in another profile requires that profile's connected extension.
   Leave Chrome's `Allow JavaScript from Apple Events` disabled. Claude.ai has no
   account-menu organization switcher. The personal account's `Stanford`
   organization is a prepaid Console organization without Projects.
4. **Sync terminal sessions for all profiles.** Dry run first:
   `python3 ~/agents-config/skills/claude-app-session-sync/sync_claude_app_sessions.py --all-accounts`.
   Then run with `--apply`, quit with Cmd+Q and reopen.
5. **Report "pinned N of M" per account.** If a control is unavailable, give Brando the
   exact unpinned Projects. Do this on the trigger without waiting for a separate request.
