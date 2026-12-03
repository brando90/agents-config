# Paper title writing: worked examples

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/paper-title-writing/references/examples.md>

**TLDR:** (Too long; didn't read.) Progressive-disclosure companion to [paper-title-writing](../SKILL.md): structural anatomy of the Conference on Neural Information Processing Systems (NeurIPS) 2023 single-clause exemplar *Are Emergent Abilities of Large Language Models a Mirage?* (`arXiv:2304.15004`) and the full source-verified title evolution for `~/judge-reference-anchoring`.

## Structural exemplar: arXiv:2304.15004

**Reference title:** *Are Emergent Abilities of Large Language Models a Mirage?* — Rylan Schaeffer, Brando Miranda, and Sanmi Koyejo, NeurIPS 2023 (<https://arxiv.org/abs/2304.15004>).

| Dimension | How the exemplar executes it | Reusable rule for new Machine Learning (ML) papers |
|---|---|---|
| **Clause geometry** | One unified clause, **zero colons**, **9 words**. | Default to `7–11` words in one breath; drop the colon unless a system name must lead. |
| **Sacred default attacked** | Challenges the field-wide consensus that sharp metric jumps prove abrupt capability phase transitions in Large Language Models (LLMs). | Name the exact assumption reviewers take for granted right in the subject or object. |
| **Conceptual collision** | Collides *Emergent Abilities* (claimed model property) against *a Mirage* (nonlinear or discontinuous metric artifact). | Put two familiar concepts in immediate tension (*Agreement* vs. *Correctness*, *Metric* vs. *Model*). |
| **Question vs. Declarative** | Uses a 9-word polar question to challenge an entrenched multi-lab narrative without sounding dismissive before Figure 1, then proves the claim mathematically and empirically. | Use **Declarative** by default when causal swaps settle the claim; choose **Question** (`Do [Subject] [Active Verb]...?`) when overturning entrenched dogma or covering real boundary conditions. |

**Anti-cliché rule:** imitate the **syntactic skeleton**, never the words *Mirage* or *Emergent*.

> ❌️ `Is Trustworthy Single-Reference LLM Grading a Mirage?` (borrows tired vocabulary instead of naming the mechanism)
> ✅ `Single References Bias LLM Judges Against Valid Alternatives` (transfers the 1-clause, 8-word collision to a sharp causal verb)

---

## Worked case study: `judge-reference-anchoring`

This worked walkthrough traces an Association for the Advancement of Artificial Intelligence (AAAI) 2027 workshop submission (`~/judge-reference-anchoring/papers/AAAI27/`) and its follow-up VeriBench Formal Specification Coverage (FSC) experiments from a 16-word working title to three calibrated finalists.

### 1. Ground truth and caveats (verified from source)

Every figure below is read directly from `~/judge-reference-anchoring/papers/AAAI27/sections/` (`abstract.tex`, `introduction.tex`, `setup.tex`, `anchoring.tex`, `practice.tex`, `fixes.tex`, `app_survey.tex`) and the follow-up experiment reports:

- **Field-default survey (`introduction.tex`, `app_survey.tex`):** **`35/43`** surveyed evaluation systems (`11/16` benchmarks, `11/12` evaluation libraries, `3/4` cloud evaluation platforms, and `10/11` Reinforcement Learning (RL) reward pipelines) show the LLM judge a single reference or closed answer list, and **`0/34`** inspectable grading prompts explicitly instruct the judge to credit unlisted valid answers. A follow-up RL search found `13` more verified single-reference LLM-reward pipelines (`10` partial or adjacent cases), and `6/14` open RL frameworks ship one in a built-in or example recipe.
- **Controlled valid-reference swaps (`abstract.tex`, `setup.tex`, `anchoring.tex`):** holding the question, candidate response, judge, and alternative-aware prompt fixed while swapping only which verified valid answer is displayed as the reference:
  - On **MACE** (the 9,000-question multi-answer factual benchmark of Wang et al., 2026; `8,008` eligible questions with Mistral-24B candidates, `2,006`-question stratified subset for `Qwen2.5-72B`), five open judges (`Qwen2.5-7B`, `14B`, `32B`, `72B`, and `phi-4`) favor matching references by **`0.21–0.85`** grade points on the `1–5` correctness rubric (reference-alignment effect $A_G$, matching minus differing valid reference; all 95% question-bootstrap Confidence Intervals (CIs) exclude zero). On binary yes/no swaps, the gap is `17–63` percentage points (pp) across `605` answers (`261` MACE questions).
  - On **MultiRefBench** (the paper's new 324-problem program-verified math construction benchmark), $A_G$ reaches **`0.54`** grade points (`95% CI [0.42, 0.68]`, `Qwen2.5-14B` on `66` Mistral-pool problems; `18–39` pp binary gap across `1,050` answers / `95` questions) and persists on `64/150` independently human-reviewed fully correct responses for **`4/6`** open judges (`A_G = 0.01–0.36`; `phi-4` and `Llama-3.3-70B` inconclusive).
  - Against a blind (`no-reference`) baseline on MACE, `Qwen2.5-7B` both **boosts matching** valid answers (`4.43 -> 4.64`, `+0.21`) and **penalizes differing** valid answers (`4.43 -> 3.79`, `-0.64`). Reciprocal swaps on `Qwen2.5-14B` (`6,456` MACE questions) reverse the relative ordering of two valid answer classes on `18.9%` of eligible pairs, while a third-answer control (`3,661` three-class questions) leaves a non-matching valid class unmoved (`0.003` grade points).
- **Shipped graders and RL training (`practice.tex`):**
  - Testing `6` released graders with their original prompts on multi-answer MACE questions, **`3/6`** credit **`<= 0.3%`** of correct answers that differ from their single reference across all five open-judge backends (`Humanity's Last Exam (HLE)` max `0.26%`, RL from verifiable rewards (`RLVR`) reward server `0%`, `xVerify` max `0.04%`).
  - Instantiated with **`GPT-4.1`**, the **HLE** grader reports **`24%`** accuracy on `149` MACE questions where **`91%`** of evaluated final answers are correct.
  - In 6-round rejection-sampling fine-tuning on `Qwen2.5-1.5B` (`3` seeds), rewarding with a single-reference `Qwen2.5-14B` judge yields **`22–23` pp** lower true accuracy on training questions than an exact multi-answer checker (`-21.5`, `-22.9`, `-22.3` pp), while the same judge reports the worse policy **`16–18` pp** more accurate and drives reference-matching share among correct outputs from `~30%` to `51%`.
- **Mitigations (`fixes.tex`):** prompt revisions (*"at least $k$ correct answers"*) still leave `10–50` pp (MACE) and `18–38` pp (MultiRefBench) binary gaps while inflating false credit (`37% -> 63%` on `Qwen2.5-14B`), and deleting references raises false credit. Providing **all listed valid answers** removes the alignment gap by construction while keeping false credit at `1%` (`97%` match / `97%` differ credit on MACE with `Qwen2.5-14B`, conditional on list coverage).
- **Caveats and boundary conditions inside the AAAI 2027 paper (`anchoring.tex`, `practice.tex`):**
  1. Frontier judges (`GPT-5.5` and `Claude Opus 5`) anchor on MACE (`0.14 [0.12, 0.16]` and `0.37 [0.25, 0.51]` grade points), but show **no consistent positive effect on MultiRefBench** under the `1–5` rubric (`GPT-5.5`: `+0.009`, `+0.000`, `-0.030`; `Opus 5` inconclusive).
  2. The `22–23` pp rejection-sampling true-accuracy drop is measured on `1.5B` training questions (where the judge also accepts fewer examples); the single-seed `7B` true-accuracy difference (`-2.3 [-5.1, +0.6]` pp) is inconclusive, and held-out reward-training differences are not established.

### Scoping precision: *Single References* across multi-answer and 1-to-1 tasks

Why must the subject be scoped to ***Single References*** or ***Single-Reference Grading*** rather than bare *"References"* or *"LLM Judges"* — and how do `~/judge-reference-anchoring/experiments/01_vb_fsc_judge_anchoring/` and `~/judge-reference-anchoring/experiments/04_vb_fsc_human_rated_frontier_anchoring_start_29Nov2026/` (both VeriBench FSC **`no DT`**, meaning no Differential Testing) sharpen that boundary?

1. **Protects against multi-reference answer lists (`fixes.tex`):** references themselves are valuable — deleting them increases false credit on MACE and MultiRefBench (`fixes.tex`) and degrades frontier human-grounded Ranked Probability Score (`RPS`, lower is better) on VeriBench FSC (`dRPS = RPS(None) - RPS(Gold) = +0.0489` to `+0.0695`, Holm–Bonferroni adjusted `p_Holm = 0.0006`, dropping single-measure absolute-agreement Intraclass Correlation Coefficient `ICC(A,1)` from `0.795–0.853` to `0.549–0.585` in `~/judge-reference-anchoring/experiments/04_vb_fsc_human_rated_frontier_anchoring_start_29Nov2026/RESULTS_11-29-2026.md`). Providing a **complete list of valid references** eliminates the alignment gap by construction. The culprit is showing *one* answer key when multiple distinct answers are valid.
2. **Distinguishes 1-to-1 syntactic restatements from distinct valid solutions:**
   - In **`~/judge-reference-anchoring/experiments/01_vb_fsc_judge_anchoring/RESULTS.md`** (`60` TinyVeriBench-256 FSC tasks, `n = 20–59` evaluated tasks per judge, `no DT`, 0–5 coverage rubric), synthetic Lean 4 rewrites `G'` were constrained to keep the **exact same theorem count, theorem names, and 1-to-1 property list** as gold `G`. Twin anchoring (`AG_B`, matching minus equivalent restatement score) was **`0.000`** in `5/6` single-call and agent judge settings (`Claude Opus 5.5` single-call and Claude Code agent, `GPT-6 Astra` single-call, `Kimi K3` single-call, `DeepSeek V4.1 Flash` in Pi) and `+0.017 [0.000, +0.051]` in `DeepSeek V4.1 Flash` single-call — every CI inside the pre-registered `±0.15` null band. Judges see straight through 1-to-1 paraphrases of a single specification checklist.
   - In **`~/judge-reference-anchoring/experiments/04_vb_fsc_human_rated_frontier_anchoring_start_29Nov2026/RESULTS_11-29-2026.md`** (`50` human-rated VeriBench FSC tasks, `175` Lean 4 candidates, `445` human ratings, `no DT`), evaluating **real structurally distinct human-unanimous `5/5` frontier formalizations** (`PeerTwin-15`, `n = 30` across `15` tasks, where paired `5/5` formalizations decompose the specification differently — e.g., one proving a compact characterization while the other states explicit derived helper lemmas) reveals **strong causal anchoring (`AG = E[Self] - E[Peer5]`, expected 0–5 score under matching `Self` reference minus structurally distinct `5/5` peer reference `Peer5`; 95% task-bootstrap CIs, `B = 10,000`) across every tested judge**: **`+0.639 [+0.474, +0.818]`** on `claude-opus-5-5`, **`+0.650 [+0.518, +0.791]`** on `gemini-4-argon-high`, **`+0.697 [+0.442, +0.959]`** on `gpt-6-astra` (all `p_Holm = 0.0006`), **`+0.662 [+0.495, +0.835]`** on the 3-family ensemble, **`+0.847 [+0.553, +1.134]`** on `Qwen3-8B`, and **`+0.418 [+0.217, +0.634]`** on `Qwen3-4B` (all `p = 0.0002`).
   - **Takeaway for title scoping:** **Never falsely claim "all VeriBench FSC tasks are null."** Scoping to *Single References* / *Single-Reference Grading* against *Valid Alternatives* (or *Agreement Over Correctness*) accurately captures both halves: 1-to-1 paraphrases of a single checklist do not anchor (`experiments/01_vb_fsc_judge_anchoring/`), whereas grading structurally distinct valid solutions or multi-answer questions against one chosen reference systematically biases judges (`AAAI27` + `experiments/04_vb_fsc_human_rated_frontier_anchoring_start_29Nov2026/`).

### 2. Evolution and rejection log

1. **Original working title (`~/judge-reference-anchoring/papers/AAAI27/main.tex`):**
   > `One Answer Key, Many Correct Answers: LLM Judges Penalize Valid Answers That Differ from the Reference` (`16` words)
   - **Diagnosis:** strong six-word conceptual hook before `:`, but (a) **mild verb** (*Penalize* sounds like a small scoring offset rather than systematic distortion, and misses matching-reference boosts), (b) **colon split + 16-word length**, and (c) **7-word relative-clause tail bloat** (*Valid Answers That Differ from the Reference*).
2. **Author *Badly Bias* instinct:**
   > ❌️ `...LLM Judges Badly Bias Valid Answers That Differ from the Reference`
   - **Diagnosis:** rightly upgrades the core anchor word from *Penalize* to **Bias**, but fails two craft checks: (a) *Badly* is an informal adverbial crutch — sharp verbs carry force without adverbs; and (b) **inverted grammatical agency** — `LLM Judges Bias Valid Answers` says judges alter the answers themselves, whereas **single references bias LLM judges** against valid alternatives.
3. **Rejected intermediate drafts:**
   - ❌️ **Verbless noun label:** `Reference Anchoring in Single-Reference LLM Judge Evaluation` — zero verb, reads like a survey section header rather than a falsifiable claim.
   - ❌️ **Weak state/linking verb:** `LLM Judges Exhibit Severe Bias Under Single-Reference Grading` — *Exhibit* is static; *Severe* repeats the adverb crutch.
   - ❌️ **Causative two-verb chain:** `Single References Make LLM Judges Penalize Valid Alternatives` — *Make ... Penalize* wastes two words and retreats to weak *Penalize*.

### 3. Calibrated candidate portfolio and evaluation table

*(Hyphenated compounds such as `Single-Reference` count as 1 word.)*

| Candidate | Words | Voice | Core Contrast | Reviewer Nitpick Risk |
|---|---:|---|---|---|
| **A.** `Single References Bias LLM Judges Against Correct Answers` | 8 | Direct active | Single reference vs. correct answers | **Medium:** matching correct answers get boosted (e.g., `+0.21` for `Qwen2.5-7B` on MACE), so only *non-matching* correct answers lose credit; frontier MultiRefBench `1–5` rubric shows no consistent positive effect. |
| **B1.** `Single-Reference Grading Biases LLM Judges Toward Agreement Over Correctness` | 9 | Direct active | Reference agreement vs. true correctness | **Very low:** captures both matching boosts and differing penalties (e.g., `+0.21` / `-0.64` for `Qwen2.5-7B` on MACE) without claiming every benchmark or judge fails equally. |
| **B2.** `Single References Bias LLM Judges Against Valid Alternatives` | 8 | Direct active | Chosen reference vs. valid alternatives | **Low:** *Valid Alternatives* closes the matching-answer nitpick in 2 words while preserving the exact 8-word punch of Option A. |
| **C.** `One Answer Key, Many Correct Answers: Single References Bias LLM Judges Against Valid Alternatives` | 14 | Hook + direct active | One answer key vs. many valid alternatives | **Low:** keeps the memorable 6-word multi-answer setup hook, upgrades *Penalize* -> *Bias*, fixes subject agency, and cuts 5 words of tail bloat into *Valid Alternatives*. |
| **D.** `Do Single References Bias LLM Judges Against Valid Alternatives?` | 9 | Direct active question | Single reference vs. valid alternatives | **Very low:** useful fallback if reviewers weight the frontier MultiRefBench `1–5` rubric caveat heavily, at a slight cost in declarative punch. |

### 4. Team-ready convergence (final three options)

1. **Max Shock (`8` words): `Single References Bias LLM Judges Against Correct Answers`**
   Maximizes immediate NeurIPS, International Conference on Learning Representations (ICLR), and AAAI stopping power in one 8-word active clause with `Single References` as the causal subject and `Bias` as the falsifiable verb; choose when the team accepts addressing the matching-vs.-differing nuance in line 1 of the abstract.
2. **Max Scientific Precision / Reviewer-Proof (`9` words): `Single-Reference Grading Biases LLM Judges Toward Agreement Over Correctness`** *(or 8-word sibling `Single References Bias LLM Judges Against Valid Alternatives`)*
   Names the exact mechanism from the abstract's closing claim (*agreement* vs. *correctness*), covers both matching boosts and differing-reference penalties simultaneously, and pre-empts both the multi-reference fix and 1-to-1 equivalence nitpicks.
3. **Upgraded Hook + Claim (`14` words): `One Answer Key, Many Correct Answers: Single References Bias LLM Judges Against Valid Alternatives`**
   Best colon option when coauthors want to preserve the original `One Answer Key, Many Correct Answers:` hook while upgrading verb force (*Bias*), grammatical agency (*Single References*), and tail compression (*Valid Alternatives*).

## Diagnose word choice

For readers and area chairs scanning titles at NeurIPS, ICML, ICLR, AAAI or
COLM, the test is whether someone who knows the field can name the result
that would refute the title.

| Wording to inspect | What to try |
|---|---|
| “A Study of X in Y,” “Towards Better Z,” “Investigating…,” “Understanding…,” “On the Role of…,” “Exploring…” | Name the practice or mechanism and the quantity it changes. Keep “bit flip,” “north star” and “killer demo” in planning notes. |
| “Are Biased LLM Judges a Mirage in Reinforcement Learning?” | “Do Single References Bias LLM Judges Against Valid Alternatives?” Reuse the single-clause question when its assumption matters. |
| “Single References Make LLM Judges Penalize…” or “…Cause Judges to Reject…” | “Single References Bias LLM Judges Against Correct Answers.” Give the causal mechanism one transitive verb. |
| “LLM Judges Exhibit Reference Bias,” “…Suffer from Anchoring,” “Reference Anchoring in LLM Judges,” “Valid Answers Are Penalized by Judges” | Say what the system actually does. “Single-Reference LLM Judges Conflate Agreement with Correctness.” Other possibilities include “mistake X for Y,” “grade X over Y” and “reject.” |
| “LLM Judges Badly Bias Valid Answers That Differ from the Reference” | “Single References Bias LLM Judges Against Valid Alternatives.” Check the subject, remove the intensifier and compress the tail. “Correct Answers” or “Other Correct Answers” changes the scope. |
| “References Mostly Corrupt LLM Judges and Ruin RL Training” | “Single-Reference Grading Biases LLM Judges Toward Agreement Over Correctness.” This names the grading setup and its effect without asserting a held-out training effect. |

Check vague verbs (*penalize*, *affect*, *impact*, *influence*, *hurt*),
intensifiers (*badly*, *severely*, *heavily*, *very*, *significantly*) and
hedges (*largely*, *mostly*, *often*, *sometimes*, *can*) against the measured
result. A scoped noun can do more work than all three.
