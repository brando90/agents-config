# When to read the research practice guide

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/ml-research-practice/references/practice-trigger.md>

**TLDR:** Full rule text for the `ml-research-practice` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 76

**Read the machine learning research workflow before designing, running or
interpreting an experiment.** Apply when planning or changing an experiment,
benchmark, agent evaluation, judge or reward-model study, or changing a prompt,
harness, scorer or parser that feeds a reported number. Also apply to results
tables, scoreboard rows, paper claims and surprising numbers.
[Machine learning research practice](../SKILL.md)

1. **Commit a measurement contract before running.** Predict each metric for the
   oracle, intended behavior, literal compliance with the delivered instructions,
   degenerate submissions and baselines.
2. **Trace and check.** Compare the actual delivered prompts with the metrics,
   trace one item end to end, pass controls on a smoke set, and inspect raw
   outputs across the score range.
3. **Explain surprises.** Treat each gap between prediction and observation as a
   bug until explained.
