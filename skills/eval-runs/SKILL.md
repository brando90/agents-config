---
name: eval-runs
description: Use when planning, dispatching or reporting a solver or agent evaluation, or launching a Vals-paid run.
---

# Run the whole declared evaluation

**When planning, dispatching, continuing or reporting a solver or agent evaluation,**
enforce the [uninterrupted evaluation contract](../../workflows/expts-and-results.md#uninterrupted-evaluation-of-the-full-declared-set)
across every model, provider, harness and project:

1. **Freeze the inputs and matrix before measuring:** every file, task and question,
   and every model x task x seed or repetition cell.
2. **Preflight the whole set** (nested timeouts, resources, finalization). Make execution
   and monitoring persistent. Put the strict
   [solver completion reminder](../../workflows/expts-and-results.md#solver-completion-reminder)
   in every initial and continuation prompt.
3. **Let healthy work reach its declared terminal condition,** honoring fixed bounds,
   explicit cancellation and genuine limits. Verify final artifacts, logs, compilation
   and other checks, and reconcile every cell before calling the evaluation complete. A
   smoke pass or one clean task is insufficient.
4. **Keep the full denominator.** Retain failed, missing and interrupted rows. Report
   clean procedure completion, budget-exhausted incomplete generation, infrastructure
   interruption and measured correctness distinctly.
5. **Preserve prior evidence and accounting.** Freeze any unplanned recovery as a
   separate prospective condition. Avoid score-based selection, unlimited retries and
   silent model or settings changes, also in executor recovery when the agent itself is
   under evaluation (alongside Rules 39, 44, 48, 55 and 58: skills `expt-folders`,
   `worker-recovery`, `compute-launch`).

## Before any Valkyrie run or Vals-paid model job

Run one large Vals-paid experiment at a time across projects, in any repo. Before
starting, resuming or retrying:

1. **Justify the run** in the protocol or checkpoint before designing it: the question
   and decision it changes, why existing data or zero-call analysis is insufficient, and
   the smallest adequate design, chosen before freezing the manifest (a pilot, a tiny
   benchmark where one exists, or the top systems first). Spend Vals credits only on
   final runs for a ready paper or on the hardest, highest-risk open question; for the
   latter start with the cheapest informative pilot (top one or two systems or a
   validated task subset), scale only if the answer warrants it and say what a large
   launch teaches beyond it. Never start paid runs on your own to fill a matrix or repeat
   a finished measurement, saturated benchmarks included.
2. **Above the project threshold** (VeriBench: $1,000 or 1,000 tasks per run), get the
   user's explicit OK in chat. Stay well inside Vals's hard $10k limit with dashboard
   visibility; temporary spend pauses and other Vals budgets also apply. For a large run,
   estimate cost in the protocol or checkpoint from the latest per-task costs
   (VeriBench's spend audits) and record actual charges afterward.
3. **Pass every `valk`/`valkyrie` launch on SNAP or the user's Mac through the gate,**
   VeriBench's `experiments/71_E2_valkyrie_harbor_vals_ai_eval_code/scripts/valk_legacy_compat.py`.
   It reads the live run list across all hosts and projects on the account, groups
   unfinished tasks by experiment and refuses a large launch (exit 75) while too many
   other experiments run. A launch is large when proposed plus same-experiment unfinished
   tasks exceed `LARGE_RUN_TASKS` (50); runs naming no tasks, resumes and retries always
   count as large. An experiment is running at `OVERLAP_BUSY_TASKS` (25) unfinished
   tasks, and `MAX_OTHER_EXPERIMENTS` (0) may run alongside. The gate's settings
   directories are in your `eval-runs` settings.
4. **On refusal, queue.** Watch `valk run list --status in_progress` and launch after
   the other experiment finishes. Sequence complete experiments without shrinking the
   manifest, sampling tasks or dropping models. Never split a run or call the hosted
   binary or SDK directly to bypass the wrappers.
5. **Overlap needs the user's approval.** Only they can authorize it, through
   `VALK_OVERLAP_OVERRIDE='<their approval, date>'` for a run or by raising
   `MAX_OTHER_EXPERIMENTS`. Record it in the checkpoint.

## Rules of engagement

**Authorized:** running the declared matrix to its terminal condition within its fixed bounds; a justified Vals-paid run that passes the gate.
**Ask only when:** a Vals-paid run exceeds the project threshold or needs overlap (only the user authorizes it).
**Ends when:** every cell is reconciled with a terminal status or recorded reason, and a large run's actual charges are recorded.

**Rule aliases:** [Trigger Rule 61](references/evaluation-runs.md#trigger-rule-61), [Trigger Rule 72](references/evaluation-runs.md#trigger-rule-72)
