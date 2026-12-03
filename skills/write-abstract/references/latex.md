# Draft an abstract in LaTeX comments

Write what you really mean after each `%`. A comment can be informal, skeptical, or still a question. Keep one finished sentence per source line, with its comment immediately above. Leave out blank lines inside a single-paragraph abstract.

## Worked example

This is a teaching rewrite of [Are Emergent Abilities of Large Language Models a Mirage?](https://arxiv.org/abs/2304.15004). The [paper walkthrough](https://docs.google.com/presentation/d/1XoQ24_KofQUOeSxLE_lNVjYAw0lMtsm9spF6ertwL7s/edit#slide=id.g2dc59faafd3_0_206) shows the published wording. The drafting slides pair each LaTeX comment with sample prose for [moves 1–3](https://docs.google.com/presentation/d/1XoQ24_KofQUOeSxLE_lNVjYAw0lMtsm9spF6ertwL7s/edit#slide=id.h7231e03a7955545c_0_0) and [moves 4–6](https://docs.google.com/presentation/d/1XoQ24_KofQUOeSxLE_lNVjYAw0lMtsm9spF6ertwL7s/edit#slide=id.mirage_latex_moves_4_5_6).

```tex
\begin{abstract}
% CS197 move 1: problem -- If a score jumps without warning, how can we predict what a larger model will do?
On some tasks, language model scores rise so abruptly with scale that it is hard to predict when performance will improve.
% CS197 move 2: prior assumption (the bit) -- A jump in the score must mean a new ability kicked in.
Prior work interprets sharp gains at larger model sizes as evidence of new abilities.
% CS197 move 3: alternative (flip the bit) -- Same answers, different metric. Where did the jump go?
We show that rescoring fixed model outputs can turn a sharp jump into a smooth trend.
% CS197 move 4: method -- Spell out how the scoring rule could produce that curve.
We model how a discontinuous scoring rule can turn gradual changes in model behavior into abrupt changes in the reported score.
% CS197 move 5a: evidence -- Did the predictions hold? Counts from arXiv:2304.15004, abstract.
We confirm three predictions about metric choice with the InstructGPT/GPT-3 family and two more in a meta-analysis of BIG-Bench tasks.
% CS197 move 5b: evidence -- Can we make this happen on vision tasks too?
We also produce apparent jumps on vision tasks by changing the metric.
% CS197 move 6: Broader Implications -- A jump alone cannot tell us what changed inside the model.
These findings give researchers a reason to test whether an apparent ability persists under other scoring rules before attributing it to scale.
\end{abstract}
```

## Revise without losing the claim

A useful AI prompt is “Draft a sentence under each comment in active scientific prose. Keep my meaning and qualifications. Flag anything the evidence does not establish.” If the result sounds stronger than the note or the evidence, narrow it. When editing an existing LaTeX abstract, add any missing move comments and update them if the claim changes. Keep course terms in the comments.

For a move that takes two sentences, use distinct labels such as `4a` and `4b`. In Mirage, move 3 proposes that the scoring rule can produce the apparent jump. Move 4 describes the mathematical model of that effect. Move 5 reports what happened in the tests. In a real manuscript, record the table, figure, or run behind each number in its comment.
