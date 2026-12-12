# Limits, checkpoints and recovery

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/worker-recovery/references/limits-and-recovery.md>

**TLDR:** Full rule text for the `worker-recovery` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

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
[Reliable agent dispatch](../../worker-dispatch/references/reliable-agent-dispatch.md)

**Choose the model and budget by phase.** Keep the master capable, normally at the
strongest tier and maximum effort. Use direct commands or regular workers for specified
execution and select model and effort explicitly. For heavy generic jobs, use tested
native clients, difficulty-based selection and shared quota meters while preserving
scientific pins. Get personal account status from agent-sync.
[Subscription routing](../../model-budget/references/subscription-plan-routing.md)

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
[Authentication recovery](../../worker-dispatch/references/reliable-agent-dispatch.md#authentication-recovery)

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
authorized master and user channels. Route authorized mail through
[Rule 26](../../mail/references/mail.md#trigger-rule-26). Honor task restrictions including no-email.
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
   once per incident. Email Brando under [Rule 26](../../mail/references/mail.md#trigger-rule-26)
   only on completion or an event needing him. Deduplicate. Remove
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
