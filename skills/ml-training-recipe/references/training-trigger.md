# When to read the training recipe

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/ml-training-recipe/references/training-trigger.md>

**TLDR:** Full rule text for the `ml-training-recipe` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 98

**Read the training recipe before training or tuning.** Apply when starting or
resuming neural-network training or fine-tuning, changing its data, prompt, chat template,
loss or evaluation, or choosing learning rate, epochs or regularization for a
reported result. Follow the
[training checklist](../SKILL.md) before regularizing or
searching hyperparameters.

1. Inspect real examples and the exact evaluation bytes. Fix the seed, verify
   the initial loss, and compare an input-independent baseline and other simple
   baselines.
2. Overfit one batch. For pretrained models, verify that a no-update run
   reproduces base metrics. Inspect the raw predictions fed to the loss and
   metric, and score a few by hand.
3. Record every check as pass, fail or skip with evidence in the experiment
   directory. Search learning rates and epochs widely. Report seed noise or
   label the result single-seed.

Reference: [A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/).
