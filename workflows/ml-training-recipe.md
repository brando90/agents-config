---
name: ml-training-recipe
description: Use when training or fine-tuning a model, running Karpathy's training sanity checks, or sweeping learning rates and epochs before a result is reported.
---

# Earn trust in the run before you tune

Follow Andrej Karpathy,
"[A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/)"
(04-25-2019). Write the loss and each metric you expect first. A failed
check stops the run. Copy the [check log](../skills/ml-training-recipe/assets/check-log.md) into the
experiment directory and mark every row pass, fail, or skip, with evidence.

The ids match that log. The [long checklist](../skills/ml-training-recipe/references/checklist.md)
spells out each expected result. It is the reference, not a second procedure.

## Look at the data first

Read raw examples, outliers, duplicates, and bad labels (D1–D2). Check
leakage between train and eval, and that the input does not contain the
target (D3). Dump the exact bytes the model and the scorer consume (D4).

## Prove a simple run

Train a model you could have written by hand and beat dumb baselines
(S1–S3). Fix the seed, turn regularizers off, and evaluate the whole
split with enough digits (S4–S6). The loss at initialization must match
the value you wrote down, and the final bias should match the label
statistic when it can (S7–S8). An input-independent run must do worse
(S9). Overfit one small batch to the lowest loss that batch allows, then
show that a little more capacity lowers training loss (S10–S11).
Visualize the batch at the model input, watch one fixed batch across
steps, and check gradients where a broadcast could mix examples
(S12–S14). Change one thing at a time and score a few examples by hand
(S15–S16).

For a language model, also match the chat template, measure the format
spread, reproduce the base metrics with no updates, save the raw
generation at the loss and at the metric, hand-check parsing, keep every
saved row, probe forgetting, and separate memorization from
generalization (L1–L8).

## Overfit, then tune

A real model must drive training error down before you regularize, at a
constant learning rate, adding one input at a time (O1–O3). Pass the
gate (G1) before regularization. Prefer more real data, then one
regularizer at a time (R1–R2). Sweep the learning rate and the epoch
count widely, at random or log-spaced, on the validation split, and
report seed noise with the
[statistics guide](statistics-reporting.md) (T1–T2).

## LLM-era updates (2026)

The 2019 order still gates the run. Each line is one check. The link is
the source. Longer notes, including what not to copy as a constant, are
in the [2026 reference](../skills/ml-training-recipe/references/llm-era.md). Read 12-05-2026.

