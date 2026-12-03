---
name: review-paper
description: Use when reviewing a machine learning paper for a venue, giving a collaborator feedback on a draft, turning Brando’s notes into a review, or drafting a reviewer response.
---

<a id="review-paper-brandos-way-of-reviewing-an-ml-paper"></a>

# Review a machine learning paper

Give the authors a reason for your judgment and one feasible experiment that
could change it. Brando’s own advice (10-20-2026) takes precedence here.

<a id="when-to-use-this-skill"></a>

## Start with the paper or Brando’s notes

“Review this paper” can mean a conference or journal submission, a workshop
paper, or a friend’s draft. Read the paper from its link, local path or PDF.
Use the venue and form if known. Start with what you have. Without Brando’s
notes, label the review as a draft for him.

“I brain-dumped my thoughts” asks for a different edit. Keep Brando’s claims
and how strongly he feels about them. Soften the tone where needed and add
no claims of your own.

<a id="philosophy-brandos-keep-it"></a>
<a id="step-by-step-about-2-3-hours-per-paper-timebox-it"></a>

## Decide what the paper establishes

Timebox a full review to about 2–3 hours. Read the venue’s official reviewer
guide first. Use your own judgment about what makes a good paper. Venues
prize novelty, and Brando gives practical value more weight than reviewers
often do. As he puts it, “I can count the quarters in my drawer and no one
knows that, but who cares.”

1. **Write a three-line summary.** What does the paper claim, how does it test
   the claim, and what does it find? If you cannot tell after one read, say
   where the paper lost you. Flag smooth, AI-polished prose when it obscures
   the claim.
2. **Trace each claim to evidence.** Compare the title, abstract and
   conclusion with the tables. Quote the relevant table, figure or section.
   Does the metric measure the claimed effect? Look for held-out tests, strong
   and fairly tuned baselines, seeds, uncertainty intervals or error bars,
   and ablations. Give credit when the appendix reports a negative result.
3. **Name the experiment that could move your score.** Specify the data,
   baseline, comparison and result you would find persuasive. Choose
   something feasible during rebuttal. Honor that commitment if the authors
   run it and the result meets your criterion.

<a id="output-template"></a>

## Draft the review in the venue’s form

For example, the International Conference on Learning Representations asks
for summary, strengths, weaknesses, questions, rating and confidence. Use
this outline when the venue leaves the form open.

```text
Summary (3 lines): claim, test, finding.
What I like: 1–3 specific strengths.
Major issues: for each, give the evidence, why it could flip the decision,
and what would fix it.
The experiment that would change my mind: one concrete comparison.
Minor issues: one line per typo, clarity issue, formatting error or citation.
Score and confidence: give both and say what would raise the score.
```

For example, “Score 5, confidence 3. I would go to 6 if the baseline is
retuned and the result holds across 3 seeds.”

<a id="rules-for-the-agent-using-this-skill"></a>

## Return a private draft

Read it once as the author. Open with a genuine strength and state problems
plainly. Cut sarcasm, guesses about motives and filler such as “delve” or
“robust framework.” The author should be able to read it in a few minutes.

Run code or experiments only if Brando asks. Say which checks you did not
perform. Keep unpublished submissions private and return the draft to Brando
for submission. If an author later omits an agreed change from the
camera-ready paper, such as narrowing the title, escalate to the area chair
or program chairs. Reserve that step for a broken promise.
