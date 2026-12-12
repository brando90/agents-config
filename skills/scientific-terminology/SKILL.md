---
name: scientific-terminology
description: Use when naming or renaming a research concept, or checking terms for consistency in papers, reports, research updates, posters, slides or reviews.
---

# Use one term per concept

Read the paper’s term table first. Ask what each term denotes and how
the authors measure it. If two labels suggest different quantities,
check the definitions before merging them.

## Name the quantity once

Define a new term on first use. Give the type or units when relevant.
Repeat the chosen term in the prose, figures and tables. Switching from
“score” to “degree” can make a reader look for a second metric.

## Terms of art keep their standard meaning

Check a term's standard definition before using it. In machine learning,
"calibrated" means predicted probabilities agree with observed frequencies;
use it only with the diagnostic reported beside the claim (reliability
diagram, expected calibration error or another calibration error). For a map
or model fitted to human ratings write "fitted"; for a check against human
ratings write "validated against human ratings"; for a trained model write
"learned".

## Carry a rename through the paper

Follow the [rename procedure](references/procedure.md). Check captions,
axis labels, appendices and generated figures as well as the main text.
Keep quotations, citations and code identifiers intact. Consult the
[word choices](references/word-choices.md) when a term is ambiguous.

Search again for the old wording. Inspect the rendered result to catch
labels embedded in figures.

**Rule aliases:** [Trigger Rule 85](references/ml-terms.md#trigger-rule-85).
