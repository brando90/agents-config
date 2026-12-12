---
name: ml-research-practice
description: Use when designing a machine learning experiment, checking an evaluation pipeline, or investigating a surprising benchmark result.
---

# Predict what the evaluation will measure

What score should a solver get if it follows the instructions exactly?
Answer that question before running the experiment. Compare the prompt
the solver actually receives with the scorer's inputs.

## Trace one example

Use the [measurement template and controls](../skills/ml-research-practice/references/guide.md).
Write down the unit, denominator, expected range and failure conditions
for each metric. Follow one item from raw input through the response,
parser and aggregation. Calculate its score by hand.

Try a known good answer, a known bad answer and an answer that follows
the prompt literally. If a [model grades the answers](../skills/llm-judge-recipe/SKILL.md),
check which evidence it sees and how it maps that evidence to a score.
When the run trains or fine-tunes a model, pass the
[training sanity checks](../skills/ml-training-recipe/SKILL.md) before tuning.

## Explain surprises before scaling

Inspect raw examples across the score range, including failures and
missing outputs. Trace discrepancies back to the stage where they first
appear. Keep the original predictions beside the observations and
document any protocol change before rerunning. Report the distribution
and uncertainty using the [statistics guide](statistics-reporting.md).

**Rule aliases:** [Trigger Rule 76](../skills/ml-research-practice/references/practice-trigger.md#trigger-rule-76).
