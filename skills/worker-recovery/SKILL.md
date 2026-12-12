---
name: worker-recovery
description: Use when a usage, context or capacity limit stops work, a tool fails mid-task, or dispatch needs a capacity check or checkpoint.
---

# Checkpoint, then continue past a limit

1. **When you start a campaign, sweep, multi-phase experiment or dispatched worker, and before you end
   a session that changed an experiment folder,** write or update `CKPT_<task>.md` there
   ([format](references/limits-and-recovery.md#trigger-rule-44)): set `Created:` once, take
   `Last updated:` from a fresh `date "+%m-%d-%Y %H:%M %Z"` on every edit, then keep in order Goal;
   What ran; Results (denominators and uncertainty, or `none yet`); Stuck / blocked (or `nothing`);
   Next steps (ranked, exact next command first); the to-do heading in your `worker-recovery`
   settings (or `none`). Commit and push it with the work; leave it untouched when nothing changed.
2. **On each meaningful event** (run starts or ends, result changes, blocker appears or clears, step
   lands), edit the state block in place and append one line to `## Log`:
   `MM-DD-YYYY HH:MM TZ -- what changed`. Keep timestamps and headings to about 30 lines. Never
   rewrite the file, alter old log lines or add clock-driven or "nothing new" updates.
3. **Before dispatching or supervising a long worker, or inheriting a master role** (text starting
   `master agent:` names the coordinator; infer ongoing coordination without asking, per
   [Rule 45](../worker-board/references/master-checkpoint.md#trigger-rule-45)), record shared-account
   usage and reset evidence (or `unknown`), a conservative next-phase estimate, the finishing and
   review reserve, concurrency and a short verified fallback order. Reconsider at 25% remaining; start
   no new expensive batch at 10%; unknown usage never authorizes unmeasured fan-out. Push the runbook,
   checkpoint, live `results.md` and dispatch manifest and verify hashes on the target. Name one
   remote recovery owner and a non-model watchdog, and simulate a harmless failure before relying on
   it; a laptop-only watch is not enough ([details](references/limits-and-recovery.md#trigger-rule-48)).
4. **When a limit is imminent or your route stops** (quota, context or coordinator-turn exhaustion,
   rate limit, missing tool or permission, executor too weak or too slow), save the owned diff and
   artifacts, exact next step, native failure scope, remaining allocation and live child identities
   (after an abrupt exit, reconstruct only evidenced state). Then hand the hashed checkpoint to an
   eligible existing account or agent: fence the old writer or adopt its healthy children, and verify
   account, model, effort, permissions, hash acknowledgement and first useful output. Claim exhaustion
   only with evidence (three failed probes do not exhaust six accounts); at a true blocker, continue
   independent authorized deterministic work ([route ranking](references/limits-and-recovery.md#trigger-rule-48)).
5. **When sign-in fails,** classify transport, authentication, model entitlement, included allowance,
   prepaid balance and administrator limits separately. Use vendor-supported sign-in with the
   authorized account, serialize by credential profile, never clone active refresh credentials across
   machines, and treat a sleeping Mac or inaccessible browser as a recovery dependency.
6. **When asked for `ac-scheduler`, a scheduler, check-ins or done/critical emails,** record both
   layers' paths, cadences and stop conditions in the checkpoint: a model-free host watchdog (cron
   about every 15 minutes under about 6 hours, 30 up to about 2 days, 60 beyond) and an about-hourly
   master check-in ([both layers](references/limits-and-recovery.md#trigger-rule-48)).

## Rules of engagement

- **Authorized:** handoff to the existing eligible accounts and clients in your `worker-recovery`
  settings, without asking again, and in-scope provider keys under a cost cap
  ([Hard Rule 9](../model-budget/references/model-and-budget.md#hard-rule-9)).
- **Ask only when:** a human step is required or access is materially new. Never create accounts,
  borrow credentials, buy credits, bypass passwords or verification, weaken acceptance or reopen a
  failed study by switching accounts. Scientific caps, failed gates and user stops hold.
- **Ends when:** the continuation is verified, or the exact blocker, skipped candidates and remaining
  bounds are recorded.

**Rule aliases:** [Trigger Rule 44](references/limits-and-recovery.md#trigger-rule-44), [Trigger Rule 48](references/limits-and-recovery.md#trigger-rule-48), [Trigger Rule 58](references/limits-and-recovery.md#trigger-rule-58)
