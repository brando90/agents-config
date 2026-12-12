---
name: reader-clarity
description: Use when writing anything a reader outside the project will see, using acronyms or lab shorthand, or checking a name or spelling.
---

# Write so a cold reader follows

1. **On first use of a term in every response,** expand acronyms (casual
   abbreviations too) and gloss metric symbols, factor names, file or label
   identifiers and project-specific terms. Give opaque labels and borrowed
   metaphors descriptive names, as in
   `IC_pp (fraction of the agent's stated theorems it actually proved)` or
   "the fresh re-run". Re-expand in each new reply, including ordinary chat and
   replies to people other than Brando.
2. **When a code appears in anything Brando reads,** gloss it with a short
   parenthetical on first use in a message or section, as in
   `**<code>** (<what it is>)`, or write a plain name followed by the code in
   parentheses. Reuse the bare code afterwards. Agent-to-agent checkpoints,
   ledgers and commit messages may keep bare codes.
3. **Before sending a paper, blog post, talk abstract, slides or README copy,**
   scan all visible text, including titles, headings and captions, for the
   internal planning shorthand in your `reader-clarity` settings
   ([the list](references/reader-clarity.md#trigger-rule-23)). Delete it,
   translate it into plain scientific language ("the assumption we challenge",
   "the headline result"), or keep it only in a LaTeX source comment such as
   `% <shorthand>: prior assumes X, we show Y`.
4. **In each abstract or introduction,** ask what the target readers would
   assume each technical noun means, and translate where that differs: a formal
   "specification" can be a "provable guarantee", and "spec generation" can be
   "extracting a formal property to prove". Pair with the
   [Sentence-Level Prose Discipline](../ml-research-writing/references/guide.md#sentence-level-prose-discipline)
   and apply #7 (audience translation), #8 (bridge before escalating), #9
   (attach critique to fact) and #10 (name the missing capability without
   pejoratives).
5. **Before sending, posting, saving or handing over anything a person will
   read,** reread the final text word by word and check the exact text with
   `aspell list`, `codespell` or your editor when available. If it cannot go
   through a checker, reread it a second time. Fix spelling, doubled words,
   missing and swapped letters, homophones and names.
6. **Verify names from a source.** Spell Brando Miranda exactly. Check other
   people, labs, venues, models and tools against a contact card, signature,
   earlier thread, the contacts file in your settings or the official site.
   Leave technical terms, exact quotes, identifiers, filenames, model IDs, code
   and commands as they are. Use `[sic]` only if another person's typo matters
   to the quote. When checking mail someone already sent Brando, report a short
   `quote -> fix` list and keep the original intact.
7. **In prose and commands, anchor each path at its repository** (for example
   `~/<repo>/path/to/file.md`; see the examples in your settings) so the
   repository is clear. Avoid bare paths like `docs/agent-docs/`.

**Rule aliases:** [Hard Rule 10](references/reader-clarity.md#hard-rule-10), [Trigger Rule 23](references/reader-clarity.md#trigger-rule-23), [Trigger Rule 24](references/reader-clarity.md#trigger-rule-24), [Trigger Rule 79](references/reader-clarity.md#trigger-rule-79), [Guideline Rule 17](references/reader-clarity.md#guideline-rule-17)
