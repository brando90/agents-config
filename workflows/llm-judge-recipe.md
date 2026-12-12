---
name: llm-judge-recipe
description: Use when building or selecting an LLM judge, collecting ratings for an automated grader, validating a reward model, or assessing a claim of human agreement.
---

# Check a model judge against human ratings

Decide whose judgment the model should reproduce. Read the rubric beside
the rated items and score a few yourself. Inspect disagreements, repeated
items and changes to the material the raters saw.

## Establish what the judge sees

Follow the [judge validation recipe](../skills/llm-judge-recipe/references/guide.md).
Compare the exact inputs for humans and the model. Trace a rating through
the prompt, response parser, scale conversion and aggregation. Reproduce
known labels and run the prescribed controls before comparing candidates.

## Separate selection from testing

Measure how well one rater agrees with the others. Compare simple baselines
on the same split. Tune on training data, select on validation data and
freeze the rubric, prompt, parser and model before testing once.

Use the [agreement checklist](statistics-reporting.md)
to report ranking, absolute agreement and bias. A judge can rank every
answer correctly and still give every answer an extra point. State which
property the intended use requires. Recheck it when the population changes.

**Rule aliases:** [Trigger Rule 77](../skills/llm-judge-recipe/references/judge-trigger.md#trigger-rule-77).
