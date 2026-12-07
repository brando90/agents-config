# Automatic Claude and Codex jobs

**Doc link:** <https://github.com/brando90/agents-config/blob/main/rules/automation.md>

**TLDR:** Before starting an automatic job, set its transcript path and end condition
and add its [manifest](../automation/manifest.md) row. Stop new calls at 80% of either
weekly meter, email Brando when a loop stops, and get his yes before restarting.

## What counts as an automatic job

**Apply these rules to every unattended Claude or Codex call.** This covers Brando and all
agents, including Claude Code, Codex and ub9sc. It includes cron, launchd, systemd, queue
runners, supervisors, watchdogs, watchers, loops, unattended tmux or screen sessions,
headless and background agents, and anything that restarts them.

## The rules

1. **Save the transcript and each call's result.** Choose the log path before launch.
   Save each call's JSON result with model, effort, tokens and cost in the job's log folder.
   Never start without a log path or use `--no-session-persistence`, `--ephemeral` or an
   equivalent flag.
2. **Set an end condition.** Use a time limit, item count or stop file. Bound waiting loops
   too, including a provider hold or sleep-and-retry loop.
3. **List the job before its first start.** Put its purpose, owner, account, host, schedule,
   end condition, log path, exact stop command and stop-email recipients in
   [automation/manifest.md](../automation/manifest.md). Stop an unlisted job when found.
4. **Gate every launch at 80%.** Read both the all-model and Fable weekly meters before
   each launch. Stop launching new calls when either reaches 80%.
5. **Email both inboxes when a loop stops.** For completion, a limit, an error or a kill,
   email `brando.science@gmail.com` and `brandojazz@gmail.com`. Include what ran, why it
   stopped, the log path and the suggested next step, even if it is "done, ignore".
6. **Get Brando's yes for each restart.** This applies to manual restarts and restarts from
   watchdogs, cron, launchd keep-alive or tmux. Stop normally with SIGTERM. Keep all files
   and logs and rename them when needed.
7. **Default to Sonnet 5.5 at medium effort.** Opus or Fable at max effort and Codex
   `ultra` require Brando's yes for that job, recorded in its manifest row.

## How this fits the other rules

- **Use the unattended defaults and stop rules.** They take precedence over Hard Rule 8's
  master defaults and Rules 44, 48 and 58's automatic account continuation. On a limit,
  stop the job and send the stop email. Do not transfer work automatically to another account.
- **Keep interactive transcripts.** A session where Brando or an agent he is talking to
  types each turn is interactive. Its transcript still needs to be saved, as it is by default.
- **Keep secrets out of logs and the manifest.** Follow Hard Rule 1.

## Before starting a job

1. Pick the log path and the end condition.
2. Add and commit the manifest row with its stop command.
3. Start with logging enabled and confirm the first log line exists.
4. Put the stop email in the exit path (a trap or final step), so it still runs after a kill
   where the host allows.

## Finding jobs nobody listed

**Inventory each host.** Run `ps -eo pid,etime,args | grep -E 'claude|codex'`,
`crontab -l`, `launchctl list` on Mac, `systemctl --user list-timers` on Linux, and
`tmux ls`. Compare the results with the manifest. Add each extra job with its stop
command or stop it.
