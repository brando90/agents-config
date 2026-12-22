---
name: automatic-jobs
description: Use when starting, scheduling or changing an unattended Claude or Codex job such as cron, launchd, a queue, a loop or a tmux run.
---

# Register, log and bound every unattended job

These steps cover every unattended Claude or Codex call by any agent: cron, launchd, systemd, queue runners, supervisors, watchdogs, watchers, loops, unattended tmux or screen sessions, headless and background agents, and anything that restarts them. A session where a person types each turn is interactive, and its transcript is still saved.

## Before starting or changing a job

1. **Pick the log path and the end condition:** a time limit, item count or stop file. Bound waiting loops too, including a provider hold or sleep-and-retry loop.
2. **Add and commit the [manifest](../../automation/manifest.md) row:** purpose, owner, account, host, schedule, end condition, log path, exact stop command and stop-email recipients. Stop an unlisted job when you find it.
3. **Choose the model:** the default in your `automatic-jobs` settings. The max-effort models there need Brando's yes for that job, recorded in its manifest row.
4. **Start with logging on** and confirm the first log line exists. Save each call's transcript and JSON result (model, effort, tokens, cost) in the job's log folder. Never use `--no-session-persistence`, `--ephemeral` or an equivalent flag.
5. **Put the stop email in the exit path** (a trap or final step), so it still runs after a kill where the host allows.

## Claude protection hold (Brando, 12-22-2026)

While `holds/claude.hold` (repository) or `~/.config/claude-guard/HOLD` (one host) exists, start no Claude writing, review or retry job on any account, and do not fail a Claude lane over to another Claude account; this overrides Hard Rule 5 for Claude. Non-Claude work and read-only recovery continue. Only Brando releases it. Once released, run each unattended Claude writing session through `scripts/claude_session_guard.py run` with `--output-format stream-json --verbose`, its `--scope`, `--expect-model`, a `--canary` workspace and the profile's `--config-dir`. Accept output only on `PASS`; a `HOLD` keeps the files for an opposite-family review plus tests (and a benchmark against the old version for performance code).

## While it runs

**Before every launch,** read both weekly meters named in your settings (all-model and top-model). Stop launching new calls when either reaches 80%.

**On a limit,** stop the job and send the stop email. Do not move work to another account; these stop rules override [Hard Rule 8](../model-budget/references/model-and-budget.md#hard-rule-8)'s master defaults and [Rules 44, 48 and 58](../worker-recovery/references/limits-and-recovery.md#trigger-rule-44).

**Exception: experiments in vb, vb-priv, corr vs ce and anarres** follow [Hard Rule 5](../compute-launch/references/compute.md#hard-rule-5) instead: they skip the 80% gate, run to the real limit, fail over to the next `round-robin` account and resume without a yes. Send the stop email only when every account is out, or for cost or a missing credential.

## When it stops

Email Brando once, for completion, a limit, an error or a kill, per [Rule 26](../mail/references/mail.md#trigger-rule-26): what ran, why it stopped, the log path and the suggested next step, even if it is "done, ignore". Stop normally with SIGTERM; keep all files and logs and rename them when needed. Restart only with Brando's yes for each restart, including from watchdogs, cron, launchd keep-alive or tmux. Keep secrets out of logs and the manifest ([Hard Rule 1](../secrets/references/protect-secrets.md#hard-rule-1)).

## Find jobs nobody listed

On each host run `ps -eo pid,etime,args | grep -E 'claude|codex'`, `crontab -l`, `launchctl list` (Mac), `systemctl --user list-timers` (Linux) and `tmux ls`. Compare with the manifest. Add each extra job with its stop command, or stop it.

## Rules of engagement

**Authorized:** starting a job once its manifest row, log path and end condition exist; stopping an unlisted job.
**Ask only when:** restarting (except Hard Rule 5 experiments), and for a max-effort model on that job. Brando's yes is required each time.
**Ends when:** the job has stopped at its end condition, a limit or a kill and the stop email has gone out.

**Rule aliases:** [What counts as an automatic job](references/automatic-jobs.md#what-counts-as-an-automatic-job), [The rules](references/automatic-jobs.md#the-rules), [How this fits the other rules](references/automatic-jobs.md#how-this-fits-the-other-rules), [Before starting a job](references/automatic-jobs.md#before-starting-a-job), [Finding jobs nobody listed](references/automatic-jobs.md#finding-jobs-nobody-listed)
