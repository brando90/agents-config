# Checks before you tune a training run

Run these checks in order. Each one states the result you expect before
you measure it. A failure stops the run until you fix it or record why
the row does not apply.

This checklist follows Andrej Karpathy,
"[A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/)"
(04-25-2019). Read the post. Lines in quotation marks are short excerpts.
The language-model section carries the same process over to fine-tuning
and to metrics on generated text. The
[LLM-era updates (2026)](#llm-era-updates-2026) add later sources for
details that moved. They do not replace the 2019 order.

## Record every check

Copy the [check log](../assets/check-log.md) into the experiment directory,
next to the saved outputs. Fill the observed value, the evidence path, and
pass, fail, or skip. A skip needs a reason in the observed column. Leave
the blank template in this skill directory unchanged. Keep secrets and
private data out of the log; point at repository paths.

Regularization, dropout, augmentation, weight decay, and the
hyperparameter search wait until the gate row is pass.

Karpathy's process adds one unverified piece at a time. At every step,
"we make concrete hypotheses about what will happen and then either
validate them with an experiment or investigate until we find some issue."

## Data

### D1. Read examples

**Expected:** you can describe the distribution from examples you opened.

**Do:** open a large sample of raw inputs and labels before you change
model code. Karpathy: "The first step to training a neural net is to not
touch any neural net code at all and instead begin by thoroughly
inspecting your data." Note duplicates, corrupted inputs, broken labels,
imbalance, and which cues a person would use.

**Fail:** the description comes from a summary, or a pattern in the files
contradicts the label file.

### D2. Distributions and outliers

**Expected:** counts and the extreme examples are saved.

**Do:** sort and filter by label, length, and any count the data has.
Save the distribution. Open the outliers. Karpathy treats outliers as the
usual place a preprocessing bug shows up.

**Fail:** an outlier is a bug you have neither fixed nor written down.

### D3. Leakage

**Expected:** training and evaluation do not share items, and the input
does not contain the target.

**Do:** search for exact duplicates and near-duplicates across splits,
labels or gold answers sitting in the input, and evaluation items inside
the training mixture. Check an augmentation that changes the input and
leaves the target alone. Karpathy's case is a left-right image flip whose
label was not flipped. Check a shift that lets an autoregressive model
see the token it is asked to predict.

**Fail:** any of those is true and still unfixed. A leaked evaluation
cannot support a result.

### D4. Exact evaluation bytes

**Expected:** the saved prompt or tensor is the one the model and the
scorer consume.

**Do:** for several evaluation items, dump the input immediately before
the model call, after the chat template or any other formatting. Diff
that dump against the template you meant to use.

**Fail:** the diff is not empty, or the only file you opened was the
template source.

## Skeleton

### S1. End-to-end on a simple model

**Expected:** one command trains a simple model and writes every metric
you will later report.

**Do:** start with a model you could have written by hand, such as a
linear classifier or a tiny network. Karpathy: "set up a full training +
evaluation skeleton and gain trust in its correctness via a series of
experiments." Run the evaluation on the whole split.

**Fail:** the path from data to metric does not run, or it runs only for
the model you hope to publish.

### S2. Dumb baselines

**Expected:** baseline numbers are written down before they are measured.

**Do:** predict, then measure, a majority or mean predictor, a copy of
the input where that is defined, and the model at initialization. The
later model has to beat these numbers.

**Fail:** there is no baseline number to compare with.

### S3. Human baseline

**Expected:** at least one metric a person can check, plus a human number
when a person can do the task.

**Do:** Karpathy asks you to "evaluate your own (human) accuracy and
compare to it," or to annotate the evaluation data twice and treat one
annotation as the prediction. Skip with a reason when a person cannot
score the task.

**Fail:** the only number in the log is a loss with no example beside it.

### S4. Fixed seed

**Expected:** two runs with the same seed and the same code match.

**Do:** fix every seed the stack exposes, including data order. Karpathy:
"Always use a fixed random seed to guarantee that when you run the code
twice you will get the same outcome." Run twice during these checks. Seed
noise for a reported number is T2, after the pipeline is trusted.

**Fail:** the two runs differ, and the remaining randomness is unknown.

### S5. Extras off

**Expected:** augmentation and other regularizers are off.

**Do:** Karpathy: augmentation "is a regularization strategy that we may
incorporate later, but for now it is just another opportunity to
introduce some dumb bug." Turn those extras off until the gate passes.

**Fail:** a regularizer is on during the skeleton checks.

### S6. Whole split, enough digits

**Expected:** the evaluation number uses the whole split and shows enough
digits that a real change is visible.

**Do:** Karpathy tells you to evaluate the full set and to add digits,
because a smoothed curve of batch losses hides mistakes.

**Fail:** the number you are watching is a handful of batches, or it is
rounded past the effect you will claim.

### S7. Loss at initialization

**Expected:** the measured initial loss matches a value you wrote first.

**Do:** for softmax cross-entropy and a uniform prediction over C
classes, that value is the negative natural logarithm of 1/C, in the same
base the loss uses. Karpathy's formula is `-log(1/n_classes)`. For
squared error, it is the mean squared gap between the labels and the
constant the initialization predicts. For a pretrained language model
whose head is the original head, the initial loss sits near that model's
loss on this text, with the same reduction (sum or mean) the trainer
prints. A new random head uses the random-head formula instead.

**Fail:** the measured loss is somewhere else. Stop.

### S8. Initialize the final bias

**Expected:** the initial prediction matches the label mean or the class
prior, when a final bias can store that number.

**Do:** Karpathy: if you regress values whose mean is 50, start the final
bias at 50. If positives are 1 in 10, start at probability 0.1. Skip this
row when S7 already covers a pretrained head with no such bias.

**Fail:** the initial predictions sit far from the label statistic you
measured in D2, and the log gives no reason.

### S9. Input-independent baseline

**Expected:** replacing the input with zeros, or dropping the input
features, makes the metric worse than real inputs.

**Do:** train the same skeleton both ways. Karpathy: "This should perform
worse than when you actually plug in your data without zeroing it out."

**Fail:** the blinded run matches the real-input run. The model is not
using the input.

### S10. Overfit one batch

**Expected:** on a batch of a few examples, the loss reaches the lowest
achievable value, and the predictions line up with the labels.

**Do:** raise capacity if you need to. Zero is the right target when the
labels on that batch are consistent. Print or plot the label beside the
prediction. Karpathy: "If they do not, there is a bug somewhere and we
cannot continue to the next stage."

**Fail:** the batch does not fit. Do not continue.

### S11. Training loss can fall

**Expected:** a little more capacity lowers training loss, while the
model is still too small to fit the whole training split.

**Do:** compare two capacities and save both training losses.

**Fail:** training loss does not move. Treat that as a bug.

### S12. Visualize the batch the model receives

**Expected:** a decoded view of the tensor or tokens immediately before
the forward pass, saved for several examples.

**Do:** Karpathy: visualize "exactly what goes into your network." That
dump is the source of truth. An earlier preview from another function
does not count.

**Fail:** the dump and the training batch come from different code paths.

### S13. Watch predictions move

**Expected:** predictions on one fixed batch, saved across steps, move
toward the labels at a learning rate you can explain.

**Do:** Karpathy watches this fixed batch through training. Extreme
jitter, or a prediction that never moves, is evidence about the learning
rate. Save the frames.

**Fail:** there are no frames, or the frames show a bug the log ignores.

### S14. Gradients match the dependency you intend

**Expected:** where code broadcasts or shifts, the gradient reaches only
the inputs that should affect the loss.

**Do:** set the loss to the sum of outputs of example i and differentiate
through to the input. Only example i is nonzero. For an autoregressive
model, time t depends only on earlier times. Karpathy uses this because a
network can still train after it learns to ignore a leak across the
batch. Skip with a reason when nothing is broadcast across the batch and
no path can see a future token.

**Fail:** a nonzero gradient appears where the dependency should be zero.

### S15. One change at a time

**Expected:** each code change has a before and an after on the same
check.

**Do:** make a narrow case work, then generalize it and require the same
result. Karpathy writes the loop first and vectorizes one loop at a time.
A new architecture, a new loss, and a new data pipeline land as separate
steps.

**Fail:** the run you are about to interpret contains several unverified
changes.

### S16. Score a few examples by hand

**Expected:** for several examples, a metric you compute by hand matches
the code, including that example's contribution to the headline number.

**Do:** follow one example from the model output through parsing to the
stored score. When the metric reads generated text, include the cases in
L5: answer extraction, truncation, and stop sequences.

**Fail:** the hand score and the code disagree.

## Overfit the training split

### O1. Some model can fit the training split

**Expected:** training error goes low for a model with enough capacity.
Evaluation error may still be poor at this step.

**Do:** copy a simple architecture already known for this kind of data.
Karpathy's advice at this stage is "Don't be a hero." If no model fits
the training split, he treats that as a bug or a misconfiguration. Stop
and look for it.

**Fail:** regularization has started while training error is still
unexplained.

### O2. Constant learning rate

**Expected:** the learning rate is constant during this step, and you can
show the value the optimizer actually used.

**Do:** turn decay off. Karpathy: "I always disable learning rate decays
entirely (I use a constant LR) and tune this all the way at the very
end." A schedule copied from another dataset, keyed by epoch, can drive
the rate to zero early on a different number of steps. Adam with a
learning rate of 3e-4 (3×10^-4) is the early baseline he found forgiving. It is a
place to start. The rate you report still has to appear in the search in
T1.

**Fail:** a decay schedule is on, and you have not shown that the rate
stays where you think it stays.

### O3. Add one signal at a time

**Expected:** each new input moves the metric in the direction you
predicted before you measured it.

**Do:** when the model can take several inputs, add them one by one.
Karpathy gives the same treatment to resolution: small inputs first, then
larger ones.

**Fail:** several inputs arrived in one step, and the log cannot say
which one did what.

## Language-model fine-tuning and generation metrics

L1, L2, L4, L5, L7, and L8 are required when the run fine-tunes a
language model or the metric scores generated text. L3 is required when
the run loads a pretrained checkpoint. L6 is required whenever the
evaluation writes a row per item. Mark a row skip, with the reason, when
it does not apply.

### L1. Chat template and the raw prompt

**Expected:** training and evaluation apply the same template, and the
saved token ids match that choice.

**Do:** dump the token ids and the decoded text after the template, for a
training row and an evaluation row. Diff the raw string against the
templated string so a missing role or an extra newline is visible.

**Fail:** training saw one format and evaluation scored another, or the
only comparison was the template's name.

### L2. Prompt-format sensitivity

**Expected:** the base model's score under each format you might ship is
written down. A fine-tune gain has to exceed that spread.

**Do:** change one surface detail at a time, such as a system prompt, an
answer prefix, or a trailing newline. Re-score the same items.

**Fail:** the gain disappears under a format change the report omits.

### L3. No-update run

**Expected:** a learning rate of zero, or a trainer that takes no steps,
reproduces the base checkpoint's metrics on the same bytes.

**Do:** evaluate the base model twice and record the gap. Then run the
fine-tune entry point with no parameter updates. Compare it with the base
metrics. The gap has to sit inside the gap of those two base evaluations.

**Fail:** the no-update metrics move by more than that gap. The
checkpoint, the preprocessing, or the metric differs from the run that
produced the base number. For text, check the template, the tokenizer,
and the stop sequence as well.

### L4. Generations at the loss and at the metric

**Expected:** for several items, the target the loss uses and the raw
generation the metric uses are saved side by side, with the stop reason
and whether the output was cut short.

**Do:** this is S12 for text. Save the strings those two code paths read.

**Fail:** you cannot point at the bytes the loss consumed and the bytes
the metric consumed.

### L5. Hand-check extraction, truncation, and stops

**Expected:** a hand score matches the parser on a right answer, a wrong
answer, a truncated answer, and an answer that hit a stop sequence.

**Do:** extract the answer yourself. Include a gold string that appears
only inside the reasoning, which a loose parser can mark correct, and a
right answer cut off before the parser's pattern, which a strict parser
can mark wrong. These cases are part of S16 whenever the metric parses
text.

**Fail:** hand and parser disagree, or those cases were never opened.

### L6. Saved outputs are the whole split

**Expected:** the saved rows are the evaluation split, once each, with
failures stored.

**Do:** compare identifiers and the count with the split. Recompute the
headline metric from the saved rows.

**Fail:** the count differs, a row is repeated, a failure is missing, or
the recomputed metric differs from the reported one.

### L7. Forgetting probe

**Expected:** a small set of items the base model got right, outside the
fine-tune distribution, is scored for the base model and for the
fine-tune.

**Do:** record both scores and the drop. A gain on the training metric
together with a large drop on the probe is forgetting, and the result
says so.

**Fail:** the probe was never run, or the drop is absent from the result.

### L8. Memorization and generalization

**Expected:** one fitted training item and one held-out item are both
shown. The held-out item is a new item, after D3 has removed
near-duplicates.

**Do:** check whether a correct held-out answer is a copied training
string. Training accuracy near its maximum, with held-out accuracy at the
dumb baseline, is memorization. A held-out win that copies a training string is
leakage that D3 missed.

**Fail:** the report quotes training accuracy alone, or the held-out win
is a copy.

## LLM-era updates (2026)

Checked against the linked sources on 12-05-2026. Karpathy's checks
above stay the backbone. These rows are the details that moved for
language-model pretraining, supervised fine-tuning, and reinforcement
learning. Skip a row, with the reason, when the run is not that kind of
training. Where a number below comes from one paper's setup, the row
says so. It is not a universal constant.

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

## Gate

### G1. Earlier rows pass

**Expected:** D1 through D4, S1 through S16, and O1 through O3 are pass
or a justified skip. Each of L1 through L8, and U1, U2, U3, U4, U9, U10,
U11, and U12, is included when that row says it applies. U5, U6, U7, U8,
and U13 stay empty while this row is fail. A reported learning rate,
schedule, or reinforcement-learning result needs those rows filled when
they apply.

**Do:** fill this row only after those rows are filled. Later rows stay
empty until this one is pass.

**Fail:** a regularization or search row is filled while this row is
unfilled or fail.

## Regularize

### R1. More real data, then one regularizer at a time

**Expected:** the log says whether more real training data is available.
When it is, that choice comes before a clever regularizer.

**Do:** Karpathy calls more real data "the by far best and preferred way
to regularize a model in any practical setting." Record the decision.
After that, try augmentation, smaller inputs, a smaller model, dropout,
weight decay, or early stopping, one at a time, each with a predicted
effect. He also notes that a larger model, stopped early, can beat a
smaller one. Early stopping reads the validation split.

**Fail:** the search spent itself on regularizers while an available data
gap is unrecorded, or several regularizers landed in one step.

### R2. Early weights or activations

**Expected:** first-layer weights or an early activation are saved and
look structured for this data, when the model has such a layer.

**Do:** Karpathy looks at first-layer filters and expects edges that make
sense for images. Noise there is a warning. Skip with a reason when the
architecture has no comparable first layer.

**Fail:** the weights look like noise, and the log is silent.

## Sweep and report

### T1. Wide learning-rate and epoch search

**Expected:** the reported learning rate and epoch count sit inside a
range this run searched.

**Do:** sample both at random or log-spaced, over a wide range: several
orders of magnitude for the learning rate, and a short run through a long
one for epochs. When several hyperparameters move together, prefer random
samples to a grid. Karpathy: "it is best to use random search instead,"
because some hyperparameters matter far more than others and a grid
repeats the ones that do not. Write the range, the samples, and the
validation scores. Select on the validation split. Leave the test split
for the number you report.

**Fail:** the reported setting is a borrowed default that this search
never tried.

### T2. Seed noise and intervals

**Expected:** a reported comparison states the seed count, the spread
across seeds, and a 95% interval when more than one seed exists.

**Do:** keep the single fixed seed from S4 for the checks above. For a
number you report, repeat the chosen setting with more than one seed when
the budget allows. Report the mean, the spread, and a 95% interval from
resampling seeds or the independent examples. Name the unit and the
method, and follow the
[statistics guide](../../../workflows/statistics-reporting.md).
A single seed is labeled "single seed," and the interval is marked
unavailable.

**Fail:** an improvement is quoted with no seed count, or with an
interval that has no method.

## After the checks

Karpathy's last stage, once the search has a winner, is ensembles and
letting a good run train longer. Run that stage after T1, once the gate
row is pass.

Load the `ml-research-practice` skill to predict what an evaluation
measures, including a solver that follows the instructions literally.
Load the `llm-judge-recipe` skill when a model grades the outputs. That
judge is its own pipeline and needs its own checks.
