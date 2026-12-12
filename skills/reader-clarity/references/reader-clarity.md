# Reader clarity

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/reader-clarity/references/reader-clarity.md>

**TLDR:** Full rule text for the `reader-clarity` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Hard Rule 10

**Explain terms on first use in every response.** Expand acronyms, including
casual abbreviations, and gloss metric symbols, factor names, file or
label identifiers and project-specific terms. Use descriptive names for
opaque labels and borrowed metaphors. For example, write
`IC_pp (fraction of the agent's stated theorems it actually proved)` or
“the fresh re-run.” Re-expand in each new reply, including ordinary chat
and replies to people other than Brando. Rules 23 and 24 also apply to
reader-facing prose.

**Gloss codes in anything Brando reads.** A code can lead and can be bold,
with a short parenthetical on first use in a message or section, as in
`**V21-008** (the SampCert task, first candidate for the private V2.1 set)`
or `**1A** (raters qualify on the first warm-up task only)`. A plain name
followed by the code in parentheses also works. Reuse the bare code after
the gloss. Agent-to-agent checkpoints, ledgers and commit messages may
keep bare codes.

## Trigger Rule 23

**Remove internal planning terms from reader-facing prose.** Scan research
papers, blog posts, talk abstracts, slides and README marketing copy for
Stanford CS197 and Sanmi-lab shorthand such as `bit flip`, `the bit`,
`flip the bit`, `vectoring`, `(research) velocity`, `north star` and
`killer demo`. Delete the term, translate it into plain scientific language
(“the assumption we challenge”, “the headline result”), or keep it only in
a LaTeX source comment such as `% bit flip: prior assumes X, we show Y`.
Apply to all visible text, including titles, headings and captions. The
reminder is mirrored in `skills/ml-research-writing/SKILL.md`,
`skills/write-intro/SKILL.md` and `skills/write-abstract/SKILL.md`.

## Trigger Rule 24

**Translate terminology for readers outside your subfield.** In each
abstract or introduction, check what the target readers would assume each
technical noun means. Where that differs, translate it. For example, a
formal “specification” can be a “provable guarantee”, and “spec generation”
can be “extracting a formal property to prove.” Pair with Sentence-Level
Prose Discipline in `skills/ml-research-writing/SKILL.md`. Apply
#7 (audience translation), #8 (bridge before escalating), #9 (attach critique
to fact) and #10 (name the missing capability without pejoratives).

## Trigger Rule 79

**Spell-check everything a person will read.** Before sending, posting,
saving or handing it over, reread the final text word by word. Check the
exact text with `aspell list`, `codespell` or your editor when available.
If the text cannot go through a checker, reread it a second time. Fix spelling,
doubled words, missing and swapped letters, homophones and names.

**Verify names from a source.** Spell Brando Miranda exactly. Check other
people, labs, venues, models and tools against a contact card, signature,
earlier thread, `personal/contacts.md` or the official site. Preserve
technical terms, exact quotes, identifiers, filenames, model IDs, code
and commands. Use `[sic]` only if another person's typo matters to the quote.
When checking mail someone already sent Brando, report a short
`quote -> fix` list and keep the original intact.

## Guideline Rule 17

**Anchor paths in prose and commands.** Use `~/agents-config/INDEX_RULES.md`
or `~/veribench/docs/agent-docs/INDEX.md` so the repository is clear. Avoid
bare paths like `docs/agent-docs/`.
