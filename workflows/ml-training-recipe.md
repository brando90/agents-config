---
name: ml-training-recipe
description: Use when training or fine-tuning a model, running Karpathy's training sanity checks, or sweeping learning rates and epochs before a result is reported.
---

# Earn trust in the run before you tune

The checklist follows Andrej Karpathy,
"[A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/)"
(04-25-2019).

Write the loss and each metric you expect before the first step. A failed
check stops the run. Record every check in the experiment directory.

## Inspect the data before the model

Leave the model alone until you have read real examples and the exact
evaluation bytes. Follow the [training checklist](../skills/ml-training-recipe/references/checklist.md)
from the start. Look for duplicates, bad labels, and leakage between
the training data and the evaluation data.

## Prove the skeleton

Fix the seed. Check the loss at initialization, an input-independent
baseline, and a one-batch overfit that reaches the lowest loss that batch
allows. For a pretrained model, a run with no updates reproduces the base
metrics. Read the raw predictions where the loss and the metric consume
them, and score a few by hand, including answer extraction, truncation,
and stop sequences. Confirm the saved outputs cover the whole split.

## Tune only after the log passes

Regularize and search only after the checklist's early checks pass.
Sweep the learning rate and the epoch count widely, at random or
log-spaced, and report seed noise with the
[statistics guide](statistics-reporting.md).
Copy the [check log](../skills/ml-training-recipe/assets/check-log.md) into the experiment directory
and fill pass, fail, or skip with evidence on every row.

Load `ml-research-practice` to predict what an evaluation measures, and
`llm-judge-recipe` when a model grades the outputs.
