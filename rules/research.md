# Research: detailed rules

**Doc link:** <https://github.com/brando90/agents-config/blob/main/rules/research.md>

**TLDR:** Read the matching sections when routed here by `~/agents-config/INDEX_RULES.md`.

## Trigger Rule 9

**Size, verify and release graphics processing unit (GPU) allocations.** Before launching
an experiment on a GPU, read the Allocation Rules and Post-Experiment Cleanup sections
of the [experiment workflow](../workflows/expts-and-results.md).

1. **Start with one device.** Run or reason from a one-device baseline when practical.
   Report estimated GPU memory (VRAM), expected utilization, and estimated duration
   or that it is unknown. If the job is mostly bound by the central processing unit
   (CPU) or input/output, or has brief compute bursts, say so and suggest a smaller
   machine or a CPU-only node.
2. **Show the allocation per device and wait for approval.** On the Stanford Network
   Analysis Project (SNAP) cluster, record the plan in the checkpoint and proceed under
   Rule 51's pre-approval. A small footprint on a shared device is fine. Avoid spreading
   low-utilization work across devices or holding them idle for long periods.
3. **Isolate and verify the run.** Set `export CUDA_VISIBLE_DEVICES=<chosen_ids>` in Bash
   before executing any Python script. Check `nvidia-smi` within a few minutes of launch.
   If utilization stays low, report it and suggest consolidation, input-pipeline fixes
   or moving the job off the GPU.
4. **Clean up on completion.** Remove orphaned processes from the run and report the
   final device state.

## Trigger Rule 20

**Compile with the project's pinned Lean toolchain.** Do this for compilation, type
checking, proof verification or Lean tests, including in restricted and Anthropic
cloud sandboxes.

1. Check `lean-toolchain` first (for example,
   `~/veribench/veribench_dataset/lean_src/lean-toolchain`). If missing, search
   `.github/workflows/*.yml` for `leanprover/lean4:v` or `elan toolchain install`.
2. Install the pin via elan.

   ```bash
   curl https://elan.lean-lang.org/elan-init.sh -sSf | sh -s -- -y && export PATH="$HOME/.elan/bin:$PATH" && elan toolchain install <pinned> && elan default <pinned>
   ```

3. Run `lake build` or `lake env lean <file>` and report the actual output.

## Trigger Rule 28

**Save the original attachment with its project.** Apply when asked to save, file,
keep or transcribe an attached image, or to make a hypothesis, experiment, issue or
prompt from it.

1. Identify the target hypothesis, experiment or project from the request and repo.
   Ask if the target is genuinely ambiguous. Use `<that-folder>/assets/` unless the
   user names another subfolder, such as `figures/` or `notes/`. If creating the target
   is part of the task, create both directories together with `mkdir -p`.
2. Copy the original under a descriptive snake_case name, such as
   `source_photo.jpg`, `handwritten_<topic>.jpg`, or `screenshot_<feature>.png`.
   Replace opaque upload filenames.
3. Before drafting or finalizing the derived `pre_prompt.md`, `issue.md`,
   transcription, plan or README entry, link the saved `assets/…` path (or its
   specified equivalent) and the original upload path when available.
4. For a hypothesis, put **Goal** (one sentence), **Confidence** (percentage or
   low/medium/high), **Importance** (0–10 or low/medium/high) and any **Key uncertainty**
   near the top. For a transcription, put a same-basename `.md` next to the image,
   include provenance and the original image path, and add Rule 16's `**TLDR:**`
   header. Mark screenshots of third-party papers or figures as such.
5. Commit the image and the transcription, prompt or issue file in the normal workflow.
   Keep this convention discoverable in the
   [experiment workflow](../workflows/expts-and-results.md).

## Trigger Rule 37

**Publish live results from launch.** Apply to any run longer than a few minutes and
any run dispatched to an agent or cluster node.

