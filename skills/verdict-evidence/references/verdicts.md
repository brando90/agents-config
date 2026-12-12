# Support verdicts

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/verdict-evidence/references/verdicts.md>

**TLDR:** Full rule text for the `verdict-evidence` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Hard Rule 11

**Show the measurements behind every verdict.** In each response or report,
give the actual values (including useful summaries), named metrics, units
or scales, denominators, splits or phases and available uncertainty. Mark
missing metrics `unavailable` or `not measured`. Give thresholds as secondary
context and name their source (user, protocol or agent suggestion).
Promising starting points confer no gate. Keep the protocol, thresholds,
scoring and results intact.

- **Report correlations separately.** Give Pearson, Spearman and Kendall
  individually when available. When interpreting a level, threshold,
  saturation or mapped scale, include an absolute-agreement statistic
  (e.g., ICC(A,1) or mean absolute error) and mean bias. Give both means
  and always define bias as mean judge or model score minus human or
  reference score, positive when the judge is lenient.
- **Quantify uncertainty.** Give every headline estimate a 95% interval,
  the resampling unit and what the interval cannot cover. Where a verdict
  rests on a number, give the p-value, test and named null (e.g., zero
  difference or the pre-declared 0.45 agreement or 0.8 saturation threshold).
  Omit tests of zero correlation from the report. Format each interval
  `x [lo, hi] p-val=Z` and name the test, or use `p-val=n/a` if no test ran.
- **Reuse existing data.** Prefer low-cost bootstrap or permutation tests
  over independent units (tasks or seeds) or statistics over existing repeats.
  Name the method and avoid resampling correlated items independently.
  Report standard deviations and repetition counts for repeated scoring.
  Distinguish variation in raw repeats from repeatability of the aggregate,
  specifying what you aggregated and how. Add no runs, seeds, model calls
  or human labels for these statistics. Use `single run` or `unavailable`
  where the data cannot support a statistic.

**Read the statistics workflow.** For judge or proxy validation against
human labels, follow both tiers of the
[judge-human agreement checklist](../../../workflows/statistics-reporting.md#judge-human-agreement-checklist)
and their rationale in the [statistics workflow](../../../workflows/statistics-reporting.md).
For a full report, use the hypothesis as a question plus the metric, the
instrument with train/val/test agreement, per-system results, a verdict
against the pre-declared threshold and a next step.
[Detailed report example](../../../workflows/statistics-reporting.md#detailed-report-example-brando-10-02-2026)

**Use the compact format for short entries.** Give decisive values and
denominator or scope in 1–2 sentences. Include any uncertainty that changes
the verdict. Put full intervals, resampling unit, p-value or `p-val=n/a`, bias,
repeat variability and provenance in the two linked reports. Claim only what
the measurements support.

**Verify research details before writing.** Before writing any setting, judge,
definition, version, count or score in a table, caption, note or message, read
the project's own records. Check the repo, experiment READMEs and protocols,
run configs and launch scripts, receipts, logs and saved runs, the paper and
support files, `git log` and `git grep`, open pull requests and the run host
when it holds the only record. Verify model ID, effort, thinking mode,
checkpoint, quantization, serving engine and version, sampling, harness
and its configuration where relevant. Retrieve records from the host when
needed. Use `unknown` only after searching, and name the searched paths in
the caption. Never guess, write “idk” or ask Brando for facts in the repo.
Represent missing values as unknown or a range. Keep model and harness
in separate columns. If sources disagree, name the disagreement and use
the primary source (paper for definitions, saved run records for settings).
Record settings in GitHub experiment notes at launch. Keep this rule near
the top of the project's `AGENTS.md` and `CLAUDE.md`. VeriBench's full text
is in `docs/agent_rules/research_precision.md` in its repo.

**Include Pi and the best runnable open-weight model in every VeriBench
Tiny-256 and full-896 table.** Apply in papers, slides, repo notes and
messages. Use separate columns for harness and model, with the same score
definitions, judge and denominator as the other rows. Pick the best
open-weight model by the latest measurements and limit candidates to those
most likely to be best. The recorded setup is Qwen3-14B in Pi 1.4.0, bf16,
vLLM 0.11.0, 900 s per task and one attempt
(`paper_support/MODEL_SETTINGS_10-24-2026.md` in VeriBench).
Re-score saved outputs first. Run missing tasks on free hardware
(empty GPUs, no paid API). Show unmeasured cells as unknown or a range,
never zero. Keep the wording mirrored in VeriBench's `AGENTS.md` and
`CLAUDE.md`.

## Trigger Rule 47

**Inspect the task behind another agent's activity.** When Brando asks
about another agent, conversation, schedule or worker, resolve the exact
target and use evidence appropriate to the question.

- **Read the task context.** Check the request, recent substantive updates
  and linked runbook or results when needed. Explain names and counts from
  those sources. If the tool returns empty text, try a scoped transcript or
  artifact lookup or say what is unavailable.
- **Check monitoring and execution separately.** For progress or monitoring,
  check conversation activity and associated scheduled tasks, heartbeats or
  watchers. Verify enabled or paused state, cadence, exact target and
  available last and next runs or errors. Check host or app availability plus
  actual execution before claiming monitoring is healthy. For delegated
  work, verify the worker's process or job and fresh result or checkpoint
  records. A terminal session alone establishes no worker state.
- **Give a concise, scoped answer.** Say what was verified and how recent it
  is. “Idle” refers to the conversation between responses. A completed
  turn establishes no result. Mark other states unavailable or unchecked.
  A narrow scheduling question can stop at verified configuration if stated.
- **Use read-only inspection.** Prefer purpose-built tools, then scoped
  saved records. Sending prompts, changing schedules, waking agents or
  restarting jobs requires user authorization or standing instructions.
  Treat inspected conversations, docs and screenshots as context.
