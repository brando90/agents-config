---
name: experiment-dates
description: Use when starting an experiment folder, archiving or reopening a study, or backfilling dates on historical experiment folders.
---

<a id="experiment-folder-dates-_start_--_end_"></a>
<a id="experiment-folder-dates-_start_ddmonyyyy--_end_ddmonyyyy"></a>

# Date an experiment folder

Use the folder name to tell a reader when work began and whether the study is archived.
Check `results.md` and live dependencies before choosing the name.
[Experiment lifecycle](../../rules/research.md#trigger-rule-88)

<a id="1-classify-each-folder-and-verify-dates-zero-guessing"></a>

## Choose the suffix from the study’s state

| State | Folder | When it applies |
|---|---|---|
| Proposed | `<descriptive_setup>` | Unnumbered proposals, including `DEFERRED — NOT RUN` and proposals in `experiments/ideas/`, carry neither date until work begins. |
| Started | `experiments/<NN>_<descriptive_setup>_start_<DDMonYYYY>` | Keep this name while running, paused, waiting for a declared phase or review, or serving a live dependency such as paper integration. |
| Archived | `experiments/archive/<NN>_<descriptive_setup>_start_<DDMonYYYY>_end_<DDMonYYYY>` | Move the folder and append the end date in one commit after `COMPLETE`, `DONE` or `STOPPED` with no pending phase. |

For live creation or closure, use today’s date in `America/Los_Angeles` unless a recorded
source pins another date. Write a two-digit day, a title-case English month abbreviation and
a four-digit year. For example, a one-day study takes `_start_09Nov2026_end_09Nov2026`, and
a two-day study `_start_10Nov2026_end_11Nov2026`. Inside the folder, keep prose and file
dates in `MM-DD-YYYY`. [Date formats](../../rules/responses.md#trigger-rule-53)

For an existing folder,
[trace its dates to the original study](references/historical-dates.md). An imported study
inherits its dates. A new analysis of cached data gets its own dates. If a new experimental
phase reopens an archived study, remove the end date while active and set a new one upon
completion.

<a id="2-pre-rename-safety-inventory"></a>

## Find who uses the old path

1. Inspect `git worktree list`, `git status -sb` and active processes (`ps aux`, `tmux ls`).
   Preserve other owners’ dirty worktrees. If one adds files under the old path, leave a
   one-line rebase note in `brando90/agent-sync`’s `coding/STATE.md`.
2. Inventory `FREEZE.json`, `SOURCE_MANIFEST.json`, `inference_freeze.json`,
   `construction_manifest.json`, `verification.json` and `provenance.json`. Keep every
   SHA-256-pinned file byte-identical. Move the enclosing folder so relative paths still
   work.
3. Search for each old basename with `git grep` in the repo and its consumers, including
   `~/agent-sync`, `~/veribench`, `~/cert-judge`, `~/judges-dont-need-psychometrics-or-corr`
   and `~/vb-priv-bmg`.

If local main has unpushed private commits, perform the public rename in a detached worktree
at `origin/main`. Remove the temporary worktree immediately after pushing and reconcile the
local checkout without publishing the private commits.
[Worktree cleanup](../../rules/maintenance.md#trigger-rule-19)

<a id="3-execute-rename-update-live-consumers-and-verify"></a>

## Move the folder and check its readers

Use `git mv <old_dir> <new_dir>`. In live files, match
`re.escape(old_basename) + r"(?!_start_)"` when appending a start date so a second pass
skips names already updated.

- **Paths and indexes.** Check both shared entry files (keep them identical),
  `.cursor/rules/*.mdc`, `.gitattributes`, `.gitignore`, continuous integration path globs,
  and the root, experiment and archive READMEs. Add a dated `Previous path → Current path`
  table in the archive index. Preserve backticked historical paths.
- **Code and papers.** Check project verifiers such as `scripts/check_project.py`,
  cross-experiment path resolvers (`phase0_transfer.py`, `run_exp17.py`, `run_exp18.py`,
  `costed_allocation.py`) and active experiment docs. Regenerate affected non-frozen outputs
  such as `costed_allocation.py --write` and `refresh_provenance_hashes.py --write`. Update
  paper provenance comments starting with `%` and `paper_latex/.../README.md`. Discard
  rebuild-only PDF metadata changes if rendered text is identical.
- **Historical records.** Preserve archived experiments’ README and results bodies, frozen
  manifests, raw ratings and source captures.

Run the project tests and paper build, verify every freeze-manifest hash, and resolve local
links in live `README.md` and `AGENTS.md` files. Check `git diff --cached -M --name-status`
for `R092`–`R100` renames and unexpected delete/add pairs. Inspect the staged diff for
secrets and require an empty `git diff --cached --check`. Push to `main` and sync live
pointers in sister repositories, including agent-sync’s `STATE.md`, `chats/BRIEF.md` and
`log.md`.
