# Recover a historical experiment’s dates

For a backfill, inventory `experiments/`, `experiments/archive/` and, when present,
`experiments/ideas/`. The folder name records day-level dates. Git history is the authority
for exact times or doubtful labels.

## Trace an import to the study it came from

Read `SOURCE_MANIFEST.json`, `MIGRATION.json`, `SOURCE_INDEX.md` and `provenance.json` where
present. Use `git log --follow -- <folder>` in both the current repository and its original
source. Common source repositories are `~/veribench`, `~/cert-judge`,
`~/judges-dont-need-psychometrics-or-corr` and `~/vb-priv-bmg`.

For example, `trustworthy-theorem-judges` split from `veribench` in November 2026. Dating
every import to that split would erase several months of work:

| Imported folder | Evidence in the source repository |
|---|---|
| `01_` | Started `03May2026` and ended `29Sep2026` in `veribench`. |
| `09_` | Started `28Sep2026` in `veribench` experiment 102’s `human_round/`. |
| `15_` | Started `04Nov2026` in `veribench`. |

## Identify what actually began or ended

An imported experiment or collection inherits the dates of the upstream study. A new
question about an older frozen dataset, such as a retrospective prover-outcome or rubric
audit, takes the dates of that new experiment.

The end date records when execution **and** the final report finished. A clerical move,
byte-copied archival memo or zero-call post-hoc bootstrap supplement at import leaves that
date intact. Reopening the study for another experimental phase changes it.

In `experiments/README.md`, add a **Folder dates** section explaining the day-level
convention. List each folder’s start and end evidence with the commit hash and date. If a
date cannot be established after checking both histories and the artifacts, report `unknown`
and say where you looked.
