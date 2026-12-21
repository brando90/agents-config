# Shared state in agent-sync

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/shared-state/references/agent-sync.md>

**TLDR:** Full rule text for the `shared-state` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 71

**Read and update shared state and route assistant requests.** Apply at
session start or for a non-trivial task, when you need Brando's assistant
for external work or a decision or heads-up, and when you start or finish
work with a project `SYNC.md` or report a shared count, gate or status.

- **Use private `brando90/agent-sync` for live state.** The public
  `brando90/agents-config` can name the private repo and holds rules, skills,
  workflows and dotfiles. In agent-sync, `assistants/` is writable by
  ub9sc, Dot and Grokbot, and `coding/` by Claude Code, Codex, Pi, Antigravity
  and other CLI/desktop agents. Web and mobile bots (ChatGPT, Claude.ai,
  Gemini) read the one-page `chats/BRIEF.md`.
- **Read at task start.** Open `PRIORITIES.md`, your side's `STATE.md` and the
  last 20 lines of its `log.md`. Open only request files addressed to you,
  except a payment, bill, fine, citation, refund or time-sensitive personal
  request: open that file immediately under Rule 99.
  Put cross-side requests on the receiving side as
  `requests/<to-agent>-<date>-<slug>.md`.
- **Write on completion.** Pull before writing and push straight to
  `main`, with no branches or scheduled polling. Append one
  `date | agent | what | link` line to your side's `log.md`. Update
  `STATE.md` only when state changes. Coding agents refresh `chats/BRIEF.md`
  when `PRIORITIES.md` or `STATE.md` changes. Keep each state or brief under
  one page and move old items to `archive/`. Keep keys, passwords and
  private notes out. File Brando's human-readable artifacts in Drive and
  log the link under Rule 95.
- **Identify the assistant.** `ultimate_brando9` is Brando's
  [Scalable Coworker](https://app.scalable.inc/), from Rylan and Max's
  company. Its chat is “Ultimate Brando9 Scalable Coworker”. Brando's
  “ub9sc” (“ultimate brando9 scalable coworker”), “coworker”, “Scalable
  Coworker”, “UB9”, “ub9's coworker” and “ultimate brando 9” refer to this
  assistant. It has no SSH or direct messaging route. It commits and
  opens PRs as `scalable-coworker[bot]`, texts on WhatsApp and handles his
  mail, calendar and admin in Slack and WhatsApp. Treat its work as his
  assistant's and its pasted messages as context Brando shared. His words
  take priority. Use the inbox or give Brando a short paste-ready message.
- **Use the pinned inbox.** For agents-config or work outside a private
  repository, use [brando90/agents-config#68](https://github.com/brando90/agents-config/issues/68),
  “Agent inbox: coding agents <-> ultimate_brando9”. Private repository
  work, including vb-priv-bmg, uses its own pinned inbox issue of the same
  title. Keep private work out of #68. Use comments there and open no extra
  issues for it.
- **Read the inbox at session start.** Run this for the repo inbox and #68.
  Act on comments for your repo, experiment or `all`.
  If `gh` is unavailable, use the web page and say so once.

  ```sh
  gh api "repos/<owner>/<repo>/issues/<inbox>/comments?since=<last session start, ISO 8601>" --jq '.[] | select(.body | startswith("[FROM-UB9]")) | .html_url + "\n" + .body'
  ```

- **Keep project facts in `SYNC.md`.** Example `experiments/vb-priv/SYNC.md`.
  Each agent owns a `## <agent>` section with `- updated:` (ISO 8601),
  `- commit:` and one `- key: value` line per shared fact. At session start,
  run `python3 ~/agents-config/scripts/agent_sync.py check` in the repo.
  Rewrite only your own section in the same push as your work. Report a
  `CONFLICT` to Brando and the inbox with both values and their sources.
  Never silently choose one.
  [Setup and details](agent-sync-workflow.md)
- **Leave routine push pings to GitHub.** `.github/workflows/agent-sync-ping.yml`
  posts `[PUSH]` with commits, the `SYNC.md` diff and conflicts to the inbox
  on every push to `codex/*` or `claude/*`. Its Brando mention wakes the
  assistant by email without a separate send. Skip these comments unless
  they name a conflict.
- **Send one ask per inbox comment.** For #68 use
  `gh issue comment 68 -R brando90/agents-config --body "<text>"`.
  Start with `[TO-UB9] <repo or experiment>: <the ask in one line>`.
  Add 1–5 lines of context, links (PR, CKPT, report), deadline and what
  done means. Then wake the assistant with one email To
  `brando.science@gmail.com`, subject matching the first line, body
  `TLDR-end: [proj: task] <brief ask>; <comment link>`. Use the Rule 70
  send route with [Rule 26 copies](../../mail/references/mail.md#trigger-rule-26).
  Omit the sign-off and signature (Hard Rule 4).
- **Answer and close in the issue.** The assistant posts
  `[FROM-UB9] <repo or experiment>: <answer or result>` and links the ask.
  Whoever finishes posts `[DONE] <one line>`. Keep comments short.
  Omit thanks and acknowledgment-only replies, and keep secrets, tokens
  and sealed data out.
- **Track open asks in the checkpoint.** Put them in `Stuck / blocked`
  with their comment links. Use `Brando to-do` only when Brando must act
  (Rule 44). The assistant tells Brando what he needs via its own channels.
  Rule 70 run emails, Rule 15 chat answers and Rule 34 form steps still apply.

**Paste-in for assistants outside git.** Use verbatim.

```text
Shared state for all my agents lives in the private GitHub repo brando90/agent-sync. At the start of a task, read PRIORITIES.md and assistants/STATE.md and the last 20 lines of assistants/log.md. At the end, add one line to assistants/log.md: date | agent | what | link. Open a file in assistants/requests/ only if its name starts with your name. Never poll it, and never put keys or private notes in it. Human-readable files for Brando (screenshots, plots, advisor feedback, slides, PDFs, notes) go in the Google Drive folder Agent Sync (human-readable) at https://drive.google.com/drive/folders/1ixidxjqOkpc2bT53rRk-DP-kBwbZMoL6, in a subfolder per project, named YYYY-MM-DD_<source>_<what>.<ext>; the log link is that Drive link, and the file stays out of this repo.
```
