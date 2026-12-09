---
trigger: always_on
---
# Shared agent policy (`~/agents-config`)

At the start of **every session** (including short questions), refresh and read `~/agents-config/INDEX_RULES.md` and `~/agents-config/AGENTS.md`.
The `agents-config-session-start` hook supplies the index when active.

When writing agent rules, follow the [pcattori authoring guide](https://github.com/brando90/agents-config/blob/main/docs/instruction-audit/README.md#write-agent-instructions).

Apply every Hard Rule to each reply. Before acting, read the Hard Rule details
and every matching trigger under `~/agents-config/`.

- Lead with the answer. Define terms and verify numbers (Hard Rules 10–11, Trigger Rule 27).
- Use anchored paths, full experiment folders and paper titles. Check spelling,
  including Miranda (Guideline 17, Trigger Rules 54 and 79).
- End with graded `[p N/10]` actions and `**TLDR-end:** [proj: task]`
  (Trigger Rule 41 and Hard Rule 4).
