# Math, derivations and proofs for Brando

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/write-derivation-pdf/references/math-delivery.md>

**TLDR:** Full rule text for the `write-derivation-pdf` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 91

**Deliver maths to Brando as a LaTeX-typeset PDF.** Apply to derivations,
equations, proofs, loss or metric formulas and explanations needing symbols,
including work for his projects. Keep plain-text and Unicode maths out of
chat, email and Docs.
[Derivation PDF guide](../SKILL.md)

1. **Write the full derivation.** At the top, state in words and equations
   what the result establishes and where its conclusions stop. Include
   applicable assumptions and which moments or features a metric or loss
   can learn (e.g., first moments or linear features only). Define every
   symbol at first use, show every step, box the final formulas and include
   a table per term for a multi-term loss or metric. Test any superiority
   claim experimentally, including claims with limited data, or mark it
   untested.
2. **Put the `.tex`, `.md` and `.pdf` in the GitHub experiment folder
   on main.** Use no branch or pull request. Check that GitHub renders the
   math in the Markdown.
   [Experiment folder naming](../../experiment-dates/references/lifecycle.md#trigger-rule-88)
3. **Put the same three files in Google Drive.** Share with anyone with
   the link as Commenter. Fall back to Viewer if comment access is
   unavailable. In Google Docs use actual equations or rendered LaTeX
   images. Keep raw LaTeX and plain-text equations out.
4. **Date and verify.** Put the date in the title and at the top of the
   body, with an As-of line for each update. Render using `pdftoppm` and
   inspect each page for cutoffs and undefined symbols. Open the Drive
   link before sending it.
   [Dates and updates](../../doc-conventions/references/documents.md#trigger-rule-90)
5. **Send the PDF link first.** Follow with the Doc and GitHub links as
   each becomes ready.