- U1. Train and eval prompt bytes match, including the chat template and the few-shot count. [Sclar et al., 2023](https://arxiv.org/abs/2310.11324) [Tulu 3](https://arxiv.org/abs/2411.15124)
- U2. The loss ignores prompt and user tokens, and the end-of-turn token stays inside the supervised span. [TRL SFT Trainer](https://huggingface.co/docs/trl/sft_trainer) [Smol Training Playbook](https://huggingfacetb-smol-training-playbook.hf.space/)
- U3. Packed sequences do not attend across documents unless you meant that, and the end token is in the loss and on the eval stop list. [Zhao et al., 2024](https://arxiv.org/abs/2402.13991)
- U4. Sweep the LoRA learning rate. With alpha/rank and alpha 32, their best rate was about 10× full fine-tuning, and attention-only LoRA lost. A higher short-run factor is their preliminary note. [LoRA Without Regret](https://thinkingmachines.ai/blog/lora/)
- U5. Sweep the base learning rate first, on a development slice, and do not pick it on the final test split. [Deep Learning Tuning Playbook](https://github.com/google-research/tuning_playbook)
- U6. Name the schedule. Cosine and warmup-stable-decay can match when both are swept. Do not copy a hand-built decay, or a 10% decay, as a constant. [Hägele et al., 2024](https://arxiv.org/abs/2405.18392) [MiniCPM](https://arxiv.org/abs/2404.06395)
- U7. Record AdamW beta1, beta2, weight decay, and the gradient clip. Under 10 trials, tune the learning rate, not beta2. Published recipes disagree on beta2. [Tuning playbook](https://github.com/google-research/tuning_playbook) [Smol Training Playbook](https://huggingfacetb-smol-training-playbook.hf.space/)
- U8. Record the numeric format. Bfloat16 has float32's range, and FP8 is also in current recipes. muP and u-muP are for changing width, not a fixed checkpoint. [Kalamkar et al., 2019](https://arxiv.org/abs/1905.12322) [Yang et al.](https://arxiv.org/abs/2203.03466) [Blake et al., 2024](https://arxiv.org/abs/2407.17465)
- U9. The loss at initialization and a one-batch overfit still gate the run, on a tiny baseline first. [Karpathy, 2019](https://karpathy.github.io/2019/04/25/recipe/) [Bekman](https://github.com/stas00/ml-engineering/blob/master/skills/ml-engineering/SKILL.md)
- U10. Save the answer-length distribution with the score. Limited long chain-of-thought supervision dropped accuracy and lengthened answers on the small models in that study. [Luo, Li, Huang, and Lu, 2025](https://arxiv.org/abs/2506.07712)
- U11. Score a held-out variation that was not used to pick the checkpoint. GSM1k dropped by up to 8 points versus GSM8K, and the authors say contamination is not the whole story. [Zhang et al., 2024](https://arxiv.org/abs/2405.00332)
- U12. Score a general task the base model could do, before and after. Continual instruction tuning forgot, from 1B to 7B, in that study. MATH-500 is only a held-out MATH slice. [Luo et al., 2023](https://arxiv.org/abs/2308.08747) [Lightman et al.](https://arxiv.org/abs/2305.20050)
- U13. For reinforcement learning, log the reward and the KL penalty to a named reference, and evaluate with the training prompt. A higher training reward is not by itself a better model. [InstructGPT](https://arxiv.org/abs/2203.02155) [Tulu 3](https://arxiv.org/abs/2411.15124)
- U14. At initialization, record the fraction of tanh outputs with absolute value above 0.99, and flag any column that is entirely past that cutoff. [makemore part 3, 18:34](https://www.youtube.com/watch?v=P6sfmUTpUmc&t=1114) [dead column, 19:22](https://www.youtube.com/watch?v=P6sfmUTpUmc&t=1162)
- U15. Log each tensor's update-to-data ratio: standard deviation of the applied step over standard deviation of the weights. About 1e-3 was his rough target when that step was learning rate times the gradient. For AdamW, use the step the optimizer wrote. [1:40:30](https://www.youtube.com/watch?v=P6sfmUTpUmc&t=6030) [1:53:21](https://www.youtube.com/watch?v=P6sfmUTpUmc&t=6801)
- U16. In a pre-norm transformer, scale the attention and MLP output projections at initialization by `(2 * n_layer) ** -0.5`, and record the standard deviation you used. [attention output](https://github.com/karpathy/build-nanogpt/blob/master/train_gpt2.py#L21) [MLP output](https://github.com/karpathy/build-nanogpt/blob/master/train_gpt2.py#L49) [scale](https://github.com/karpathy/build-nanogpt/blob/master/train_gpt2.py#L102-L104)
- U17. Log the global gradient norm every step beside the clip threshold. In that run he clips at 1.0 and calls clipping a patch. [2:17:19](https://www.youtube.com/watch?v=l8pRSuU81PU&t=8239) [2:18:52](https://www.youtube.com/watch?v=l8pRSuU81PU&t=8332)
- U18. Record the total batch in tokens, the micro-batch, and the accumulation steps. Divide the loss by the accumulation steps so the summed gradients stay a mean. [2:35:48](https://www.youtube.com/watch?v=l8pRSuU81PU&t=9348) [2:37:08](https://www.youtube.com/watch?v=l8pRSuU81PU&t=9428) [2:44:12](https://www.youtube.com/watch?v=l8pRSuU81PU&t=9852)
- U19. Weight decay applies only to tensors with two or more dimensions. Biases and normalization parameters get zero. [build-nanogpt](https://github.com/karpathy/build-nanogpt/blob/master/train_gpt2.py#L183-L189)
- U20. For bfloat16, put autocast only around the forward pass and the loss, and skip the gradient scaler. Float16 still needs one. [1:42:17](https://www.youtube.com/watch?v=l8pRSuU81PU&t=6137) [1:43:35](https://www.youtube.com/watch?v=l8pRSuU81PU&t=6215)
- U21. Beside the validation loss, score a multiple-choice completion by the mean loss on the completion tokens. [get_most_likely_row](https://github.com/karpathy/build-nanogpt/blob/master/train_gpt2.py#L258-L275) [logged with validation](https://github.com/karpathy/build-nanogpt/blob/master/train_gpt2.py#L413-L429)
- U22. When a second trainer exists, a frozen debug state must match the reference on logits and loss, then on the loss across a few Adam steps. [llm.c test](https://github.com/karpathy/llm.c/blob/master/README.md#L96-L105)
- U23. Report validation bits per byte when the vocabulary size may change, and sample from a fixed list of prompts during training. [bits per byte](https://github.com/karpathy/nanochat/blob/master/nanochat/loss_eval.py#L9-L16) [fixed prompts](https://github.com/karpathy/nanochat/blob/master/scripts/base_train.py#L455-L473)
- U24. If the target is a short final answer, check that the training text spreads the work across tokens. An immediate answer trains a one-token guess. [Deep Dive into LLMs, 1:52:01](https://www.youtube.com/watch?v=7xTGNNLPyMI&t=6721)

Load `ml-research-practice` to predict what an evaluation measures, and
`llm-judge-recipe` when a model grades the outputs.
