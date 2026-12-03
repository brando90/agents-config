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

- **Abstract and introduction** — Give each move 1–2 sentences in the abstract and a paragraph in the introduction.
- **Use active voice** — The [Mirage paper](https://arxiv.org/abs/2304.15004) uses “we present an alternative explanation.”
- **Brando’s preferred close** — End the abstract with a short, concrete list of contributions.

## Write the LaTeX comments first

> I write one blunt note per move. A line starting with `%` stays in the source file. It never appears in the PDF.
>
> I ask AI to turn each comment into one precise, active-voice sentence. Then I check that the evidence supports what it wrote.

Illustrative rewrite of the [Mirage abstract](https://docs.google.com/presentation/d/1XoQ24_KofQUOeSxLE_lNVjYAw0lMtsm9spF6ertwL7s/edit#slide=id.g2dc59faafd3_0_206) from [moves 1–3](https://docs.google.com/presentation/d/1XoQ24_KofQUOeSxLE_lNVjYAw0lMtsm9spF6ertwL7s/edit#slide=id.h7231e03a7955545c_0_0) and [moves 4–6](https://docs.google.com/presentation/d/1XoQ24_KofQUOeSxLE_lNVjYAw0lMtsm9spF6ertwL7s/edit#slide=id.mirage_latex_moves_4_5_6).

```tex
\begin{abstract}
% CS197 move 1 - Motivate the problem: Why do some abilities seem to show up all at once?
On some tasks, scores jump abruptly as language models grow, making progress hard to predict.
% CS197 move 2 - State the prior assumption (set up bit, 0): A jump in the score must mean a new ability kicked in.
Prior work interprets sharp gains at larger model sizes as evidence of new abilities.
% CS197 move 3 - Offer the alternative (new bit, 1): Same answers, different metric. Where did the jump go?
We show that rescoring fixed model outputs can turn a sharp jump into a smooth trend.
% CS197 move 4 - Make the alternative/new bit/1 concrete: How could the scoring rule itself cause a jump?
We model how gradual gains in token accuracy can produce a sharp jump in whole-answer accuracy.
% CS197 move 5 - Give the evidence: Does the metric make a difference on real tasks?
We confirm three predictions about metric choice on the InstructGPT/GPT-3 family and two more in a BIG-Bench meta-analysis.
% CS197 move 6 - Broader Implications: What should we check before calling an ability new?
Before attributing a jump to a new ability, researchers should check whether the jump persists under other scoring rules.
\end{abstract}
```

## Check the draft

Voice is how you sound on the page. Imagine a colleague asking, “What did you do, and what did you find?” Name the comparison, metric, and result. Verify each number against its source and flag missing evidence. Keep the broader implications within what the results support.

Aim for one paragraph of about 150 words, subject to venue limits. Keep the move labels in the [LaTeX comments](../../skills/write-abstract/references/latex.md). In plain text, omit the labels. Offer two or three alternate openings separately unless the author wants only the abstract.

Revise in place for a project directory. Treat a single manuscript as context unless the author asks for edits. Follow its terminology and [rebuild after substantive LaTeX edits](../../rules/writing.md#trigger-rule-35).
