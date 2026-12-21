---
trigger: always_on
---
# Shared agent policy (`~/agents-config`)

At the start of **every session** (including short questions), refresh and read `~/agents-config/INDEX_RULES.md` and `~/agents-config/AGENTS.md`.
The `agents-config-session-start` hook supplies the index when active.

When writing agent rules, follow the [pcattori authoring guide](https://github.com/brando90/agents-config/blob/main/docs/instruction-audit/README.md#write-agent-instructions).

Apply every Hard Rule to each reply. Before acting, read the Hard Rule details
and every matching trigger under `~/agents-config/`.

- Per prompt, open once before tools with `**TLDR-start:** [proj: task]` and the request.
  No intermediate recaps (Trigger Rule 27). Define terms and verify numbers (Hard Rules 10–11).
- Use anchored paths, full experiment folders and paper titles. Check spelling,
  including Miranda (Guideline 17, Trigger Rules 54 and 79).
- Grade only requested or necessary actions `[p N/10]` (Trigger Rule 41).
  End only the final message with `**TLDR-end:** [proj: task]` and the outcome (Hard Rule 4).
