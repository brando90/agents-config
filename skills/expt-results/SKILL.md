---
name: expt-results
description: Use when a run lasts more than a few minutes or is dispatched to a node or agent, or a research result is verified and must be recorded and shared.
---

# Keep results live, then publish each verified result

**At launch, and at every meaningful result,** follow this obligation. When you
dispatch a run, paste it verbatim into the prompt and name the repo's `results.md` path:

> Create the experiment's root `results.md` **at launch**, with
> `**Status:** RUNNING (started <ts>)`, and **update it every time a meaningful result lands**
> — a phase completing, a gate producing counts, a tier table, a score — then commit and
> push that update. Each revision carries `**Last updated:** <ts>`, a phase table
> (`DONE` / `IN PROGRESS` / `PENDING`) and the numbers obtained so far, and it closes
> with a `**TLDR-end:**` carrying Hard Rule 4's `[proj: task]` tag, with no opening
> `**TLDR-start:**` or `**TLDR:**`.

It overrides [Rule 16](../doc-conventions/references/documents.md#trigger-rule-16)'s opening summary; [Hard Rule 4](../reply-format/references/reply-format.md#hard-rule-4) defines the tag.

1. **If a dispatched worker cannot push** (credentials, branch protection, shared dirty
   tree), mirror its progress into the repo at each check-in. Cluster-only files such as
   `PROGRESS.md` under `/dfs/...` or `/lfs/...` do not count.
2. **Keep experiment Markdown canonical:** mirror substantial findings in the relevant
   Google document or deck; preserve historical links and receipts. Use Weights & Biases
   logging, dashboards and Reports only on explicit request; their credentials and
   publication never gate progress, completion, notifications or handoff.
3. **Stream multi-stage metrics:** publish each example's available components, its
   combined score once defined and complete, running aggregates with row counts and the
   blocked stage ([format](../../workflows/expts-and-results.md#streaming-multi-stage-metrics)).
4. **Name readable reports** `RESULTS_<concise_topic>.md` (short lowercase words joined
   by underscores) in the experiment or phase folder, linked from the README and the
   live `results.md`; keep the live ledger and raw data names distinct. For versioned
   snapshots, provenance and safe renames, see [Results Storage](../../workflows/expts-and-results.md#results-storage).

## When reporting a result

**When reporting, handing off or finishing any research or experiment result** (pilots,
reruns and results of an agent the user personally guides; chat answers and small status
lines need no Doc), do all four steps, and include [Rule 92](references/live-results.md#trigger-rule-92)'s text in any
dispatch prompt.

1. **Write the canonical `results.md`** in the experiment folder; commit and push to `main`.
2. **Reuse the companion Doc.** Search Drive first. If one covers the result, add a dated
   part ([Rule 90](../doc-conventions/references/documents.md#trigger-rule-90)); otherwise create one. Share it under
   [Rule 68](../google-workspace/references/google.md#trigger-rule-68) and with the user. Title it with the measurement, population
   and date; avoid titles like `Results` or `Report 2`.
3. **Use one layout in both files:** Rule 16's title, link and TLDR header and Rule 90's
   date lines (applying the live-ledger format above where it governs); a one-paragraph
   bottom line; a table of every defined evaluation metric (for judge work: ranked
   probability score, cross-entropy, total variation distance, Spearman and Pearson);
   caveats, methods, harness and model in an appendix.
4. **Report the bottom line** with the Google Doc link and the GitHub commit link.

## Rules of engagement

**Authorized:** committing and pushing `results.md` to `main`; creating and sharing the dated Doc.
**Ask only when:** the rules name no case; if a worker cannot push, mirror its progress.
**Ends when:** the result message has the bottom line, the Doc link and the commit link.

**Rule aliases:** [Trigger Rule 37](references/live-results.md#trigger-rule-37), [Trigger Rule 92](references/live-results.md#trigger-rule-92)
