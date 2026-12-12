# Live results and result delivery

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/expt-results/references/live-results.md>

**TLDR:** Full rule text for the `expt-results` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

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
  Google document or deck under [Rule 16](../../doc-conventions/references/documents.md#trigger-rule-16).
  Each reported result also gets a dated Google Doc linked from the reporting message
  ([Rule 92](#trigger-rule-92)). Use Weights & Biases (W&B) logging, dashboards and
  Reports only on explicit request. Their credentials and publication never gate
  progress, completion, notifications or handoff. Preserve historical links and receipts.
- **Stream multi-stage metrics.** Publish each example's available components, its
  combined score once defined and complete, running aggregates with row counts, and
  the blocked stage. Follow [Streaming multi-stage metrics](../../../workflows/expts-and-results.md#streaming-multi-stage-metrics).
- **Name readable reports `RESULTS_<concise_topic>.md`.** Use short lowercase words
  separated by underscores, as in `RESULTS_judge_validation.md` or
  `RESULTS_theorem_coverage.md`. Keep the report in the experiment or phase folder
  and link it from the README and live `results.md`. Keep the live ledger name and
  raw data names distinct from this report convention. Follow the
  [experiment workflow](../../../workflows/expts-and-results.md) and
  [Results Storage](../../../workflows/expts-and-results.md#results-storage) for versioned
  snapshots, provenance and safe renames.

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
