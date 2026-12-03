# Choose words machine learning readers recognize

## Translate drafted wording

Use the paper’s term table first. In the reinforcement learning environment
paper, for example, the authors chose “quadrant,” “covariates,” “learning signal
per token” and “mixed-group rate.” The table below comes from Brando’s
10-31-2026 word list (15:30). He called out “arm” and “cell” as words that
“need to be in our dictionary to human, LLM to human translations so that I
understand the language that you use, my AIs use.” Add a row when he names a
new word. [Reinforcement learning environment repository](https://github.com/brando90/rl-env-scaling)

| LLM wording | Use instead |
|---|---|
| arm (of an experiment) | variant, setting, condition, or the method's name |
| cell (of a results grid) | table entry, quadrant, or option (name the row and column) |
| contract (of a training setup) | configuration (verifier, loss mask, clipping, KL setting), or name the settings |
| protocol (of a procedure) | procedure, algorithm, or evaluation setup; say what it does |
| coordinates (of model inputs) | covariates or features (scaling-law papers say covariates) |
| utility (of a training run) | gain, return or reward: name the quantity (for example "held-out pass@1 gain") |
| points (of a metric change) | name the metric and unit: "percentage points (pp) of pass@1", or relative error |
| signal (bare) | learning signal (name what it is a signal for) |
| trainer (as the algorithm) | RL optimization algorithm, optimizer, or its name (GRPO); "trainer" is a library class |
| untouched (data or scale) | held-out (prompts, scale, split) |
| calibration (informal, "refit") | refit or re-estimate; "calibration" only for predicted probabilities or interval coverage matching outcomes |
| compact (of a model) | state the fact: "N-parameter", "five-coefficient", or "simple"; "compact" has a precise meaning in analysis |
| frozen (of coefficients or a split) | "fixed before X, not refit"; say when it was fixed |
| uniform mixture | equally weighted mixture |
| envelope, admitted/admission, stress test | error band; unmasked or selected; test |
| audit (hide the largest scale, fit on cheaper ones, forecast it) | backtest (term of the ICLR 2026 scaling laws paper); other "audit" -> check |
| holdout, untouched | held-out (hyphenated, as in the scaling laws paper's "held-out" use; the paper also says "target model") |

## Follow the paper’s house style

These examples come from *Pretraining Scaling Laws for Generative Evaluations
of Language Models* with Rylan Schaeffer (ICLR 2026), Brando’s Google Docs
and his handwritten notes from 10-31-2026.

- **Quantities.** The paper calls forecast error “relative error.” Give the
  levels of a pass rate (“from ≈ 2 → 0”) or name the difference and its unit.
  The paper uses neither “points” nor “pp.” If another paper needs the unit,
  define “percentage points (pp) of held-out pass@1.”
- **Scaling laws.** The paper uses “covariates,” “target model,” “scaling law
  parameters” (“5-parameter scaling law”), “scaling coefficient” (β, γ)
  and “compute-optimal.” In “backtesting,” hide the target model, fit on cheaper
  models, forecast the target and measure error.
- **Contributions.** Introduce a numbered list with “we make the following
  contributions:” and start each sentence with “We” and a verb. The abstract
  gives setup, gap, then “First, ... Second, ... Third, ... Finally, ...”.
  Use one Title Case title without an acronym. Ask questions in the first
  person (“can we forecast ...?”, “We study:”). Cut “a concrete decision.”
- **Captions.** Use “Figure N: <noun phrase> (<condition>). <what is plotted>.
  <panels>” and a bold “Takeaway:” when needed. Sanmi’s comments call for one
  form of pass@k or pass-at-k and Eq. or Eqn., a hyphen in “compute-optimal,”
  and one explanation of the hue or marker.
- **Prose.** Write short sentences in plain words (“amount” over “admitted
  mass”). Bold the claim Brando wants noticed. Cite every factual sentence
  about the field. Replace hype such as “frozen,” “compact” or “stress test”
  with the specific condition.

## Brando’s wording

- "in science, using variations randomly muddies a word and makes it unclear because our language is precise and we reuse the language precisely."
- "If we decided to use the word density, we stick to it, and it's clear what it means. Not vary it in the same sentence to make it sound like good for an English class. This is not an English class. This is scientific communication. It's different."
- "it has to be clear when we're doing this and it has to be loaded. Otherwise, me and Varun will be getting bad AI assistance."
