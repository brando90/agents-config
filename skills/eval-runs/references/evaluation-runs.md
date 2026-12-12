# Evaluation runs

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/eval-runs/references/evaluation-runs.md>

**TLDR:** Full rule text for the `eval-runs` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 61

**Execute and account for the full declared solver evaluation.** When planning,
dispatching, continuing or reporting any solver or agent evaluation, read and enforce
the [uninterrupted evaluation contract](../../expt-results/references/expts-and-results.md#uninterrupted-evaluation-of-the-full-declared-set).
It applies across models, providers, harnesses and projects.

1. **Freeze the inputs and matrix.** Declare every file, task and question, and
   every model × task × seed or repetition cell before measurement.
2. **Preflight the whole set.** Check nested timeouts, resources and finalization.
   Make execution and monitoring persistent. Put the strict
   [solver completion reminder](../../expt-results/references/expts-and-results.md#solver-completion-reminder)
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

## Trigger Rule 72

**Run one large Vals-paid experiment at a time across projects.** Apply
before starting, resuming or retrying any Valkyrie run or Vals-paid model
job in any repo.

1. **Justify the run before designing or launching it.** In the protocol or
   checkpoint, write the question and decision it changes, why existing
   data or zero-call analysis is insufficient, and the smallest adequate
   design chosen before freezing the manifest. Use a pilot, tiny benchmark
   where available or top systems first. Spend Vals credits only on final
   runs for a paper that is ready or on the hardest, highest-risk open
   question. For the latter, start with the cheapest informative pilot
   (top one or two systems or a validated task subset) and scale only if
   the answer warrants it. Say what a large launch teaches beyond the
   pilot. Do not start paid runs on your own to fill a matrix or repeat a
   finished measurement, including an already saturated benchmark.
   Above the project threshold (VeriBench: $1,000 or 1,000 tasks per run),
   get Brando's explicit OK in chat. Stay well inside Vals's hard $10k
   limit with dashboard visibility. Temporary spend pauses and other
   Vals budgets also apply.
2. **Record cost for a large run.** Estimate in the protocol or checkpoint
   from the latest per-task costs (VeriBench's spend audits). Record actual
   charges afterward.
3. **Use the gate.** Every `valk`/`valkyrie` launch on SNAP or Brando's Mac
   passes VeriBench's
   `experiments/71_E2_valkyrie_harbor_vals_ai_eval_code/scripts/valk_legacy_compat.py`.
   It reads the live run list across all hosts and projects on the account
   and groups unfinished tasks by experiment. It refuses a large launch
   with exit 75 while too many other experiments are running:
   - **Large launch:** proposed plus same-experiment unfinished tasks
     exceed `LARGE_RUN_TASKS` (50). Runs naming no tasks, resumes and retries
     always count as large. Launches within the 50-task limit are unblocked
     when they do not otherwise qualify as large.
   - **Running experiment:** at least `OVERLAP_BUSY_TASKS` (25) unfinished
     tasks. `MAX_OTHER_EXPERIMENTS` (0) is the number allowed alongside.
   - **Settings:** `~/.config/valkyrie-hosted/` on Mac and
     `/dfs/scratch0/brando9/.config/valkyrie-hosted/` on SNAP.
4. **Queue on refusal.** Watch `valk run list --status in_progress` and
   launch after the other experiment finishes. Sequence complete experiments
   without shrinking the manifest, sampling tasks or dropping models.
   Never split a run or call the hosted binary or SDK directly to bypass
   the wrappers.
5. **Use an override only with Brando's approval.** Only he can authorize
   overlap via `VALK_OVERLAP_OVERRIDE='<his approval, date>'` for a run or
   by raising `MAX_OTHER_EXPERIMENTS`. Record it in the checkpoint.

See VeriBench `docs/agent_rules/experiment_funding_and_valkyrie.md`,
“One large experiment at a time”.
