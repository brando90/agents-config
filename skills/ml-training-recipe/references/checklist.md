# Checks before you tune a training run

Run these checks in order. Each one states the result you expect before
you measure it. A failure stops the run until you fix it or record why
the row does not apply.

This checklist follows Andrej Karpathy,
"[A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/)"
(04-25-2019). Read the post. Lines in quotation marks are short excerpts.
The language-model section carries the same process over to fine-tuning
and to metrics on generated text. Later details are the short list in
[SKILL.md](../SKILL.md#llm-era-updates-2026) and the notes in
[llm-era.md](llm-era.md). They do not replace the 2019 order.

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

The short list is in [SKILL.md](../SKILL.md#llm-era-updates-2026).
The sourced notes for U1–U24 are in [llm-era.md](llm-era.md).
Fill those log rows when that note says they apply. They do not
replace the 2019 order above.

## Gate

### G1. Earlier rows pass

**Expected:** D1 through D4, S1 through S16, and O1 through O3 are pass
or a justified skip. Each of L1 through L8, and U1, U2, U3, U4, U9, U10,
U11, U12, and U14 through U24, is included when that row says it applies. U5, U6, U7, U8,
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
