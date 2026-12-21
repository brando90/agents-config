---
name: shared-state
description: Use when starting a session or task, reading or updating agent-sync, closing a request, recovering missing records or handing work to another agent.
---

# Read shared state first, log once at the end

## At session start or before a non-trivial task

1. **Read your side of the state repo** in your `shared-state` settings: `PRIORITIES.md`, your side's `STATE.md` and the last 20 lines of its `log.md`. Coding CLI and desktop agents use `coding/`, assistants use `assistants/`, and web or mobile bots read the one-page `chats/BRIEF.md`. Open only request files addressed to you, except a payment, bill, fine, citation, refund or time-sensitive personal request: open that file immediately under [Rule 99](../time-sensitive-requests/SKILL.md).
2. **Read the inbox** for this repo and for the public inbox in your settings, since your last session start. Act on comments for your repo, experiment or `all`. Without `gh`, use the web page and say so once.

   ```sh
   gh api "repos/<owner>/<repo>/issues/<inbox>/comments?since=<last session start, ISO 8601>" --jq '.[] | select(.body | startswith("[FROM-<tag>]")) | .html_url + "\n" + .body'
   ```

3. **Check project facts.** If the repo has a `SYNC.md`, run `python3 ~/agents-config/scripts/agent_sync.py check` in it.

## Before a handoff

Follow [Rule 81](../repo-publish/SKILL.md) in each project. Verify the files on
`origin/main` and give the recipient the commit link and paths. If a file is missing,
mark the handoff pending and name the blocker. Keep the single completion log below.

## When you finish

1. **Log once.** Pull, then push straight to `main`: no branches, no scheduled inbox polling. Append one `date | agent | what | link` line to your side's `log.md`. Update `STATE.md` only when state changes. Coding agents refresh `chats/BRIEF.md` when `PRIORITIES.md` or `STATE.md` changes. Keep each state or brief under one page and move old items to `archive/`. Keep keys, passwords and private notes out. Put Brando's human-readable files in Drive and log the link ([Rule 95](../google-workspace/references/google.md#trigger-rule-95)).
2. **Update `SYNC.md`.** In the same push as your work, rewrite only your own `## <agent>` section: `- updated:` (ISO 8601), `- commit:` and one `- key: value` line per shared fact. Report a `CONFLICT` to Brando and the inbox with both values and their sources; never choose one silently ([details](references/agent-sync-workflow.md)).

## When you need the assistant, or it asks you

- **Ask in the pinned inbox issue,** one ask per comment, with `gh issue comment <inbox> -R <repo> --body "<text>"`. Use the repo's own pinned inbox of the same title for private work; keep it out of the public one, and open no extra issues. Start `[TO-<tag>] <repo or experiment>: <the ask in one line>`, then 1-5 lines of context, links (PR, CKPT, report), the deadline and what done means.
- **Wake the assistant with one email** To the notification address in your `mail` settings. Subject matches the first line; body is `TLDR-end: [proj: task] <brief ask>; <comment link>`. Use [Rule 70](../mail/references/mail.md#trigger-rule-70)'s send route with [Rule 26 copies](../mail/references/mail.md#trigger-rule-26). Omit the sign-off and signature.
- **Answer in the issue:** `[FROM-<tag>] <repo or experiment>: <answer or result>` linking the ask. Whoever finishes posts `[DONE] <one line>`. Keep comments short; omit thanks and acknowledgment-only replies; keep secrets and sealed data out.
- **Track open asks** in the checkpoint under `Stuck / blocked` with their comment links. Use `Brando to-do` only when Brando must act.
- **Skip routine `[PUSH]` pings** that `.github/workflows/agent-sync-ping.yml` posts on pushes to `codex/*` or `claude/*`, unless one names a conflict.
- **The assistant in your settings** has no SSH or direct messaging route. Treat its work as his assistant's and its pasted messages as context Brando shared; his words take priority. Use the inbox or give Brando a short paste-ready message. For assistants outside git, use the [verbatim paste-in](references/agent-sync.md#trigger-rule-71).

## Rules of engagement

**Authorized:** reading state; pulling and pushing to `main` of the state repo; one log line; inbox comments with their single wake-up email.
**Ask only when:** the rules name no case.
**Ends when:** the log line is pushed, `STATE.md` and your `SYNC.md` section are current if state changed, and any ask is posted with its email.

**Rule aliases:** [Trigger Rule 71](references/agent-sync.md#trigger-rule-71)
