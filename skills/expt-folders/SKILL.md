---
name: expt-folders
description: Use when starting, continuing, finishing or renaming an experiment, laying out a research repo, or finding an experiment on a leftover branch.
---

# Give each experiment one setup-named home on main

1. **Before starting or continuing an experiment,** continue matching work in its canonical home. For a distinct authorized core experiment, check active, archived and reserved work, branches and owners, then take a free number under `experiments/` and add a project index row. Routine edits and lookups need no folder.
2. **When naming it,** use `experiments/NN_<setup_name>_start_<DDMonYYYY>/`, saying what is searched or measured and on which split. Honor the user's exact numbers, names, labels and pause-marker order. An assigned label is `<NN>_<LABEL>_<descriptive_setup>` (define it in the index); a pause marker is `<NN>_<LABEL>_PAUSED_<descriptive_setup>`. Use only assigned labels, one root per number, and keep archived numbers. Dates: skill `experiment-dates`.
3. **At launch,** record the goal or hypothesis, the decision criterion, the inputs and the protocol or runbook. Keep `results.md` live (skill `expt-results`) and give qualifying runs a dated resumable checkpoint (Rule 44, skill `worker-recovery`). See [Starting or Continuing an Experiment](../expt-results/references/expts-and-results.md#starting-or-continuing-an-experiment).
4. **Before pushing,** follow skill `repo-publish`: `git pull --rebase`, never force-push or clobber in-flight edits. Work lives in its folder on `main`: no branches (Codex and Cursor session branches too), no pull requests, and numbered experiments replace GitHub issues. Shared files (`README.md`, `AGENTS.md`, `CLAUDE.md`, the manuscript) stay put. State this convention in both `CLAUDE.md` and `AGENTS.md` of every repo.
5. **Keep the folder self-contained,** data and code included. Promote only code shared by several experiments or production, or intentionally released datasets. Commit every per-item results table a reported number reads; only bulky raw outputs may stay external, in a manifest. Name withheld rows (binding rules only), why, until when and where they live.
6. **In the commit that records `COMPLETE`, `DONE` or `STOPPED`,** move the folder to `experiments/archive/` with a one-sentence outcome in `experiments/archive/README.md`, unless its README names a live dependency. First search its path in `py_src/`, `scripts/`, `src/`, tests, CI and the paper, and promote live infrastructure.
7. **For an optional idea,** use `experiments/ideas/<descriptive_setup>/`, indexed in `experiments/ideas/README.md`. Track execution (`DEFERRED — NOT RUN`, `PLANNED`, `RUNNING`, `BLOCKED`, `DONE`) apart from inclusion (`UNDECIDED`, `INCLUDE`, `OMIT`).

Manifest, README and promotion details: [Trigger Rule 39](references/experiment-folders.md#trigger-rule-39).

## When you find a branch or pull request not on main, in any of the user's repos

1. **Check first.** Leave shared, release and integration branches and any with an active owner (skill `repo-leftovers`, Rule 19), and record when to revisit. Leave other people's pull requests open. Get the user's yes before merging benchmark data, golds or scored results. Finish the reviews of Rules 43 and 97 (skills `qa-tiers`, `mega-qa`).
2. **Merge into `main`** with a merge commit naming the branch and tip SHA; a chain lands as its tip only. On an experiment-number collision keep the number on `main`, move the incoming folder to the next free one and update live references.
3. **Run the repo's checks,** compare the merge with the tip, then update with `git fetch` and a merge of `origin/main` (`git pull --rebase` flattens your merge commit). Merge the user's and their agents' pull requests when checks pass; close one already on `main` with a sentence naming the merge commit.
4. **Delete a branch only after one proof** against a freshly fetched `origin/main`: its tip is an ancestor (`git merge-base --is-ancestor <tip> origin/main`); it heads a merged pull request (checks in the reference); or `git cherry origin/main <tip>` prints only `-` and you keep a verified `git bundle` of its commits. An empty diff or identical files prove nothing. Push a dated note with repo, branch, tip SHA, proof command and output, and delete only if the remote tip still equals that SHA. A branch you cannot prove stays.
5. **Never delete, move or re-point a tag** without the user's yes; list each tag, the commit it preserves and your recommendation.

## When adding root entries to a research repo or tidying its layout

1. **Allow at most four top-level buckets:** `experiments/`, `paper_latex_and_notes/` (the only LaTeX folder; no root `latex/`), `src/` and, if the repo ships data, `<name>_dataset/` or `data/`. Other root entries: `README.md`, `CLAUDE.md`, `AGENTS.md`, `LICENSE`, one package config, one lockfile, one setup script, `tests/`, dotfiles. Ambiguous items go under `experiments/`, generated ones in `.gitignore`; add no fifth bucket, single-file directory or empty directory.
2. **Before moving paths,** run `git worktree list`, `gh pr list` and `git diff --name-only origin/main...<branch> | cut -d/ -f1` for each unmerged branch. Move untouched paths now and announce a date for the rest.
3. **Move with `git mv`,** check that `git diff --cached -M --name-status` shows `R100 old new`, update packaging, CI, hooks, imports and `CLAUDE.md`, and record the dated old-to-new map in `LAYOUT.md`. Safe removal and three failure checks: [Trigger Rule 49](references/repo-layout.md#trigger-rule-49) and the [layout procedure](references/research-repo-layout.md).

## Rules of engagement

- **Authorized:** pushing to `main`; merging leftover branches and pull requests; deleting a branch after its proof; archiving finished experiments.
- **Ask only when:** merging benchmark data, golds or scored-result changes; deleting, moving or re-pointing a tag.
- **Ends when:** each leftover is merged and proven or left with a revisit date, each tag is listed with a recommendation, and the report lists what you found and did.

**Rule aliases:** [Trigger Rule 39](references/experiment-folders.md#trigger-rule-39), [Trigger Rule 49](references/repo-layout.md#trigger-rule-49)
