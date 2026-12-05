# Training check log

Copy this file into the experiment directory and fill it in there. Leave
this copy blank. On the experiment copy, put the date `MM-DD-YYYY` in the
title and again in the first line of the body.

Write `pass`, `fail`, or `skip` in Result. A skip needs the reason in
Observed. Point Evidence at a path in the repository (a dump, a metric
file, or a short note). The expected value for each id is in the
[training checklist](../references/checklist.md).

| Id | Check | Result | Observed | Evidence |
|---|---|---|---|---|
| D1 | Raw examples read | | | |
| D2 | Distributions and outliers | | | |
| D3 | Leakage across splits and into the input | | | |
| D4 | Exact evaluation bytes | | | |
| S1 | End-to-end simple model | | | |
| S2 | Dumb baselines | | | |
| S3 | Human baseline | | | |
| S4 | Fixed seed, two runs match | | | |
| S5 | Augmentation and other regularizers off | | | |
| S6 | Whole-split evaluation, enough digits | | | |
| S7 | Loss at initialization | | | |
| S8 | Final bias matches the label statistic | | | |
| S9 | Input-independent baseline | | | |
| S10 | Overfit one batch | | | |
| S11 | Training loss falls when capacity grows | | | |
| S12 | Batch visualized at the model input | | | |
| S13 | Predictions on a fixed batch across steps | | | |
| S14 | Gradients match the intended dependency | | | |
| S15 | One change at a time | | | |
| S16 | Hand score matches the code | | | |
| O1 | A model can fit the training split | | | |
| O2 | Constant learning rate | | | |
| O3 | One new input at a time | | | |
| L1 | Chat template matches across train and evaluation | | | |
| L2 | Prompt-format sensitivity | | | |
| L3 | No-update run reproduces the base metrics | | | |
| L4 | Raw generations at the loss and at the metric | | | |
| L5 | Hand-checked extraction, truncation, and stops | | | |
| L6 | Saved outputs cover the split | | | |
| L7 | Forgetting probe | | | |
| L8 | Memorization and generalization | | | |
| U1 | Train and eval prompt bytes match | | | |
| U2 | Loss masked off the prompt | | | |
| U3 | Packing, attention mask, end token, tokenizer | | | |
| U4 | LoRA learning rate, rank, and target matrices | | | |
| U5 | Learning-rate sweep on a held-out slice | | | |
| U6 | Schedule family logged | | | |
| U7 | AdamW coefficients, weight decay, gradient clip | | | |
| U8 | Numeric format recorded | | | |
| U9 | Init loss and one-batch overfit still pass | | | |
| U10 | Length distribution after fine-tuning | | | |
| U11 | Held-out variation and memorization | | | |
| U12 | Forgetting probe | | | |
| U13 | Reward, KL, and the deployment prompt | | | |
| U14 | Tanh tail fraction at init, dead columns | | | |
| U15 | Per-tensor update-to-data ratio | | | |
| U16 | Residual output scale at init | | | |
| U17 | Global gradient norm beside the clip | | | |
| U18 | Token batch, micro-batch, mean loss | | | |
| U19 | Weight decay only on dim >= 2 | | | |
| U20 | Bfloat16 autocast, no gradient scaler | | | |
| U21 | Completion-token loss beside validation loss | | | |
| U22 | Two trainers match on a frozen debug state | | | |
| U23 | Validation bits per byte and fixed-prompt samples | | | |
| U24 | Training text spreads work across tokens | | | |
| G1 | Gate: earlier rows pass | | | |
| R1 | More real data, then one regularizer at a time | | | |
| R2 | Early weights or activations | | | |
| T1 | Wide learning-rate and epoch search | | | |
| T2 | Seed noise and 95% interval | | | |
