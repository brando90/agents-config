# LLM-era updates (2026)

The short list is in [SKILL.md](../SKILL.md#llm-era-updates-2026).
This note is the longer source for each U row. Checked against the
linked sources on 12-05-2026. A number here is from the cited setup.
It is not a universal constant. Skip a row, with the reason, when the
run is not that kind of training. These rows do not replace Karpathy's
2019 order in the [checklist](checklist.md).

### U1. Train prompt and eval prompt are the same bytes

**Expected:** the saved training prompt and the saved evaluation prompt
use the same chat template, the same system text, and the same number of
few-shot examples. A fine-tune gain is larger than the spread across
formats you might actually ship.

**Do:** this sharpens L1 and L2. [Sclar et al., 2023](https://arxiv.org/abs/2310.11324)
changed only formatting, on Llama-2-13B among other models, and saw
accuracy gaps up to 76 points. The median gap in their sample was 7.5
points, and instruction tuning did not remove the effect. They ask for
a range across formats, not one format. [Tulu 3](https://arxiv.org/abs/2411.15124)
trained its GSM8K reinforcement-learning prompts with the same 8-shot
prompt used at evaluation, and its MATH prompts with the same 3-shot
chain-of-thought prompt used at evaluation. The
[Smol Training Playbook](https://huggingfacetb-smol-training-playbook.hf.space/)
(Hugging Face, 10-30-2025) says a small chat-template choice shows up in
downstream benchmarks, and its supervised-fine-tuning chapter starts with
a baseline whose only job is to show that the template behaves.

**Fail:** training and evaluation differ by a role tag, a newline, or a
few-shot block, or the reported gain is smaller than the format spread.

### U2. Loss is masked off the prompt

**Expected:** the training loss is on the supervised span only: the
assistant or completion tokens, including the end-of-turn token that
should be emitted. Prompt, user, and system tokens are ignored by the
loss, unless you wrote down a reason to train on them.

**Do:** the [Smol Training Playbook](https://huggingfacetb-smol-training-playbook.hf.space/)
says training on every token teaches the model to autocomplete the user.
Their template wraps the assistant span, including the end token, in
`{% generation %}` ... `{% endgeneration %}`. The
[TRL SFT Trainer](https://huggingface.co/docs/trl/sft_trainer) computes
`assistant_only_loss` only on assistant tokens, and that mode requires
those markers in the chat template. For a prompt-completion dataset,
`completion_only_loss` defaults to the completion. Setting it false puts
the loss on the whole sequence. Dump one batch of labels and check that
prompt positions are the ignore index and that the end-of-turn token is
not ignored.

**Fail:** the label dump shows loss on the user turn, or the end-of-turn
token is masked out so the model is never trained to emit it.

### U3. Packing, attention mask, end-of-sequence, tokenizer

**Expected:** packed sequences do not let one document attend into
another unless that is the intended objective. The end-of-sequence token
is in the training text and in the evaluation stop list. Every special
token the template names exists in the tokenizer.

**Do:** [Zhao et al., 2024](https://arxiv.org/abs/2402.13991) pack
documents with an end-of-sequence token between them. With a plain causal
mask, each token is conditioned on earlier documents in the pack, and
they report that this distracting context hurt language-modeling and
downstream scores. Intra-document masking conditions each token only on
earlier tokens in the same document. The Smol playbook adopted that
mask for SmolLM3. The [TRL SFT Trainer](https://huggingface.co/docs/trl/sft_trainer)
adds the template's end-of-turn token to the generation stop list so a
trained chat model can terminate. The same page says a template that
introduces new special tokens requires those tokens to be added and the
embeddings resized. Print one packed batch: document boundaries, the
attention mask, and the stop-token id.

**Fail:** a token in document B has attention into document A and you did
not mean to train that, the stop id is missing on either side, or the
template string contains a token the tokenizer splits into unknown pieces.

### U4. LoRA learning rate, rank, and which matrices

**Expected:** if you use LoRA, the learning rate was swept against a full
fine-tune sweep, or you record that you had no full fine-tune run. The
adapter is not limited to attention unless an ablation on your data says
so.

**Do:** [LoRA Without Regret](https://thinkingmachines.ai/blog/lora/)
(Schulman and Thinking Machines, 09-29-2025) swept learning rate for
every rank. With the usual scaling `alpha / rank` and `alpha = 32`, the
best full fine-tune rate was about 10 times lower than the best high-rank
LoRA rate. The best LoRA rate moved by less than 2 times between rank 4
and rank 512. They separately say preliminary, anecdotal evidence points
near 15 times for runs under about 100 steps, then back toward 10 times
on longer runs. Treat 10 times as their measured ratio under that
scaling, and sweep anyway. The same post finds attention-only LoRA worse
than MLP or all-layer LoRA even at a matched parameter count, and finds
LoRA matching full fine-tuning on their smaller supervised and
reinforcement-learning sets, then falling behind once the data exceeds
the adapter's capacity. Low rank was enough for their reinforcement
learning, not a reason to skip the learning-rate sweep.

**Fail:** a LoRA run reused a full fine-tune learning rate with no sweep,
or attention-only LoRA is the reported setup with no ablation.

### U5. Sweep learning rate on a held-out slice

**Expected:** the reported learning rate sits inside a sweep on a
development slice. A final test slice was not used to pick it.

**Do:** this sharpens T1 for language models. The
[Deep Learning Tuning Playbook](https://github.com/google-research/tuning_playbook)
(Godbole, Dahl, Gilmer, Shallue, and Nado) says that with fewer than 10
trials you tune the base learning rate and leave Adam's other
coefficients alone. It prefers quasi-random search while you are still
exploring. [Tulu 3](https://arxiv.org/abs/2411.15124) kept development
evaluations for choices and an unseen split they did not look at while
choosing data, algorithms, or hyperparameters. The Smol playbook says
that in supervised fine-tuning the learning rate, the batch size, and
packing dominate. A borrowed "standard" rate is a starting point for
that sweep.

**Fail:** the rate is a library default or a number from another paper,
and this run never tried its neighbors on held-out data.

### U6. Schedule: warmup, then cosine or warmup-stable-decay

**Expected:** the schedule family is named, the decay is not a hand-built
piecewise curve copied from another run, and the learning rate actually
used is logged.

**Do:** Karpathy's constant rate, with decay tuned at the end, is still
the skeleton in O2. The tuning playbook's default families are linear
decay or cosine decay, and it says a hand-adjusted schedule that follows
the validation curve is brittle. [MiniCPM](https://arxiv.org/abs/2404.06395)
defines warmup-stable-decay: warmup, a long constant phase, then a decay.
In their small-model runs, decaying for about 10 percent of tokens
matched a longer decay, and 2.5 percent was short. That 10 percent is
their observation, not a constant to copy. [Hägele et al., 2024](https://arxiv.org/abs/2405.18392)
call the same shape constant learning rate plus cooldown. On their
SlimPajama runs, the best cooldown matched the best cosine when both
were swept. It did not win by default. On the Smol playbook's own comparison, decay
windows of 10 percent and 20 percent of tokens matched cosine at the
end of that run, so they used 10 percent for SmolLM3. The same chapter
notes a GLM-4.5 report that warmup-stable-decay scored worse on some
general benchmarks, with no results shown. Treat that disagreement as
unresolved. Pick one family, sweep the peak rate on the development
slice, and log the curve.

**Fail:** the run uses another project's epoch-wise drops, or the logged
learning rate does not match the schedule you think is on.

### U7. AdamW coefficients, weight decay, gradient clip

**Expected:** beta1, beta2, epsilon, weight decay, and the gradient-clip
threshold are written down. With a small budget, the learning rate was
the coefficient you searched.

**Do:** the tuning playbook says Adam's coefficients are not equally
important: under 10 trials, tune only the base learning rate; beta1
enters at 10 to 25 trials; beta2 waits until the budget is well past 25.
The Smol playbook explains why AdamW is not "Adam plus an L2 term in the
loss": Adam would scale that penalty by the adaptive rate. For SmolLM3
pretraining they used AdamW with beta1 0.9, beta2 0.95, weight decay 0.1,
and gradient clipping at 1, and they describe that as a plain setting
after other optimizers diverged at 3B. The
[TRL SFT Trainer](https://huggingface.co/docs/trl/sft_trainer) defaults
shown on that page are different: beta2 0.999, weight decay 0, clip 1,
learning rate 2e-5. Those defaults are not the SmolLM3 recipe. Record
which set you ran. Do not treat either pair as the right one until U5
has covered the learning rate.

**Fail:** the log does not name these coefficients, or beta2 was searched
while the learning rate was still a single guess.

### U8. Numeric format

**Expected:** the forward and gradient dtype is recorded, and train and
eval use the dtype you named.

**Do:** [Kalamkar et al., 2019](https://arxiv.org/abs/1905.12322) report
that bfloat16 has the same exponent range as float32, so in their study
it matched float32 results without the loss-scaling retune that float16
often needs. The Smol playbook's table of public pretraining recipes
shows bfloat16 on many 2024–2025 runs and FP8 on DeepSeek-V3. Bfloat16
is a common choice. It is not the only current choice.
[Blake et al., 2024](https://arxiv.org/abs/2407.17465) study a different
question: their unit-scaled muP (u-muP) kept matmul inputs near unit
scale and trained in FP8 in their width-transfer experiments. That is a
pretraining parameterization, not a switch to flip on a fixed-width
fine-tune. If you are not changing width, skip u-muP with that reason.
[Yang et al., Tensor Programs V](https://arxiv.org/abs/2203.03466) is the
underlying muP result: many optimal hyperparameters stayed stable across
width, so they tuned a small proxy and transferred. Use it when you are
scaling width. A single fine-tune of a published checkpoint does not
need it.

**Fail:** the run silently fell back to float16, or train and eval
dtypes differ, and the log does not say so.

### U9. Init loss and one-batch overfit still gate the run

**Expected:** S7 and S10 pass on this language-model run before any
sweep. A tiny baseline run has already shown the template and the loss
are alive.

**Do:** Karpathy's initial-loss check and one-batch overfit are unchanged.
The tuning playbook separates instability at initialization from a spike
in the middle of training, and it uses a learning-rate sweep to tell them
apart. The Smol playbook refuses to tune until a "baby baseline" shows
the chat template and the hyperparameters are stable.
[Bekman's engineering notes](https://github.com/stas00/ml-engineering/blob/master/skills/ml-engineering/SKILL.md)
say to shrink the model, the data, and the tokenizer until the bug is
cheap to see.

**Fail:** a sweep started while S7 or S10 was fail, or the first run was
already at full size and full data.

### U10. Length distribution after fine-tuning

**Expected:** for a fixed eval set, you save the length distribution
before and after fine-tuning, next to the accuracy. A gain that arrives
with a collapsed or exploded length is reported as such.

**Do:** [Luo, Li, Huang, and Lu, 2025](https://arxiv.org/abs/2506.07712)
describe Long CoT Degradation: on the small models they trained, limited
long chain-of-thought supervision dropped accuracy and sharply increased
length. Some of their smallest models never recovered their baseline
even at 220k examples. Larger models in that study recovered with more
data. This is not a claim that every fine-tune collapses.
[Yeo et al., 2025](https://arxiv.org/abs/2502.03373) find short
chain-of-thought supervision saturating early, and in their
reinforcement-learning runs the chain of thought grew until it hit the
context window and training accuracy fell. They say reward shaping
mattered for whether length stayed stable. Plot length, not only the
score.

**Fail:** you report the score and cannot say whether the answers got
shorter, longer, or truncated.

### U11. Held-out variations and memorization

**Expected:** at least one evaluation set is a variation that was not in
training and was not used to pick checkpoints. A verbatim copy of a
training string is counted as memorization, not as generalization.

**Do:** this sharpens D3 and L8. [Zhang et al., 2024](https://arxiv.org/abs/2405.00332)
built GSM1k to mirror GSM8K. They saw accuracy drops of up to 8 points,
and a positive rank correlation between how likely a model was to
regenerate GSM8K text and how large that drop was. They also say
contamination is not the whole story: some models with similar regenerate
probabilities were not similarly overfit. [Bekman](https://github.com/stas00/ml-engineering/blob/master/training/instabilities/training-loss-patterns.md)
shows a repeated data stream making the loss look better because the
model had memorized the repeat. A lower loss on a repeated stream is not
a better model.

**Fail:** the only win is on the public split that may have been in the
training mix, or a correct answer is a copied training string.

### U12. Forgetting probe

**Expected:** a task the base model could do, outside the fine-tune
distribution, is scored before and after. The drop is in the result.

**Do:** this sharpens L7. [Luo et al., 2023](https://arxiv.org/abs/2308.08747)
saw catastrophic forgetting during continual instruction tuning from 1B
to 7B parameters, on domain knowledge, reasoning, and reading
comprehension. In that range, larger models forgot more, which they
suggest may follow from a higher starting score. General instruction
tuning beforehand reduced later forgetting in their runs. One public
math slice you can use as the probe, not a forgetting result itself, is
the 500 MATH test problems [Lightman et al.](https://arxiv.org/abs/2305.20050)
held out after putting the other 4,500 MATH test problems into their
reward-model training set. Any other general benchmark the base model
already solves is a valid probe. Name it.

**Fail:** the fine-tune reports only the in-domain score.

### U13. Reinforcement learning: reward, KL, deployment prompt

**Expected:** the reward is defined, a KL term to a named reference
policy is logged, and evaluation uses the same prompt the policy was
trained on. A higher training reward is not reported as a better model
until the held-out metrics say so.

**Do:** [Skalse et al., 2022](https://arxiv.org/abs/2209.13085) define
reward hacking: optimizing a proxy reward until the true objective gets
worse. [InstructGPT](https://arxiv.org/abs/2203.02155) adds a per-token
KL penalty from the supervised model "to mitigate over-optimization of
the reward model," and mixes pretraining tokens back in because RL
regressed public NLP datasets. [Tulu 3](https://arxiv.org/abs/2411.15124)
replaces the learned reward with a verifier and still subtracts
beta times the KL to a reference policy. Their final 8B run used
beta 0.05. That value is their choice, not a default. The same paper
shows verifiable training reward going up while the average across all
evaluations does not necessarily go up. They selected checkpoints on the
development set. U1 still applies: their GSM8K and MATH rewards used the
evaluation prompts.

**Fail:** there is no KL curve, the eval prompt differs from the training
prompt, or the reported win is the training reward alone.
