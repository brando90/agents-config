---
name: write-abstract
description: Use when drafting or revising a machine learning paper abstract from notes, evidence, or a manuscript.
---

# Write a research abstract

Start with the working title, the author’s notes, and the strongest result. What can readers now explain or do?

## Sketch the six moves

Follow the [six-move recipe](https://docs.google.com/presentation/d/1XoQ24_KofQUOeSxLE_lNVjYAw0lMtsm9spF6ertwL7s/edit#slide=id.g2dc59faafd3_0_189). Allow 1–2 sentences per move in the abstract and a paragraph per move in the introduction. Aim for one abstract paragraph of about 150 words, subject to venue limits.

1. **Motivate the problem.** What fails or puzzles you, and why does it matter?
2. **State the prior assumption.** What does the closest prior work take for granted?
3. **Offer the alternative.** What do you propose or show instead?
4. **Make the alternative from move 3 concrete.** What did you build, model, or measure? Describe the method, benchmark, metric, or analysis you used.
5. **Give the evidence.** State the comparison, setting, metric, and finding. Give decisive values when available and verify each at its source.
6. **Broader Implications.** What do these findings mean for research or practice? Keep the conclusion within the scope of the evidence. Brando favors closing with a short list of concrete contributions.

In [Michael Bernstein’s Stanford CS197 course](https://web.stanford.edu/class/cs197/lectures/cs197-02-research-contribution.pdf#page=9), the *bit flip* is **2 → 3**. Move 2 names the prior assumption. Move 3 states your alternative.

## Draft from the comments

Write one blunt `%` comment per move, directly above the sentence it guides. Keep the labels in the source so only the prose appears in the PDF. This pair comes from the [Mirage teaching rewrite](https://docs.google.com/presentation/d/1XoQ24_KofQUOeSxLE_lNVjYAw0lMtsm9spF6ertwL7s/edit#slide=id.h7231e03a7955545c_0_0).

```tex
% CS197 move 3: alternative (flip the bit) -- Same answers, different metric. Where did the jump go?
We show that rescoring fixed model outputs can turn a sharp jump into a smooth trend.
```

For the AI writing pass, turn each note into a precise, active-voice sentence. Preserve the claim’s scope and check each sentence against the evidence. Flag gaps. See the [complete LaTeX example](../../skills/write-abstract/references/latex.md).

Read it aloud. Could a colleague tell what you did and what you found? For active voice, see the [published Mirage abstract](https://arxiv.org/abs/2304.15004).

Revise in place for a project directory. A single manuscript is context unless the author asks for edits. Follow its terminology and [rebuild after substantive LaTeX edits](../../rules/writing.md#trigger-rule-35). Return the draft or edit summary with two or three alternate openings (failure, comparison, or question).
