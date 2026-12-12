---
name: ml-research-writing
description: Use when drafting or editing a machine learning paper, checking whether its claims follow from the evidence, or preparing results for the manuscript.
---

# Write a machine learning paper

State what a reader should believe after seeing the evidence. Identify the
comparison that could change their mind. Use the [research writing guide](references/guide.md)
for Scientific Rigor, Sentence-Level Prose Discipline and the LaTeX source rules.

## Choose the argument

If the contribution is unclear, compare the [paper archetypes](references/paper-archetypes.md).
A new benchmark needs evidence that it measures what it claims to measure.
A comparison needs a common protocol and a reason to trust the baseline.

For section-specific work, follow the [title](../paper-title-writing/SKILL.md),
[abstract](../write-abstract/SKILL.md) or [introduction](../write-intro/SKILL.md)
instructions. Keep planning labels in source comments.

## Check every result in context

Match the claim to the actual split, metric, denominator and baseline.
Trace values to the run or source table and retain counterexamples that
narrow the conclusion. Follow the [statistics guide](../verdict-evidence/references/statistics-reporting.md)
for uncertainty and [use one term per concept](../scientific-terminology/SKILL.md).

Preserve the project's macros, citation keys and file structure. Keep one
sentence per source line. After a substantive edit, follow the
[build and verification steps](../paper-build/references/paper-build.md#trigger-rule-35).

**Rule aliases:** [Trigger Rule 13](references/paper-work.md#trigger-rule-13).
