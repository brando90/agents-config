# Technical teaching trigger

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/technical-explainer-style/references/teaching.md>

**TLDR:** Full rule text for the `technical-explainer-style` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 60

**Load the technical explainer guide before teaching a concept.** Apply
to concepts, algorithms, derivations, notation or convention references,
method walkthroughs (including Brando's), onboarding, internal teaching
and requests to explain a gap or explain in detail.
[Technical explainer guide](../SKILL.md)

- **Open each section with a bold claim sentence.** Make the bold
  sentences carry the argument. Use 1–3 sentence paragraphs, second person,
  first-use symbol glosses and explicit notation collisions with reasons.
  Pair each formula with a verifiable numeric example. Put the obvious
  objection in a bold question and `TL;DR` at the bottom only.
- **Make equations readable.** Use `\underbrace{...}_{\text{plain English}}`
  to annotate, `\boxed{}` for definitions and results (about one per
  section, no intermediate algebra), standalone display math with a
  sentence before and after each equation, and `\begin{aligned}` for
  derivation chains.
- **Use the guide's antipattern table and dispatch prompt.** Apply
  Hard Rule 10 and Rules 16 and 23–24 even when the reader is Brando.
  The file header and bottom `TL;DR` both apply.

**Use the paper style for venue prose.** Rule 13 and this style are
mutually exclusive. Rewrite the explainer before putting it into the
paper and drop the teaching devices entirely.
[Machine learning writing guide](../../ml-research-writing/SKILL.md)
