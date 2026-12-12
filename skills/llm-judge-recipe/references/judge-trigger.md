# When to read the judge recipe

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/llm-judge-recipe/references/judge-trigger.md>

**TLDR:** Full rule text for the `llm-judge-recipe` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 77

**Read the judge recipe before using a large language model (LLM) judge.** Apply to
design, selection, tuning, validation or deployment of an automatic grader, rubric
scorer or reward model, to collecting human labels, and to scoring a new output
population. Apply to claims such as “agrees with humans” or “is validated”.
[LLM judge recipe](../SKILL.md)

1. **Audit the inputs and baseline.** Hash-compare the exact judge inputs with
   what the raters saw. Inspect the untuned score distribution.
2. **Prove label reproduction before tuning.** Put the human label in the prompt
   and verify the judge returns it. An unconstrained fit on 2–3 items must work
   or have an explanation. Run controls with predicted values plus human and
   simple baselines.
3. **Train, validate, then test once.** Overfit the training split toward the
   human ceiling one change at a time. Select on validation and keep the test
   receipt. Report absolute agreement with intraclass correlation `ICC(A,1)`
   alongside consistency `ICC(C,1)`. Revalidate on the population the judge
   will score.
