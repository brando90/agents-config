# Experiment lifecycle dates

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/experiment-dates/references/lifecycle.md>

**TLDR:** Full rule text for the `experiment-dates` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 88

**Put true lifecycle dates in experiment folder names.** Apply when creating a
folder, recording closure, archiving or backfilling dates.

- **Start when work starts.** Use `<NN>_<descriptive_setup>_start_<DDMonYYYY>`
  for active, paused and gated studies, for example
  `02_design_a_judge_that_predicts_human_ratings_0_to_5_start_06Nov2026`.
  Leave unstarted optional proposals in `experiments/ideas/` and unnumbered plans
  without start or end dates.
- **End when archived.** Add `_end_<DDMonYYYY>` in the same commit that moves
  the folder to `experiments/archive/` ([Rule 39](../../expt-folders/references/experiment-folders.md#trigger-rule-39)). Require a
  final `COMPLETE`, `DONE` or `STOPPED` verdict and no `PENDING` phases in
  `results.md`, including review and closure. Only archived folders use
  `<NN>_<descriptive_setup>_start_<DDMonYYYY>_end_<DDMonYYYY>`. Keep active, paused
  and dependency-held folders outside the archive with just `_start_`. Examples
  are `_start_12Nov2026_end_13Nov2026` and `_start_09Nov2026_end_09Nov2026`.
- **Use local calendar dates for live work.** Default to `America/Los_Angeles`
  unless a receipt pins another date. Use a two-digit day, a three-letter
  TitleCase English month (`Jan`–`Dec`), and a four-digit year. Use
  `MM-DD-YYYY` in prose, checkpoints and dated files inside the folder
  ([Rule 53](../../doc-conventions/references/documents.md#trigger-rule-53)).
- **Trace backfills to the original upstream repo.** Use `SOURCE_MANIFEST.json`,
  `MIGRATION.json`, `SOURCE_INDEX.md`, `provenance.json` and `git log`. Inherit
  genuine upstream dates for an imported study. Use a new study's own dates if it
  analyzes older frozen data. Exclude split, import and consolidation dates when
  naming migrated studies. Say `unknown` when dates are unverifiable.
- **Keep end dates tied to run and report completion.** Clerical moves,
  byte-copied memos and zero-call post-hoc bootstrap supplements at import keep
  the recorded date. Change it only when a new experimental phase reopens the
  study. Remove `_end_` while active and stamp its new completion when archiving.
- **Use Git history for exact dates.** Run `git log --follow -- <folder>` in the
  project and in the original upstream repo for imports. Say in the experiment
  index that Git history is authoritative and list the commit evidence for each
  backfill.
- **Verify safe renames.** Load the [experiment dates skill](../SKILL.md)
  before renaming existing folders. Check `git worktree list` and running sessions
  ([Rule 49](../../expt-folders/references/repo-layout.md#trigger-rule-49)). Move with `git mv` and verify `R092`–`R100` in
  `git diff --cached -M --name-status`. Preserve the bytes of `FREEZE.json`,
  `SOURCE_MANIFEST.json`, `inference_freeze.json`, `construction_manifest.json`,
  and other freeze-bound files, plus archived READMEs and results. Update live
  navigation, `.gitattributes` and `.gitignore` globs, `AGENTS.md` and `CLAUDE.md`,
  `.cursor/rules/`, `experiments/README.md`, the `experiments/archive/README.md`
  rename table, check scripts, cross-experiment imports, `brando90/agent-sync`
  and sister repos. Run
  deterministic checks before pushing to `main`.
