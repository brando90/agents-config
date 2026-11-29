---
name: paper-title-writing
description: Use when naming a machine learning (ML) or artificial intelligence (AI) research paper, critiquing or tightening a working title, calibrating title boldness against caveats before submission, or renaming a paper after new results.
---

# Paper title writing

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/paper-title-writing/SKILL.md>

**TLDR:** (Too long; didn't read.) Write falsifiable, single-clause, direct-active titles (`7–11` words, no-colon default) for Machine Learning (ML) and Artificial Intelligence (AI) papers, calibrated against verified results and boundary conditions so the claim hits hard without inviting reviewer nitpicks.

Pair this skill with [scientific-terminology](../scientific-terminology/SKILL.md) (one term per concept across title, abstract, and headings), [write-abstract](../../writing/ml_research/write-abstract.md), and [ml_research_writing](../../writing/ml_research/ml_research_writing.md). For the structural benchmark breakdown and the full `judge-reference-anchoring` evolution, read [worked examples](references/examples.md).

## Core philosophy: falsifiable claims, not topic labels

A paper title at top ML and AI venues — Conference on Neural Information Processing Systems (NeurIPS), International Conference on Machine Learning (ICML), International Conference on Learning Representations (ICLR), Association for the Advancement of Artificial Intelligence (AAAI), and Conference on Language Modeling (COLM) — is the paper's sharpest **falsifiable scientific claim**, not a library catalog label. Readers and Area Chairs (ACs) scan hundreds of submissions; a title that names only a topic wastes the highest-leverage line in the paper.

- **Kill topic labels:** cut openings like *"A Study of X in Y"*, *"Towards Better Z"*, *"Investigating..."*, *"Understanding..."*, *"On the Role of..."*, and *"Exploring..."*.
- **State what breaks, flips, or holds:** name the specific mechanism or evaluation default (such as single-reference Large Language Model (LLM) grading) and what it does to the target quantity.
- **No internal jargon:** never leak course or lab planning shorthand (*bit flip*, *north star*, *killer demo*) into a title ([Trigger Rule 23](../../rules/responses.md#trigger-rule-23)).

> ❌️ `An Empirical Study of Reference Answers in Large Language Model Evaluation`
> ✅ `Single References Bias LLM Judges Against Valid Alternatives`

## The single-clause "Mirage" archetype

Use *Are Emergent Abilities of Large Language Models a Mirage?* (Schaeffer, Miranda, and Koyejo, NeurIPS 2023, <https://arxiv.org/abs/2304.15004>) as the **structural benchmark** — never as a vocabulary template. Copy its geometry, **never** reuse the words *Mirage* or *Emergent* in unrelated papers ([structural breakdown](references/examples.md#structural-exemplar-arxiv230415004)).

- **Default to NO colon (`7–11` words):** pack the entire tension into one unified clause where every word carries grammatical load. Two-part colon titles dilute momentum and invite 16-word sprawl.
- **When a colon earns its place:** use `:` only when (a) a named benchmark, dataset, or system must lead (`VeriBench: ...`), or (b) the author explicitly preserves a memorable conceptual hook paired with one concrete active claim (`One Answer Key, Many Correct Answers: ...`). Never put two claims after a colon.
- **Attack a sacred default + collide two familiar concepts:** name an unquestioned community practice (grading against a single answer key; reading nonlinear metrics as phase shifts) and place two familiar concepts in unsettling tension (*Agreement* vs. *Correctness*, *Metric Choice* vs. *Scaling*).
- **Choose Declarative vs. Question deliberately:**
  - **Declarative** (`Single References Bias LLM Judges Against Correct Answers`) hits hardest when causal or empirical evidence is decisive across tested settings.
  - **Question** (`Do [Subject] [Active Verb]...?`) fits when challenging an entrenched community paradigm or when genuine caveats and boundary conditions need both punch and scientific cover. Never use a vague open-ended question (*"How Do Judges Use References?"*).

> ❌️ `Are Biased LLM Judges a Mirage in Reinforcement Learning?` (cliché copycat vocabulary)
> ✅ `Do Single References Bias LLM Judges Against Valid Alternatives?` (structural transfer: one clause, sacred default challenged, active verb)

## Direct active voice and verb craft

Rank every candidate against this strict syntactic hierarchy before showing it to the author:

1. **Direct active (target):** `[Causal Mechanism / System] + [Sharp Transitive Verb] + [Object] + [Contrast]` — *Single References Bias LLM Judges Against Valid Alternatives*.
2. **Avoid causative chains:** *Single References Make LLM Judges Penalize...* or *...Cause Judges to Reject...* — wastes two verb slots and softens impact.
3. **Avoid weak state or linking verbs:** *LLM Judges Exhibit Reference Bias* or *...Suffer from Anchoring* — static diagnosis instead of active mechanism.
4. **Cut verbless noun phrases and passives:** *Reference Anchoring in LLM Judges* or *Valid Answers Are Penalized by Judges* — hides agency completely.

Apply four craft rules inside direct active voice:

- **Pin grammatical agency to the causal mechanism:** with transitive verbs like *bias*, *corrupt*, or *distort*, make the **mechanism** the subject (*Single References Bias LLM Judges...*), **not** the victim or instrument (*LLM Judges Bias Valid Answers* is semantically backwards — judges do not bias answers). If the **model or judge** is the subject, pair it with a verb the system actually performs: *conflate* (*Single-Reference LLM Judges Conflate Agreement with Correctness*), *mistake X for Y*, *grade X over Y*, or *reject*.
- **Use sharp falsifiable verbs, never informal intensifiers:** prefer *bias*, *corrupt*, *distort*, *conflate*, *reverse*, *break*, or *fail to* over mild verbs (*penalize*, *affect*, *impact*, *influence*, *hurt*) and cut conversational or vague intensifiers (*badly*, *severely*, *heavily*, *very*, *significantly*).
- **Compress trailing clauses:** replace 6–8 word relative-clause tails (*...Valid Answers That Differ from the Reference*) with 2–3 tight words (*...Valid Alternatives*, *...Correct Answers*). Titles lose force when the final four words explain the noun.
- **Honor author anchors and terminology rules:** preserve author-chosen anchor terms (*Bias*, *Reference Anchoring*) while fixing syntax around them. Follow [scientific-terminology](../scientific-terminology/SKILL.md): one term per concept, Title Case, and **no niche or newly coined acronyms in the title** (avoid project codes like Formal Specification Coverage (`FSC`) or Differential Testing (`DT`) in titles; use universally standard initialisms like `LLM` or Reinforcement Learning (`RL`) only when natural for the venue and approved by the author).

> ❌️ `LLM Judges Badly Bias Valid Answers That Differ from the Reference` (inverted subject agency, informal *Badly*, 7-word tail bloat)
> ✅ `Single References Bias LLM Judges Against Valid Alternatives` (mechanism as subject, sharp verb *Bias*, 2-word tail, 8 words)

## The shock-vs.-nitpick dial and anti-overclaim checks

Adversarial reviewers attack any gap between a sweeping title and a conditional result. Check every caveat, boundary condition, and null or inconclusive table entry *before* drafting candidates.

- **Scope with surgical noun modifiers, never hedging adverbs:** narrow the subject noun (*Single References*, *Single-Reference Grading*, *Fixed Answer Keys*) instead of inserting weak adverbs (*largely*, *mostly*, *often*, *sometimes*, *can*).
- **Turn the object phrase to set the Shock-vs.-Nitpick dial:**
  - **Max Shock:** `...Against Correct Answers` — maximum visceral punch in 8 words, carrying a known nitpick if *matching* correct answers receive a boost while *differing* correct answers lose credit.
  - **Reviewer-Proof Precision:** `...Against Valid Alternatives`, `...Against Other Correct Answers`, or `...Toward Agreement Over Correctness` — closes the matching-answer nitpick with zero loss of active force.
- **Check adjacent mechanisms so scoping protects both directions:** in `~/judge-reference-anchoring`, scoping to *Single References* accurately protects against multi-reference answer lists (which eliminate the gap for listed answers) **and** 1-to-1 paraphrased equivalence checks (null in `~/judge-reference-anchoring/experiments/01_vb_fsc_judge_anchoring/`, VeriBench FSC `no DT`), without falsely claiming all specification tasks are null (real structurally distinct `5/5` formalizations in `~/judge-reference-anchoring/experiments/04_vb_fsc_human_rated_frontier_anchoring_start_29Nov2026/`, `no DT`, **do** anchor at `+0.639` to `+0.697` across frontier judges; see [the scoping check](references/examples.md#scoping-precision-single-references-across-multi-answer-and-1-to-1-tasks)).
- **Never overclaim downstream scope:** if an effect holds on open judges or training questions rather than uniformly across frontier judges or held-out splits, do not assert universal failure in a declarative main title.

> ❌️ `References Mostly Corrupt LLM Judges and Ruin RL Training` (hedging adverb *Mostly*, false attack on multi-reference/gold utility, overclaimed RL scope)
> ✅ `Single-Reference Grading Biases LLM Judges Toward Agreement Over Correctness` (surgical subject scope, exact conceptual tension, 9 words)

## Five-step workflow

Run these five steps in order whenever creating, diagnosing, or revising a paper title.

### 1. Gather ground truth

Read the paper's actual abstract, introduction, contribution list, headline tables/figures, and limitations or `RESULTS.md` files before proposing a single word. Extract:
- **Decisive empirical numbers** and their exact scope (models, benchmarks, splits).
- **Null, reversed, or inconclusive conditions** (e.g., frontier vs. open-weight differences, training vs. held-out limits, 1-to-1 paraphrase vs. distinct valid solutions).
- **Target venue and author constraints** (must-keep anchor words, system name, colon preference).

Never invent, round up, or guess a paper statistic.

### 2. Diagnose the current title (if given)

Critique the working title across **five dimensions** in tight bullets:
1. **Voice and agency:** direct active vs. causative/linking/passive, and whether the subject truly performs the verb.
2. **Verb strength and register:** sharp falsifiable verb vs. mild (*penalize*, *affect*) or informal (*badly*, *heavily*) wording.
3. **Word count and tail bloat:** distance from the `7–11` word single-clause target; colon overhead; trailing `that/which` clauses.
4. **Conceptual friction:** what sacred field default is challenged and which two concepts collide.
5. **Scope and nitpick risk:** exact rebuttal attack an adversarial reviewer will raise from the paper's caveats.

### 3. Generate a calibrated portfolio

Produce **`3` finalists** when converging for a coauthor decision, or **`5–7` candidates** during open brainstorming:
- **Option A — Max Shock (Single-Clause Declarative):** no colon, direct active voice, `7–10` words, punchiest defensible object phrase.
- **Option B — Max Scientific Precision / Reviewer-Proof:** no colon, direct active voice, `8–11` words, surgical subject modifier + airtight object or tension phrase.
- **Option C — Upgraded Hook + Claim (Colon Format):** preserves a required benchmark name or memorable author hook before `:`, paired with a compressed direct-active claim after `:`.
- **Optional Option D (Question) or Option E (Downstream Impact):** add a `Do [Subject] [Active Verb]...?` question when paradigm friction or caveats warrant cover, or a downstream-impact title (e.g., RL rewards) only when the downstream evidence is co-primary and held-out verified.

### 4. Compare in a compact evaluation table

Present candidates side by side using these exact five columns (count hyphenated compounds like `Single-Reference` as 1 word):

| Candidate | Words | Voice | Core Contrast | Reviewer Nitpick Risk |
|---|---:|---|---|---|
| `<Title A>` | 8 | Direct active | `<X vs. Y>` | `<Low/Med + specific angle>` |

### 5. Converge on three team-ready choices

Close with the **top 3 labeled recommendations** (**Max Shock**, **Best Overall / Reviewer-Proof**, **Best Hook + Claim**), giving a 1–2 sentence rationale for each so coauthors can pick their preferred point on the boldness-precision curve in one read.

## Verification and boundaries

- **Deterministic checks (always):** verify exact word counts, test subject–verb agency aloud, confirm zero unverified claims against the paper's caveats, and check term alignment with the abstract under [scientific-terminology](../scientific-terminology/SKILL.md).
- **No auto-triggered model quality assurance (QA):** following [Hard Rule 3](../../rules/safety-and-models.md#hard-rule-3), running this skill never starts a model-reviewer QA pass on its own; run model QA only when Brando explicitly requests a tier (`light QA`, `mid QA` / `qa`, or `mega QA`).
- **Edit scope:** propose title candidates in chat by default. Modify `.tex` `\title{...}` blocks, abstracts, or slide decks only when asked; when updating a `.tex` title across a repository, propagate terminology cleanly ([scientific-terminology](../scientific-terminology/SKILL.md)) and recompile fresh Portable Document Format (PDF) files per [Trigger Rule 35](../../rules/writing.md#trigger-rule-35).
