---
name: experiment-dates
description: Use when starting, archiving or reopening an experiment folder, or recovering historical experiment dates.
---

# Date an experiment folder

Use the day work began. For an imported study, trace the date to the
[original history](references/historical-dates.md). For new work, use
the calendar date in Los Angeles.

## Name the study

Leave proposals unnumbered. Start an active study with a name like
`experiments/12_baseline_start_09Nov2026/`. When all phases are closed,
move it under `experiments/archive/` and add `_end_11Nov2026` in the same
commit. Remove the end date if the study reopens.

## Keep existing results reproducible

Follow the [rename checklist](references/procedure.md) before moving
anything. Find readers in code, documentation and other repositories.
Preserve files pinned by a freeze manifest and historical receipts.

Move the folder with Git, update live paths and verify the manifest hashes.
Run the project checks and search for old paths again. Explain each
reference that intentionally retains the old name.

**Rule aliases:** [Trigger Rule 88](references/lifecycle.md#trigger-rule-88).
