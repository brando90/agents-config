# Paper work and validity

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/ml-research-writing/references/paper-work.md>

**TLDR:** Full rule text for the `ml-research-writing` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 13

**Load the research-writing guide before top-venue paper work.** Apply to
NeurIPS, ICML or ICLR-style work, including LaTeX edits, claims, numbers,
tables, artifact and citation choices, and proof or result validity.
Follow the Scientific Rigor and Sentence-Level Prose Discipline sections
of the [machine learning writing guide](../SKILL.md).

- **Check sentences while drafting.** Read aloud and check claim count,
  citation count and word count for every sentence that will ship.
- **Keep LaTeX prose one sentence per line.** Break after each full
  sentence and never mid-sentence (LaTeX Source Layout). Check with
  `python3 ~/agents-config/scripts/latex_sentence_lines.py --check FILE.tex`.
- **Use train, validation (val) and test** (Data-Split Names). Avoid
  “dev set” and “development panel”. Keep sections in separate files, from
  `00_abstract.tex` through `990_appendix_*.tex`. Put the preamble and
  `\input` list in `main.tex` so parallel editors can work in separate files.
- **Pick and name the template** when starting or reframing the paper.
  [Neel Guha's eight paper archetypes](paper-archetypes.md)
- **For ICML 2027, answer the p-hacking question.** If the paper has
  statistical analyses on newly collected data (human, LLM-generated or
  synthetic), commit the analysis plan before the final runs and keep an
  anonymous OSF or AsPredicted link ready for the optional form field
  (Scientific Rigor 12).
- **Load the terminology skill too.** Define one term per concept and
  reuse it exactly (Rule 85).
  [Scientific terminology skill](../../scientific-terminology/SKILL.md)

**For reviewing, refereeing or giving paper feedback, follow the review
recipe.** It replaces the drafting guide for that task.
[Paper review skill](../../review-paper/SKILL.md)
