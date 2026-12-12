# Experiment folders and leftovers on main

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/expt-folders/references/experiment-folders.md>

**TLDR:** Full rule text for the `expt-folders` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 39

**Give experiments one setup-named home.** Apply when starting, continuing, finishing
or renaming an experiment in any repo.

- **Allocate or reuse a number.** Continue matching work in its canonical home. For
  a distinct authorized core experiment, check active, archived and reserved work,
  branches and owners before allocating a free number directly under `experiments/`.
  Add a project index row. Routine edits, short lookups and research discussions
  need no experiment folder.
- **Name the setup and split.** Describe what is searched or measured and on which
  split, for example `76_judge_config_search_train_val_test_start_12Nov2026`.
  Honor exact user-specified numbers, names, labels and pause-marker order.
  For an assigned label such as `E1` or `S1`, use
  `<NN>_<LABEL>_<descriptive_setup>` and define it in the index. When Brando asks
  for a pause marker without specifying the order, use
  `<NN>_<LABEL>_PAUSED_<descriptive_setup>`. Use only assigned labels. Keep one root
  per number and preserve archived numbers. Use [Rule 88](../../experiment-dates/references/lifecycle.md#trigger-rule-88) for dates.
- **Start with the repo's experiment records.** Give the goal or hypothesis and the
  decision criterion, capture inputs and the protocol or runbook, keep `results.md`
  live from launch, and give qualifying runs a dated resumable checkpoint (Rules 37
  and 44). Follow [Starting or Continuing an Experiment](../../expt-results/references/expts-and-results.md#starting-or-continuing-an-experiment).
- **Commit and push directly to `main`.** Follow
  [Trigger Rule 81](../../repo-publish/references/publish-to-main.md#trigger-rule-81). Inspect changes and preserve
  concurrent work: `git pull --rebase` before pushing, never force-push, and never
  clobber in-flight edits. Each piece of work lives in `experiments/<name>/`
  on `main`, never in a long-lived branch. Use
  `experiments/NN_<setup_name>_start_<DDMonYYYY>/` as the canonical record of
  design, code, results, figures and proofs. Do not create branches, including
  Codex or Cursor session branches, or pull requests for that work, and use
  numbered experiments in place of GitHub issues. Shared files such as
  `README.md`, `AGENTS.md`, `CLAUDE.md` and the manuscript stay where they
  belong. Put this convention in both `CLAUDE.md` and `AGENTS.md` of every repo.
- **Land leftover branches and pull requests, and keep every tag.** When you find a
  branch or open pull request that is not on `main` in any Brando repo, land it under
  this rule and list what you found and did in your report.
  1. Check before you touch it. Leave shared, release and integration branches, and
     any branch with an active owner ([Rule 19](../../repo-leftovers/references/leftovers.md#trigger-rule-19): live
     processes, open worktrees, scheduled consumers). Record when to revisit it. List
     other people's pull requests and leave them open. Get Brando's yes before merging
     a change to benchmark data, golds or scored results. Finish the reviews that
     [Rule 43](../../qa-tiers/references/qa-tiers.md#trigger-rule-43) and
     [Rule 97](../../mega-qa/references/four-reviewer-gate.md#trigger-rule-97) require before the merge.
  2. Merge it into `main` with a merge commit that names the branch and its tip SHA.
     Land a chain of branches as its tip only. If two experiment numbers collide,
     keep the number already on `main`, move the incoming folder to the next free
     number, and update live internal references. Preserve recorded outputs.
  3. Run the repo's own checks and compare the merge with the branch tip, so every
     intended change survived.
  4. Update before pushing with `git fetch` and a merge of `origin/main`, because
     `git pull --rebase` flattens your merge commit. Never force-push.
  5. Merge Brando's and his agents' pull requests when checks pass. Close a pull
     request already on `main` with one sentence naming the merge commit.
  6. Delete a branch only after one proof against a freshly fetched `origin/main`:
     - its tip is an ancestor (`git merge-base --is-ancestor <tip> origin/main`);
     - it is the head of a pull request merged into the default branch:
       `gh api repos/<owner>/<repo>/pulls/<N>` shows `merged`, `base.ref` the default
       branch and a `head.sha` equal to the tip, `git ls-remote origin refs/pull/<N>/head`
       returns that SHA, and `merge_commit_sha` is an ancestor of `origin/main`;
     - `git cherry origin/main <tip>` prints only `-`, and you keep a verified
       `git bundle` of the branch-only commits with the note, because the equivalent
       commits are not the original objects.

     An empty diff or identical files are not proof, because they lose the branch's own
     commits. Record the repo, branch, tip SHA, proof command and output in a dated note
     and push it. Delete only if the remote tip still equals that SHA. A branch you
     cannot prove stays.
  7. Never delete, move or re-point a tag without Brando's yes. List each tag, the
     commit it preserves and your recommendation.
- **Keep data and code together.** Put experiment-specific source snapshots, raw and
  derived data, candidate datasets, code, prompts, configurations, manifests, logs,
  results and documents in the experiment, using subfolders or version folders.
  Importability alone does not justify moving code to root `src/` or `scripts/`,
  putting a generated dataset under root `data/`, or using a separate checkout.
  For example, the VeriSoftBench to VeriBench V2 construction belongs under
  `experiments/91_lean_to_python_hopefully_unsaturated_vb/`. Promote only code shared
  by multiple experiments or production, or intentionally released datasets. Use the
  established project home and link it from the README without duplicating it.
- **Document external storage.** For size, remote execution, licensing or access
  exceptions, keep a manifest with the exact location, reason, version or hash where
  practical, and retrieval command. Prefer the same experiment-relative layout on
  the host. Keep private data ignored and credentials in their existing secret store.
  Honor user moves and canonical homes. Coordinate concurrent owners, update live
  path consumers and verify content. Preserve frozen evidence, recorded paths and
  running private checkouts.
  [Keep data and code together](../../expt-results/references/expts-and-results.md#keep-data-and-code-together)
- **Commit per-item results tables.** Include every table an analysis or reported
  number reads, including per-task, system or cell scores, pass/fail checks and costs
  from cluster runs. Only bulky raw outputs (generated files, logs, trajectories,
  checkpoints) may stay external via the manifest. Withhold only rows made private
  by binding rules (blinded items, sealed values, secrets). Commit the remaining rows
  and say which were withheld, why, until when and where they live. Make committed
  numbers reproducible without cluster access.
- **Archive when the final verdict is recorded.** In the same commit that records
  `COMPLETE`, `DONE` or `STOPPED` in `results.md` or the checkpoint, move the folder
  to `experiments/archive/` and add a one-sentence outcome in
  `experiments/archive/README.md`. Keep it active if its README names a live
  dependency. Before moving it, search for the path
  in `py_src/`, `scripts/`, `src/`, tests, continuous integration and the paper.
  Promote live infrastructure to a first-class home under Rule 49. Leave experiment
  rename history in the archive index only. Keep old paths out of rules and project
  `CLAUDE.md` so stale-path checks stay useful.
- **Track optional ideas separately.** For uncertain priority or paper inclusion,
  use `experiments/ideas/<descriptive_setup>/` and index it in
  `experiments/ideas/README.md`. Honor exact paths and identifiers such as
  `IDEA_00`. Track execution (`DEFERRED — NOT RUN`,
  `PLANNED`, `RUNNING`, `BLOCKED`, `DONE`) separately from inclusion (`UNDECIDED`,
  `INCLUDE`, `OMIT`). A deferred proposal needs a short README with the hypothesis,
  motivation and source links, priority and reason, key uncertainty, minimal
  comparison and revisit condition. Recording an idea leaves it unrun. An explicit
  request to run it authorizes work in its existing home, with the ordinary
  experiment, live-results, checkpoint, review, resource, dispatch and publication
  rules. Check for overlapping workstreams. Coordinate any promotion, preserve
  provenance, update indexes and live links, and leave running private checkouts in
  place. Keep completed optional work while inclusion remains a live decision,
  then follow the project archive convention.
  [Optional research ideas](../../expt-results/references/expts-and-results.md#optional-research-ideas)
