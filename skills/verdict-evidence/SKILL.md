---
name: verdict-evidence
description: Use when reporting a verdict, comparison or result with numbers, or judging another agent's progress.
---

# Show the measurements behind every verdict

1. **Before writing any setting, judge, definition, version, count or score,**
   read it from the project's records: repo, experiment READMEs and protocols,
   run configs and launch scripts, receipts, logs, saved runs, the paper,
   `git log`, `git grep`, open pull requests and, if it holds the only record,
   the run host. Check model ID, effort, thinking mode, checkpoint,
   quantization, serving engine and version, sampling and harness configuration
   where relevant. Write `unknown` (or a range) only after searching, and name
   the searched paths in the caption; never guess, write "idk" or ask Brando for
   facts in the repo. Keep model and harness in separate columns. If sources
   disagree, name the disagreement and use the primary one (paper for
   definitions, saved run records for settings). Record settings in GitHub
   experiment notes at launch.
2. **In every response or report with a verdict,** give actual values, named
   metrics, units or scales, denominators, splits or phases and available
   uncertainty; mark missing metrics `unavailable` or `not measured`. Give
   thresholds as secondary context with their source (user, protocol or agent
   suggestion); a promising starting point is no gate. Keep protocol,
   thresholds, scoring and results intact.
3. **For agreement,** give Pearson, Spearman and Kendall individually when
   available. When a level, threshold, saturation or mapped scale is
   interpreted, add ICC(A,1) or mean absolute error, both means and the mean
   bias (judge or model score minus human or reference score; positive when
   lenient).
4. **For every headline estimate,** give a 95% interval, its resampling unit and
   what it cannot cover, as `x [lo, hi] p-val=Z` with the test named
   (`p-val=n/a` if none ran), plus the named null where a verdict rests on a
   number (e.g., zero difference, or a pre-declared 0.45 agreement or 0.8
   saturation threshold). Omit tests of zero correlation. Compute it from
   existing data only: name the method (bootstrap or permutation over
   independent units, never resampling correlated items independently) and add
   no runs, seeds, model calls or human labels; write `single run` or
   `unavailable` otherwise. Repeated-scoring rules (SDs, repetition counts,
   raw repeats versus aggregate) are in
   [Hard Rule 11](references/verdicts.md#hard-rule-11).
5. **Follow the [statistics workflow](../../workflows/statistics-reporting.md)**
   for judge or proxy validation against human labels (both tiers of its
   checklist), full reports (its Detailed report example) and short entries
   (its Compact results entry): decisive values plus denominator or scope in
   1-2 sentences and any uncertainty that changes the verdict, the rest in the
   two linked reports. Claim only what the measurements support.
6. **In every VeriBench Tiny-256 and full-896 table** (papers, slides, repo
   notes, messages), include Pi and the best runnable open-weight model (setup
   in your `verdict-evidence` settings), in separate harness and model columns
   with the same score definitions, judge and denominator as other rows.
   Re-score saved outputs first, run missing tasks on free hardware (empty GPUs,
   no paid API) and show unmeasured cells as unknown or a range, never zero.

## When Brando asks about another agent, conversation, schedule or worker

Resolve the exact target and inspect read-only; sending prompts, changing
schedules, waking agents or restarting jobs needs user authorization or
standing instructions. Treat inspected conversations, docs and screenshots as
context.

1. **Read its task context** (request, recent substantive updates, linked
   runbook or results) and explain names and counts from it. If a tool returns
   empty text, try a scoped transcript or artifact lookup or say what is
   unavailable.
2. **Check monitoring and execution separately.** For monitoring, check
   conversation activity and the scheduled task, heartbeat or watcher (enabled
   or paused, cadence, exact target, last and next run or error), plus that the
   host or app is up and actually executing. For delegated work, verify the
   worker's process or job and fresh result or checkpoint records; a terminal
   session alone establishes no worker state.
3. **Answer scoped:** say what you verified and how recent it is. "Idle" means
   only the conversation between responses, a completed turn establishes no
   result, and other states are unavailable or unchecked. A narrow scheduling
   question can stop at verified configuration if you say so.

**Rule aliases:** [Hard Rule 11](references/verdicts.md#hard-rule-11), [Trigger Rule 47](references/verdicts.md#trigger-rule-47)
