---
name: paper-title-writing
description: Use when naming a machine learning or artificial intelligence paper, tightening a working title before submission, or revising its claim after new results.
---

<a id="paper-title-writing"></a>

# Put the paper’s finding in its title

Give the reader a claim they could test. “An Empirical Study of Reference
Answers in Large Language Model Evaluation” names the topic. “Single
References Bias LLM Judges Against Valid Alternatives” says what changes
and for whom.

<a id="five-step-workflow"></a>
<a id="1-gather-ground-truth"></a>

## Read the result and its exceptions

Read the abstract, introduction, contributions, headline tables and figures,
and limitations or `RESULTS.md` before drafting. Record the decisive numbers
as reported, with the models, benchmarks and splits. Collect null, reversed
and inconclusive results too. Note the venue, the author’s preferred terms,
any required system name and the author’s preference about colons.

<a id="core-philosophy-falsifiable-claims-not-topic-labels"></a>
<a id="the-single-clause-mirage-archetype"></a>
<a id="direct-active-voice-and-verb-craft"></a>
<a id="2-diagnose-the-current-title-if-given"></a>

## Diagnose the working title

Give a short diagnosis on each of these five questions.

1. **Who does what?** Make the mechanism the subject of an active verb.
   Single references can *bias judges*. Judges can *reject answers* or
   *conflate agreement with correctness*. “Judges bias answers” assigns the
   action to the wrong thing. Prefer one direct verb over a causative chain
   (“make judges penalize”), a linking verb (“exhibit bias”), a verbless
   label or a passive.
2. **Can the verb be tested?** Choose a verb the result warrants, such as
   *bias*, *distort*, *corrupt*, *conflate*, *reverse*, *break* or *fail to*.
   Replace *affect*, *influence* or *hurt* with the observed effect. Cut
   *badly*, *heavily* and *significantly* as intensifiers.
3. **Does it fit in one clause?** Aim for 7–11 words. Compress a 6–8-word
   tail such as “Valid Answers That Differ from the Reference” to 2–3 words
   such as “Valid Alternatives.” Keep the author’s chosen anchors, such as
   *Bias* or *Reference Anchoring*. Use Title Case. Omit project acronyms
   such as FSC or DT. Use familiar ones such as LLM or RL only when natural
   for the venue and approved by the author.
4. **What assumption is at stake?** Name a practice readers take for granted
   and two familiar concepts it puts in tension, such as agreement and
   correctness or metric choice and scaling. Cut topic-label openings such
   as “Towards Better…” and “Investigating…”. Keep lab shorthand out of the
   title. For a question that challenges a field-wide assumption in nine
   words, see the [Schaeffer, Miranda and Koyejo example](references/examples.md#structural-exemplar-arxiv230415004).
   Borrow the structure. Reserve *Mirage* and *Emergent* for papers about
   those concepts. [Reader-facing terminology](../../rules/responses.md#trigger-rule-23)
5. **Which result invites an objection?** State the precise objection a
   reviewer could raise. Check the subject, object and downstream claims
   against the paper’s boundary conditions before drafting alternatives.

<a id="the-shock-vs-nitpick-dial-and-anti-overclaim-checks"></a>

## Narrow the claim where the evidence changes

“Against Correct Answers” includes correct answers that match the reference
and receive a boost. “Against Valid Alternatives” specifies which correct
answers lose credit. Scope the noun (*Single References*, *Single-Reference
Grading*, *Fixed Answer Keys*) before adding a hedge such as *mostly*.

Check adjacent settings in both directions. In the judge paper, listing
multiple valid answers removes the gap for listed answers. One-to-one
paraphrases also showed a null result, while structurally distinct correct
formalizations showed anchoring. The [two experiment records](references/examples.md#scoping-precision-single-references-across-multi-answer-and-1-to-1-tasks)
show why both “all reference grading fails” and “all specification tasks are
unaffected” would mislead. Likewise, an effect on open judges or training
questions cannot establish failure across frontier judges or held-out data.

<a id="3-generate-a-calibrated-portfolio"></a>

## Draft alternatives a coauthor can choose between

Give 5–7 candidates while brainstorming or three finalists for a decision.
Use a single-clause declarative when the evidence is decisive across the
tested settings. Use a pointed yes/no question when challenging an
entrenched view or when a genuine boundary condition matters. “Do Single
References Bias LLM Judges Against Valid Alternatives?” gives the reader
a test. “How Do Judges Use References?” leaves it unspecified.

| Choice | What earns its place |
|---|---|
| Max Shock | Write the strongest defensible declarative with a direct active verb in 7–10 words. |
| Best Overall / Reviewer-Proof | Use 8–11 words. Narrow the subject or object enough to answer the strongest objection. |
| Best Hook + Claim | Use a colon only if a benchmark, dataset or system must lead (e.g., “VeriBench: …”) or the author wants a memorable hook (“One Answer Key, Many Correct Answers: …”). Put one active claim after it. |
| Question or downstream impact | A question can expose the assumption. A downstream title, such as one about reinforcement learning rewards, needs co-primary evidence verified on held-out data. |

<a id="4-compare-in-a-compact-evaluation-table"></a>
<a id="5-converge-on-three-team-ready-choices"></a>

## Compare candidates and recommend three

Count a hyphenated compound such as “Single-Reference” as one word. Give
each candidate a row using these five columns.

| Candidate | Words | Voice | Core Contrast | Reviewer Nitpick Risk |
|---|---:|---|---|---|
| Single References Bias LLM Judges Against Correct Answers | 8 | Direct active | Reference agreement vs. correctness | Medium. Matching correct answers can gain credit. |

Close with the top three labeled choices, **Max Shock**, **Best Overall /
Reviewer-Proof** and **Best Hook + Claim**. Give each a 1–2 sentence rationale.
See the [complete worked comparison](references/examples.md) for the original
16-word title, rejected drafts, counts and finalist decisions.

<a id="verification-and-boundaries"></a>

## Check the wording before delivery

Recount the words, read the subject and verb aloud, test every claim against
the recorded caveats and match the terms to the abstract. Use
[scientific-terminology](../scientific-terminology/SKILL.md), the
[abstract skill](../write-abstract/SKILL.md) and the
[research writing skill](../ml-research-writing/SKILL.md).

Propose titles in chat by default. Edit the title, abstract or slides only
when asked. For a LaTeX title change, carry terminology changes through the
paper and [recompile the PDF](../../rules/writing.md#trigger-rule-35).
Start a model review only at Brando’s requested tier under
[the review rule](../../rules/safety-and-models.md#hard-rule-3).

[Skill source](https://github.com/brando90/agents-config/blob/main/skills/paper-title-writing/SKILL.md)
