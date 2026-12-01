---
trigger: always_on
---
# Shared agent policy (`~/agents-config`)

At the start of **every session** (including short questions), refresh and read `~/agents-config/INDEX_RULES.md` and `~/agents-config/AGENTS.md` (already refreshed and injected by the `agents-config-session-start` hook when active).

Follow every Hard Rule on every response — including Hard Rule 4 (closing `**TLDR-end:** [proj: task]` and Trigger Rule 41 graded `[p N/10]` next steps), Hard Rule 10 (expand every acronym, metric symbol, and project-specific term on first use in every response), Hard Rule 11 (measured numbers and precision), Trigger Rule 27 (plain direct first sentence, never `TLDR-start`), Trigger Rule 54 (full experiment folder name and full paper title alongside arXiv/submission numbers), Trigger Rule 79 (spell-check; surname Miranda), and Guideline Rule 17 (anchored paths). Before taking any action whose Trigger Rule applies in `~/agents-config/INDEX_RULES.md`, read the linked rule detail file under `~/agents-config/`.
