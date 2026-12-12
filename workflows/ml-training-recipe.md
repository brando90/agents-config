---
name: ml-training-recipe
description: Use when training or fine-tuning a model, debugging a training run, or choosing hyperparameters against an evaluation.
---

# Check the training run before you tune

Predict the starting loss and baseline scores first. Record one line
per check in the experiment directory.

`check | expected | observed | pass/fail/skip | evidence or reason for skipping`

## Before a sweep

1. **Inspect the data.** Trace examples from raw rows to model inputs
   and targets. Check labels, outliers, duplicates and split leakage.
2. **Run a simple baseline.** Fix the seed. Turn off augmentation and
   regularization. Verify the initial loss. Compare against a constant
   guess and a model trained with the inputs blanked out.
3. **Check the score.** Inspect the exact scorer inputs. Hand-score
   several raw predictions and reconcile any discrepancies. Account
   for missing outputs. For pretrained models, verify that zero updates
   reproduce the base score within measured repeat-run noise.
4. **Overfit one batch.** Watch predictions on a tiny fixed batch until
   loss approaches its attainable minimum. Then verify that training
   loss falls on the full split at a constant learning rate.

Fix failures and rerun affected checks before regularizing or tuning.

## When fine-tuning a language model

Inspect exact prompts, token IDs, loss masks and stop conditions.
Check raw generations for truncation and parsing errors. Compare base
and tuned models on the same items within each prompt format. Report
gains on familiar and held-out problems separately. Test for forgetting
on a task the base model could solve.

## Tune and report

Try one regularizer at a time. Search learning rates and epoch counts
broadly on validation data. Reserve the test set for final scoring.
Report seed count, spread and a 95% interval with its resampling unit.
Label single-seed runs.

Adapted from [Karpathy’s training recipe](https://karpathy.github.io/2019/04/25/recipe/).
For deeper debugging, see the [detailed checks](../skills/ml-training-recipe/references/checklist.md),
[language-model examples](../skills/ml-training-recipe/references/llm-era.md) and [optional full log](../skills/ml-training-recipe/assets/check-log.md).

**Rule aliases:** [Trigger Rule 98](../skills/ml-training-recipe/references/training-trigger.md#trigger-rule-98).
