---
name: write-abstract
description: Use when drafting or revising a machine learning paper abstract from notes, evidence, or a manuscript.
---

# How to write a machine learning abstract

Advance what the field knows or can do, and show the evidence. Start with the working title, the author’s notes, and the strongest result.

## [Six moves](https://docs.google.com/presentation/d/1XoQ24_KofQUOeSxLE_lNVjYAw0lMtsm9spF6ertwL7s/edit#slide=id.g2dc59faafd3_0_189)

1. **Motivate the problem**\
   What goes wrong, and why does it matter?
2. **State the prior assumption (set up bit, 0)**\
   What does the closest prior work take for granted?
3. **Offer the alternative (new bit, 1)**\
   What do you propose or show instead?
4. **Make the alternative/new bit/1 concrete**\
   What did you build, model, or measure?
5. **Give the evidence**\
   What did you compare, and what did you find?
6. **Broader Implications**\
   What do these findings mean for research or practice?

**[The CS197 bit flip is 2 → 3 (0 → 1)](https://youtu.be/nB4P4B6QszY?t=444)**

Move 2 names the assumption. Move 3 argues for the alternative.

## Writing notes

- **[Preserve the author's question](../ml-research-writing/references/guide.md#preserve-the-research-question)** — Apply writing Rule 7 when making the motivation concrete.
- **Abstract and introduction** — Give each move 1–2 sentences in the abstract and a paragraph in the introduction.
- **Use active voice** — The [Mirage paper](https://arxiv.org/abs/2304.15004) uses “we present an alternative explanation.”
- **Brando’s preferred close** — End the abstract with a short, concrete list of contributions.

## Write the LaTeX comments first

For a new draft, follow Brando’s process.

> I write one blunt note per move. A line starting with `%` stays in the source file. It never appears in the PDF.
>
> I ask AI to turn each comment into one precise, active-voice sentence. Then I check that the evidence supports what it wrote.

When annotating an existing abstract, **change only the `%` comments**. Preserve every word, number, symbol, and punctuation mark in the original prose, even apparent typos. After removing the comments and joining the lines, compare the prose with the original. Revise the prose only when the author asks.

The [Mirage abstract](https://arxiv.org/abs/2304.15004) below keeps the original text. The comments show [moves 1–3](https://docs.google.com/presentation/d/1XoQ24_KofQUOeSxLE_lNVjYAw0lMtsm9spF6ertwL7s/edit#slide=id.h7231e03a7955545c_0_0) and [moves 4–6](https://docs.google.com/presentation/d/1XoQ24_KofQUOeSxLE_lNVjYAw0lMtsm9spF6ertwL7s/edit#slide=id.mirage_latex_moves_4_5_6).

> \begin{abstract}\
> *% CS197 move 1 - Motivate the problem: Why do some abilities seem to show up all at once?*\
> Recent work claims that large language models display emergent abilities, abilities not present in smaller-scale models that are present in larger-scale models.\
> *% CS197 move 2 - State the prior assumption (set up bit, 0): Did the model suddenly gain an ability?*\
> What makes emergent abilities intriguing is two-fold: their sharpness, transitioning seemingly instantaneously from not present to present, and their unpredictability, appearing at seemingly unforeseeable model scales.\
> *% CS197 move 3 - Offer the alternative (new bit, 1): Same answers, different metric. Where did the jump go?*\
> Here, we present an alternative explanation for emergent abilities: that for a particular task and model family, when analyzing fixed model outputs, emergent abilities appear due to the researcher's choice of metric rather than due to fundamental changes in model behavior with scale.\
> *% CS197 move 4 - Make the alternative/new bit/1 concrete: Which metrics make a jump appear?*\
> Specifically, nonlinear or discontinuous metrics produce apparent emergent abilities, whereas linear or continuous metrics produce smooth, continuous predictable changes in model performance.\
> *% CS197 move 5 - Give the evidence: Does this hold for language and vision tasks?*\
> We present our alternative explanation in a simple mathematical model, then test it in three complementary ways: we (1) make, test and confirm three predictions on the effect of metric choice using the InstructGPT/GPT-3 family on tasks with claimed emergent abilities; (2) make, test and confirm two predictions about metric choices in a meta-analysis of emergent abilities on BIG-Bench; and (3) show to choose metrics to produce never-before-seen seemingly emergent abilities in multiple vision tasks across diverse deep networks.\
> *% CS197 move 6 - Broader Implications: What should we check before calling an ability new?*\
> Via all three analyses, we provide evidence that alleged emergent abilities evaporate with different metrics or with better statistics, and may not be a fundamental property of scaling AI models.\
> \end{abstract}

## Check a new draft

Voice is how you sound on the page. Imagine a colleague asking, “What did you do, and what did you find?” Name the comparison, metric, and result. Verify each number against its source and flag missing evidence. Keep the broader implications within what the results support.

Aim for one paragraph of about 150 words, subject to venue limits. Keep the move labels in the [LaTeX comments](references/latex.md). In plain text, omit the labels. Offer two or three alternate openings separately unless the author wants only the abstract.

Revise in place for a project directory. Treat a single manuscript as context unless the author asks for edits. Follow its terminology and [rebuild after substantive LaTeX edits](../paper-build/references/paper-build.md#trigger-rule-35).

**Rule aliases:** [Trigger Rule 22](references/abstract-trigger.md#trigger-rule-22).