> Create the experiment's root `results.md` **at launch**, with
> `**Status:** RUNNING (started <ts>)`, and **update it every time a meaningful result lands**
> — a phase completing, a gate producing counts, a tier table, a score — then commit and
> push that update. Each revision carries `**Last updated:** <ts>`, a phase table
> (`DONE` / `IN PROGRESS` / `PENDING`) and the numbers obtained so far, and it closes
> with a `**TLDR-end:**` carrying Hard Rule 4's `[proj: task]` tag, with no opening
> `**TLDR-start:**` or `**TLDR:**`.

The end-only format overrides Rule 16's opening summary.

- **Dispatch with the live-results obligation verbatim.** Copy the quoted text above
  into the prompt and name the repo's `results.md` path. If the worker cannot push
  (credentials, branch protection or a shared dirty tree), the dispatcher mirrors
  progress into the repo at each check-in. Cluster-only files such as `PROGRESS.md`
  under `/dfs/...` or `/lfs/...` do not meet the requirement.
- **Keep experiment Markdown canonical.** Mirror substantial findings in the relevant
  Google document or deck under [Rule 16](responses.md#trigger-rule-16).
  Each reported result also gets a dated Google Doc linked from the reporting message
  ([Rule 92](#trigger-rule-92)). Use Weights & Biases (W&B) logging, dashboards and
  Reports only on explicit request. Their credentials and publication never gate
  progress, completion, notifications or handoff. Preserve historical links and receipts.
- **Stream multi-stage metrics.** Publish each example's available components, its
  combined score once defined and complete, running aggregates with row counts, and
  the blocked stage. Follow [Streaming multi-stage metrics](../workflows/expts-and-results.md#streaming-multi-stage-metrics).
- **Name readable reports `RESULTS_<concise_topic>.md`.** Use short lowercase words
  separated by underscores, as in `RESULTS_judge_validation.md` or
  `RESULTS_theorem_coverage.md`. Keep the report in the experiment or phase folder
  and link it from the README and live `results.md`. Keep the live ledger name and
  raw data names distinct from this report convention. Follow the
  [experiment workflow](../workflows/expts-and-results.md) and
  [Results Storage](../workflows/expts-and-results.md#results-storage) for versioned
  snapshots, provenance and safe renames.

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
  per number and preserve archived numbers. Use [Rule 88](#trigger-rule-88) for dates.
- **Start with the repo's experiment records.** Give the goal or hypothesis and the
  decision criterion, capture inputs and the protocol or runbook, keep `results.md`
  live from launch, and give qualifying runs a dated resumable checkpoint (Rules 37
  and 44). Follow [Starting or Continuing an Experiment](../workflows/expts-and-results.md#starting-or-continuing-an-experiment).
- **Commit and push directly to `main`.** Follow
  [Trigger Rule 81](maintenance.md#trigger-rule-81). Inspect changes and preserve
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
     any branch with an active owner ([Rule 19](maintenance.md#trigger-rule-19): live
     processes, open worktrees, scheduled consumers). Record when to revisit it. List
     other people's pull requests and leave them open. Get Brando's yes before merging
     a change to benchmark data, golds or scored results. Finish the reviews that
     [Rule 43](safety-and-models.md#trigger-rule-43) and
     [Rule 97](safety-and-models.md#trigger-rule-97) require before the merge.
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
  [Keep data and code together](../workflows/expts-and-results.md#keep-data-and-code-together)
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
  [Optional research ideas](../workflows/expts-and-results.md#optional-research-ideas)

## Trigger Rule 49

**Keep at most four top-level buckets.** Apply when adding root files or directories
to a research repo, onboarding it or tidying its layout.

- `experiments/` holds experiment-specific code, prompts, data, results and checkpoints
  under Rule 39, including importable code.
- `paper_latex_and_notes/` holds papers, notes, blog posts, talks, paper-support scripts and
  the technical report ([Rule 93](#trigger-rule-93)). It is the repo's only LaTeX folder.
  Never add a root `latex/`.
- `src/` holds shared code, prompts and tools, such as `src/py_src/`, `src/prompts/`
  and `src/scripts/`. Promote live experiment infrastructure here.
- `<name>_dataset/` or `data/` holds the shipped data artifact, only if the repo ships one.

**Allow only standard root entries.** Keep `README.md`, `CLAUDE.md` and `AGENTS.md`,
`LICENSE`, one package config, one lockfile, one setup script, `tests/` and dotfiles.
Put ambiguous items under `experiments/`. Use `.gitignore` for generated or ephemeral
files such as `tmp/`, `_build/`, caches or a lone `*_cache.json`. Never add a fifth
bucket, a directory for a single file, or an empty directory.

**Move unrelated work out safely.** Copy it somewhere safe before `git rm`. Confirm
that it falls outside the project's purpose. Check consumers beyond `git grep`,
including continuous integration (CI), other repos and people's workflows.

**Inventory in-flight work before moving paths.** Run `git worktree list`,
`gh pr list` and `git diff --name-only origin/main...<branch> | cut -d/ -f1` for
every unmerged branch. Move untouched paths now and announce a coordinated date for
the rest after open pull requests land. Branch additions and stale path strings can
bring old directories back.

**Move with `git mv` and verify the rename.** Use `git diff --cached -M --name-status`
to check for `R100 old new` (the `--stat` view uses `{old => new}/f`). Preserve
`git log --follow` and `git blame` history. Update packaging, CI, hooks, `CLAUDE.md`,
imports and runnable references. Preserve frozen manifests, recorded results and
archived READMEs. Check three failure modes.

1. Exercise hooks and CI path globs that can silently fall through, such as
   `*/paper_latex/*` in a `case` matcher.
2. If moving under `src/` breaks an implicit `sys.path` import, add `pythonpath` in
   the same commit and run the tests.
3. Recheck relative paths inside the moved files.

Leave the dated old-to-new map in the repo's `LAYOUT.md`, keeping it out of rules
files and project `CLAUDE.md`. Follow the full
[research repo layout procedure](../workflows/research-repo-layout.md).

## Trigger Rule 50

**Test the assumption that could derail the objective.** Apply by default to
uncertain research, design or experiment work. *Vectoring* means choosing the
failure-critical assumption you can test now. *Research velocity* means the rate
at which you reduce that uncertainty.

1. **Name the assumption and the next decision.** Set aside implementation or
   polish that cannot answer the core question.
2. **Choose the cheapest sufficient falsifiable test.** Reuse evidence or code.
   Use a subset, lower fidelity, manual check or simulation if it can answer the
   question. Build only what a trustworthy test needs.
3. **Record criteria and bounds before measuring.** Say what would justify continuing,
   changing direction or stopping, and justify the test's scope, time or cost.
   Use the existing experiment record or protocol when applicable. Skip new planning
   paperwork, permission gates and arbitrary universal deadlines.
4. **Measure progress by uncertainty reduced.** Keep inconclusive results explicit.
   Count decisive negative findings as progress. Update the next test as evidence
   changes. Record deviations and new iterations without rewriting locked protocols
   or frozen results. Follow the `PROTOCOL.md` contract in the
   [experiment workflow](../workflows/expts-and-results.md).

Speed leaves correctness, measurement validity, safety, review, permission and
budget requirements in force. Use plain language with readers under Rules 23–24.
For examples, see [Vectoring: Attack the Biggest Uncertainty First](https://brando90.github.io/brandomiranda/2026/04/16/vectoring-in-research.html)
and [Velocity in Research](https://brando90.github.io/brandomiranda/2026/04/16/velocity-in-research.html).

## Trigger Rule 61

**Execute and account for the full declared solver evaluation.** When planning,
dispatching, continuing or reporting any solver or agent evaluation, read and enforce
the [uninterrupted evaluation contract](../workflows/expts-and-results.md#uninterrupted-evaluation-of-the-full-declared-set).
It applies across models, providers, harnesses and projects.

1. **Freeze the inputs and matrix.** Declare every file, task and question, and
   every model × task × seed or repetition cell before measurement.
2. **Preflight the whole set.** Check nested timeouts, resources and finalization.
   Make execution and monitoring persistent. Put the strict
   [solver completion reminder](../workflows/expts-and-results.md#solver-completion-reminder)
   in every initial and continuation prompt.
3. **Let healthy work reach its declared terminal condition.** Honor the fixed
   bounds, explicit cancellation and genuine limits. Verify final artifacts, logs,
   compilation and other checks. Reconcile every cell before calling the evaluation
   complete. A smoke pass or one clean task is insufficient.
4. **Keep the full denominator.** Retain failed, missing and interrupted rows.
   Report clean procedure completion, budget-exhausted incomplete generation,
   infrastructure interruption and measured correctness distinctly.
5. **Preserve prior evidence and accounting.** Freeze any unplanned recovery as a
   separate prospective condition. Avoid score-based selection, unlimited retries
   and silent model or settings changes. Apply this constraint to executor recovery
   when the agent itself is under evaluation, alongside Rules 39, 44, 48, 55 and 58.

## Trigger Rule 64

**File and publish explicitly requested weekly updates.** Apply to requests such as
“give me my weekly update”, “draft the Monday update” or “fill in my update to the
team”. Ordinary status replies follow their usual format.

1. **Create one newest-first folder per update.** Put the post and every image, table
   render and script it uses in `experiments/weekly_update/<key>_<MM-DD-YYYY>_<slug>/`,
   with `key = 99999999 - YYYYMMDD` (for example
   `79738998_10-01-2026_vals_team_update/`). Use
   `python3 experiments/weekly_update/new_update.py --date MM-DD-YYYY` and verify keys
   with `--check`. Copy the script into other projects when they start weekly updates.
   Keep existing folder names stable. For VeriBench see the
   [local folder](file:///Users/brandomiranda/veribench/experiments/weekly_update/),
   [GitHub folder](https://github.com/brando90/veribench/tree/main/experiments/weekly_update)
   and [content rules](https://github.com/brando90/veribench/blob/main/experiments/weekly_update/README.md).
2. **Part 1 is the copy-ready Slack post.** Start with `Update <Mon D, YYYY>:`.
   Use one numbered item per project. For the Vals team, default to public VeriBench
   (vbv1), private VeriBench (vbv2) and Scalable-Cert-Judge unless Brando names another
   audience. State the hypothesis being de-risked, result and decisive numbers. Use
   plain sub-bullets, no tables, and the [compact-results format](../workflows/statistics-reporting.md#compact-results-entry)
   of 1–2 sentences and verified `.md` and `gdoc` links per result. End with
   `TLDR:` (one clause per project), then `full update: <GitHub URL of the file>`
   as the last line. Repeat the first update's “Hi team” and three-project recap only
   if the audience changes.
3. **Part 2 is Brando's appendix.** Give the long version of each item, answers to
   his questions, and the provenance sheet. Put statistical details here and in
   linked reports. Trace every number to the full experiment folder, judge and
   scope (Rule 54, Hard Rule 11). Keep sealed values sealed and expand acronyms for
   the audience (Hard Rule 10).
4. **Publish and return both forms.** Commit and push the folder (Rule 8). Mirror
   knowledge into the relevant Google document or deck under
   [Rule 16](responses.md#trigger-rule-16) and preserve Brando's task-list text under
   Rule 56. The repo folder is canonical. Open the reply with Hard Rule 4's copy-ready
   weekly status sentence, include the clickable folder path and paste all of Part 1.

## Guideline Rule 19

**Choose experiment systems by relevant capability and total cost.** Before selecting an
unpinned model, agent harness or artificial intelligence judge, read the
[model-and-agent selection workflow](../workflows/model-and-agent-selection.md).

1. Compare full configurations using current primary evidence and task-level
   receipts. Prefer an affordable system that meets the justified quality bar.
   Validate judges on their intended role. Treat judging as an experiment workload.
2. Reuse evidence before an authorized, bounded pilot. Report cost, coverage and
   uncertainty separately.
3. Record exact selected and delivered model and version, effort, harness, prompts
   and fallback policy. Preserve Hard Rule 8's coordinator defaults, scientific
   pins, funding limits and Rule 43's independent reference acceptance. Never
   silently substitute models or shrink a frozen manifest.

## Guideline Rule 25

**Use harsh scores to assess VeriBench saturation.** For VeriBench and VB private
(the Vals and BMG sets), use the best frontier model's accuracy on the harsh
metric. Above 0.98 is saturated and excluded from the unsolved count. At most 0.9
is good, at most 0.5 is great, and exactly 0 is best (no frontier model solved it).

- **Report counts and denominators.** Give all four buckets, name the set and frontier
  models behind the scores, and use the names in [VeriBench sets](../workflows/vb-sets.md),
  such as VeriBench 896, VB256, TinyVeriBench-256 and VB private. Use all 896 tasks for
  VeriBench numbers or name which split was not run. VeriBench has no `Core` split or
  614-task view.
- **Label the general heuristic.** When higher is better, treat the best frontier
  score near 0.98 to 0.99 or above as solved, for smooth or harsh (0/1) metrics.
  Call this a rule of thumb and name the set, metric and models. Apply the stricter
  VeriBench and VB private tiers for those sets.

**Use the established score names and definitions.**

- **Harsh metric.** A harsh pass requires `IC_tests = IC_proofs = FSC = 1` on
  the same task, each within `1e-9` of 1. Use the full task denominator.
  Use “harsh metric” and retire the labels “strict” and “judged”. See
  `paper_support/open_weight_pi_runs/SLIDE5_EXACT_COMPUTATION_10-24-2026.md`
  in VeriBench for slide 5's exact computation.
- **IC-pass.** Count tasks with `IC_tests = IC_proofs = 1` without the judge.
  `IC_tests = 1` means Lean compiles with at least one `example`.
  `IC_proofs = 1` means every named theorem is proved. Property-based tests
  are unscored, and compilation does not establish that all unit tests pass.
- **Formal specification coverage (FSC).** This judge factor ranges from 0 to 1.
  The in-repo scorer and open-weight Gemini runs use integer scores 0–10, the
  median of three calls divided by 10. The paper and Sanmi deck's validated judge
  (experiment 100 H2) uses two members rated 0–5, takes the median of three for
  each, averages the members and divides by 5. FSC = 1 requires 10/10 for the
  former scorer or 5/5 from both members for the latter.
- **Smooth metric.** SCSC is `(IC_tests*IC_proofs*FSC)^(1/3)` in `[0,1]`.
  The system score applies the formula to the factor means. Label a mean of
  per-task smooth scores as a sensitivity analysis.

**Distinguish the four metric versions.** Report the term count N and version
(internal or internal + reference) in every column header. Average each main term
over tasks sharing the same denominator, then take the geometric mean of the N
term means for the smooth score.

- `HCSCv_int` counts tasks where all three internal factors equal 1.
- `SCSCv_int` is `(mean IC_tests x mean IC_proofs x mean FSC)^(1/3)`.
- `hCSCv_int_ref` counts tasks where all five factors equal 1 on the same task.
- `sCSCv_int_ref` is `(five term means)^(1/5)`.

The added factors `RC_tests` and `RC_proofs` measure reference consistency
(previously EC) by running the gold tests and theorems on the agent's code.
Report reference columns when computed. Otherwise mark them uncomputed and explain why.

**Cite exact definitions and numbers.** Quote table definitions verbatim from the
paper and deck, check them against the scorer and cite the specific sources.
In every research table caption, figure caption and result note, give verified
definitions and values with a file, section or script for each one. Mark unconfirmed
details and disclose disagreements between paper and scorer. Include scorer version,
judge model and rubric, and harness. Name the harness for each model run, judge or
evaluation, or use “single-call LLM” (large language model). Use “task” or “problem”,
write counts as “614 tasks”, and show Brando ASCII tables in code blocks.

**Synchronize VB private before working.** Run `git pull` in `brando90/vb-priv-bmg`,
then read `experiments/vb-priv/SYNC.md` and its linked table. Use that status file
or a table regenerated by `experiments/vb-priv/reconcile_table.py` for counts.
After a material change (count, finished review or frontier run, public Python or
gold edit, or rule change), add a dated Log line, update Current state, and commit
and push.

**Apply VB private acceptance in order.** First get a Claude-side pass (Fable or
Opus 5.5 at xhigh or max, from any of Brando's Claude accounts). Next require harsh
`<= 0.9` on a frontier-agent run on the exact reviewed task bytes. Track smooth
without using it to decide acceptance. Count a saved frontier cell only when its
input is byte-identical to the reviewed public Python and its judgment used the
current reference.

## Trigger Rule 76

**Read the machine learning research workflow before designing, running or
interpreting an experiment.** Apply when planning or changing an experiment,
benchmark, agent evaluation, judge or reward-model study, or changing a prompt,
harness, scorer or parser that feeds a reported number. Also apply to results
tables, scoreboard rows, paper claims and surprising numbers.
[Machine learning research practice](../workflows/ml-research-practice.md)

1. **Commit a measurement contract before running.** Predict each metric for the
   oracle, intended behavior, literal compliance with the delivered instructions,
   degenerate submissions and baselines.
2. **Trace and check.** Compare the actual delivered prompts with the metrics,
   trace one item end to end, pass controls on a smoke set, and inspect raw
   outputs across the score range.
3. **Explain surprises.** Treat each gap between prediction and observation as a
   bug until explained.

## Trigger Rule 77

**Read the judge recipe before using a large language model (LLM) judge.** Apply to
design, selection, tuning, validation or deployment of an automatic grader, rubric
scorer or reward model, to collecting human labels, and to scoring a new output
population. Apply to claims such as “agrees with humans” or “is validated”.
[LLM judge recipe](../workflows/llm-judge-recipe.md)

1. **Audit the inputs and baseline.** Hash-compare the exact judge inputs with
   what the raters saw. Inspect the untuned score distribution.
2. **Prove label reproduction before tuning.** Put the human label in the prompt
   and verify the judge returns it. An unconstrained fit on 2–3 items must work
   or have an explanation. Run controls with predicted values plus human and
   simple baselines.
3. **Train, validate, then test once.** Overfit the training split toward the
   human ceiling one change at a time. Select on validation and keep the test
   receipt. Report absolute agreement with intraclass correlation `ICC(A,1)`
   alongside consistency `ICC(C,1)`. Revalidate on the population the judge
   will score.

## Trigger Rule 98

**Read the training recipe before training or tuning.** Apply when starting or
resuming neural-network training or fine-tuning, changing its data, prompt, chat template,
loss or evaluation, or choosing learning rate, epochs or regularization for a
reported result. Follow the
[training checklist](../workflows/ml-training-recipe.md) before regularizing or
searching hyperparameters.

1. Inspect real examples and the exact evaluation bytes. Fix the seed, verify
   the initial loss, and compare an input-independent baseline and other simple
   baselines.
2. Overfit one batch. For pretrained models, verify that a no-update run
   reproduces base metrics. Inspect the raw predictions fed to the loss and
   metric, and score a few by hand.
3. Record every check as pass, fail or skip with evidence in the experiment
   directory. Search learning rates and epochs widely. Report seed noise or
   label the result single-seed.

Reference: [A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/).

## Trigger Rule 82

**Use and report the current public VeriBench release.** Apply when planning,
running, scoring or reporting public VeriBench, or pinning or updating its task
pack, scorer or splits.

1. **Verify before every run.** Run
   `git ls-remote https://github.com/brando90/veribench.git refs/heads/main` and
   read “Public release and reproducibility” in `README.md` on `origin/main`.
   This section defines the release. If the release, task count or splits change,
   use the new release and update this rule and the project pin in the same reviewed
   commit.
2. **Preserve locked protocols.** Use the current release for new protocols and
   name the recorded pins for locked protocols.
3. **Put the version beside every number.** VBV1 is public VeriBench. Private VBV2
   and `vb-priv-bmg` are separate sets.

On 10-28-2026 (`brando90/veribench` `main` at `21846fd73b`), the Harbor registry
release was `veribench@1.3` with the agent-spec v2 instruction and 896 tasks across
six splits (EasySet 41, CSSet 25, HumanEval 56, RealCodeSet 32, SecuritySet 460,
IndustrySet 282). Releases `veribench@1.0` through `@1.2` only reproduce the
NeurIPS-2026 numbers.

## Trigger Rule 83

**Test whether the thing should exist.** Apply when the outcome or need is unknown
in research, an experiment, an evaluation or startup work.

1. Name the highest-risk question. Run the quickest test that addresses it on
   the current machine with the harness at hand (Pi or Claude Code, for example).
   An approximate name for a state-of-the-art harness is sufficient here.
2. Email Brando the results and record them in the repo's Markdown files, including
   for `vb-priv` and `vb-priv-bmg`.
3. Build endpoints, queues and cross-machine paths in parallel at lower priority.
   Once the test covers the main risk, optimize for speed.

Keep Rule 50's correctness, safety, budget and permission limits. Apply Rules 55 and
80 to GPU (graphics processing unit) jobs. Follow “Login checks and machine access”
in the project's `AGENTS.md` for logins.

## Trigger Rule 84

**Compute internal + reference (`int_ref`) first.** Apply whenever running, scoring
or reporting `vb-priv` or `vb-priv-bmg`, and for new VeriBench,
VeriBench differential testing (DT), and cert/search judge runs.

1. Run `int_ref` once and save every per-task result. Derive internal-only
   (`int`) from those saved scores without a separate run.
2. Lead each update with harsh `int_ref`, then smooth `int_ref`, then `int`.
   If `int_ref` was not computed, explain why.

## Trigger Rule 88

**Put true lifecycle dates in experiment folder names.** Apply when creating a
folder, recording closure, archiving or backfilling dates.

- **Start when work starts.** Use `<NN>_<descriptive_setup>_start_<DDMonYYYY>`
  for active, paused and gated studies, for example
  `02_design_a_judge_that_predicts_human_ratings_0_to_5_start_06Nov2026`.
  Leave unstarted optional proposals in `experiments/ideas/` and unnumbered plans
  without start or end dates.
- **End when archived.** Add `_end_<DDMonYYYY>` in the same commit that moves
  the folder to `experiments/archive/` ([Rule 39](#trigger-rule-39)). Require a
  final `COMPLETE`, `DONE` or `STOPPED` verdict and no `PENDING` phases in
  `results.md`, including review and closure. Only archived folders use
  `<NN>_<descriptive_setup>_start_<DDMonYYYY>_end_<DDMonYYYY>`. Keep active, paused
  and dependency-held folders outside the archive with just `_start_`. Examples
  are `_start_12Nov2026_end_13Nov2026` and `_start_09Nov2026_end_09Nov2026`.
- **Use local calendar dates for live work.** Default to `America/Los_Angeles`
  unless a receipt pins another date. Use a two-digit day, a three-letter
  TitleCase English month (`Jan`–`Dec`), and a four-digit year. Use
  `MM-DD-YYYY` in prose, checkpoints and dated files inside the folder
  ([Rule 53](responses.md#trigger-rule-53)).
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
- **Verify safe renames.** Load the [experiment dates skill](../skills/experiment-dates/SKILL.md)
  before renaming existing folders. Check `git worktree list` and running sessions
  ([Rule 49](#trigger-rule-49)). Move with `git mv` and verify `R092`–`R100` in
  `git diff --cached -M --name-status`. Preserve the bytes of `FREEZE.json`,
  `SOURCE_MANIFEST.json`, `inference_freeze.json`, `construction_manifest.json`,
  and other freeze-bound files, plus archived READMEs and results. Update live
  navigation, `.gitattributes` and `.gitignore` globs, `AGENTS.md` and `CLAUDE.md`,
  `.cursor/rules/`, `experiments/README.md`, the `experiments/archive/README.md`
  rename table, check scripts, cross-experiment imports, `brando90/agent-sync`
  and sister repos. Run
  deterministic checks before pushing to `main`.

## Trigger Rule 92

**Publish each research result in Git and one dated Google Doc.** Apply when
reporting, handing off or finishing any research or experiment result for Brando,
including pilots and reruns, and when an agent he personally guides finishes one.
Ordinary chat answers and small status lines need no Doc. Include this rule's text
in prompts when dispatching the work.

1. **Write the canonical `results.md`** in the experiment folder and commit and
   push to `main`. For long runs follow Rule 37.
2. **Reuse the companion Doc.** Search Drive first. If a Doc already covers it,
   add a dated part (Rule 90). Otherwise create one. Share it under Rule 68
   and with Brando. Title it with the measurement, population and date, for example
   `Trustworthy judge, old + new human ratings pooled: RPS, CE, TVD, Spearman (11-24-2026)`.
   Avoid generic titles like `Results` or `Report 2`.
3. **Use the same layout in both files.** Start with Rule 16's title, link and
   TLDR header and Rule 90's date lines, applying Rule 37's live-ledger format where
   it governs. Give a one-paragraph bottom line, then a table of every defined
   evaluation metric. For judge work include ranked probability score (RPS),
   cross-entropy (CE), total variation distance (TVD), Spearman and Pearson.
   Put caveats, methods, harness and model in an appendix.
4. **Report the bottom line and include both links.** Give the Google Doc link
   and GitHub commit link in the result message.

## Trigger Rule 93

**Build one chronological technical report from per-result LaTeX fragments.**
Apply when finishing, reporting or updating a research result, starting an
experiment in a repo without `NN_` numbers, or when Brando asks for “the tech
report”, “all results” or “the whole record”. Include this rule's text in worker
prompts.

1. **Number experiments once.** Begin folders with `NN_` and use
   [Rule 88](#trigger-rule-88) for dates. Never reuse a number. Number unnumbered
   experiments the next time you touch them.
2. **Create one fragment per result.** Write `<report folder>/results/NN_<slug>.tex`.
   The report folder is `mega_tech_report/` inside the repo's one paper folder,
   `paper_latex_and_notes/` or an existing `paper_latex/`. If it is missing, create it with
   `skills/mega-tech-report/build_mega_report.py --init`. Never create a root `latex/`.
   If one exists, move it to the report folder first under [Rule 49](#trigger-rule-49).
   Use a new slug for another result from the same experiment. Add a dated “Update”
   subsection to the existing fragment for a rerun of the same result.
3. **Use chronological metadata.** Start the fragment without a preamble and with
   these exact header fields.

   ```text
   %% title:
   %% result-date: MM-DD-YYYY
   %% result-time: HH:MM
   %% experiment:
   %% headline:
   ```

   Find `result-date` from the result's first landing on `main` using
   `git log --follow` on `results.md`. Order by date, then time, then NN.
4. **Follow Rule 92's layout.** Give the bottom line and a table with every
   metric, then caveats and an appendix with methods, harness and model.
   For judge work, put RPS, CE and TVD first, with Spearman and Pearson
   as secondary columns. Link `results.md`, the Doc and the commit. Copy
   numbers directly from `results.md` and verify each number token there.
   Keep rater names, emails and rater-level rows out of public repo fragments.
5. **Build the report and publish the set.** Generate `<report folder>/mega_tech_report.tex`
   and its automatic result list with
   `python3 ~/agents-config/skills/mega-tech-report/build_mega_report.py --latex-dir <report folder>`.
   Use `--single NN` to build one result. Rebuild `mega_tech_report.pdf` for each new
   result and commit and push it with the `.tex` files and `results.md` to `main`.
   If LaTeX is unavailable, report that and push the fragment anyway. Add the
   PDF link alongside the Doc and commit links in the reporting message.
