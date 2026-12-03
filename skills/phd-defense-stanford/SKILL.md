---
name: phd-defense-stanford
description: Use when outlining a Stanford CS PhD defense, turning several papers into one thesis talk, explaining the gap between a benchmark score and a capability claim on a slide, or revising a defense in Anka’s or Michael’s style.
---

# Give one defense across several papers

Start with the question the committee should be able to answer at the end.
Write the candidate’s answer in one sentence. Keep an approved thesis intact.

## Give the audience a reason to care

Put one decision on screen. What would someone do if they believed the claim?
Show the evidence they have. Pause where two plausible explanations still fit.
That ambiguity gives the audience a reason to follow the first study.

## Show where the papers fit

Draw one map of the open questions. Name each part for the question it answers.
Show the conclusions early enough for a listener to know what to listen for.
At each handoff, return to the same map, mark what the last study settled,
and highlight the question it left open. A paper title can sit in the citation.

If two papers answer the same question, show their evidence together.
If a paper supplies the measurement needed for the next study, show what
became measurable and go straight to the study that uses it.

## Walk through the hardest inference

Use the [defense examples](references/examples.md) to choose between a
recurring map and a stepwise reveal.
Keep the example, axes and labels in place across clicks. Give each click
a spoken purpose. Let the audience predict the outcome before revealing it.

Show the comparison that distinguishes the explanations. State the strongest
claim the evidence supports and the condition under which it could fail.
Keep a caveat in the main talk if moving it to backup would change that claim.

## Make the evidence gap visible

Read [Brando’s slides 5 and 6 with commentary](references/evidence-vs-inference.md)
when a score invites a broader claim. **Construct validity** asks how much
the score supports that particular inference. Title the slide with the
inference as a question. Keep the title and sources visible from the start.

1. **Quote the claim.** Check the original opening against the methods.
   Attribute the author’s words. Let listeners form their own expectation.
2. **Show the inference.** Reveal the left card (benchmark score B), arrow
   and right card (capability C) together. Say how an answer was chosen
   or graded. Ask what the audience expects on a new problem.
3. **Show why the distinction matters.** In the gray strip, name what
   changed, what stayed fixed and the consequence in familiar units.
   If the claim is about rank, show what happened to the lead. Keep the
   population and any change of study next to the number.
4. **Name the missing test.** End in red with a question that says who
   or what to compare and under which conditions. Use the speaker notes
   to say which part of that question the next chapter actually tests.

Cover the gray strip. What might the audience assume? Reveal it. What
should they reconsider, and why? If the answer is just another number,
rewrite the strip. Make the consequence clear to someone who has never
taken the exam or seen the leaderboard.

## Match the human-checked opening

In Brando’s defense, inspect slides 1–4 in Motion before editing. The title
slide is static. Slides 2–4 use native **Appear** object animations. Keep
the title and sources visible at entry. Leave the slide transition at None.

Use one **On click** per step above. Group backgrounds with their text
or use **With previous** for objects that appear together. Keep the cards
in place across [slide 5](references/slide-5-aime.png) and
[slide 6](references/slide-6-swe-bench.png) so listeners can reuse the layout.
When revising a live example, keep the original with its notes and effects
as a skipped slide until Brando accepts the revision.

Play from the opening frame through every click after saving. Check that
no empty cards, stray arrows or unqualified numbers appear early. Static
exports cannot show timing. If the editing tool lacks animation controls,
use the editor’s Motion panel and verify playback before calling it done.

## Rehearse the ending first

Return to the opening decision. What can the listener now decide, and what
remains uncertain? Leave the answered map on screen for questions. Put the
backup slides after it, titled with the questions they answer.

Time a spoken run. Count a sequence of reveals as one explanation and time
all its clicks. If it runs long, cut a secondary example before cutting the
comparison that makes the thesis credible.

For an outline, stop at the requested outline. For a deck, use
[phd-defense-slides](../phd-defense-slides/SKILL.md) for templates, live edits,
visual checks and delivery. The defense time and the existing deck govern
length here. The short paper-talk slide count does not apply.
