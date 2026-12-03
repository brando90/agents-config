---
name: scientific-terminology
description: Use when writing machine learning papers, reports, research updates, posters, slides or reviews, checking an AI-written draft for inconsistent terms, or renaming a scientific concept across a paper.
---

<a id="scientific-terminology-one-term-per-concept"></a>

# Use one term per concept

If the abstract calls a quantity “per-token probability mass” and the figure
calls it “density,” a reader has to decide whether those are two quantities.
Explain the difference if there is one. Otherwise use the same term in both.

<a id="when-to-use-this-skill"></a>
<a id="rule"></a>

## Choose the term in the paper’s own vocabulary

Read the term table in the paper’s `AGENTS.md` first. It takes precedence,
including in Brando and Varun’s shared papers. List the quantities, metrics,
methods, splits and objects the authors already name. Keep standard field
terms such as “advantage” and “leave-one-out” in their established sense.

Define a new term on first use. For a quantity, give its type or units.
Once defined, repeat the exact term. “Amount,” “level,” “degree” and “score”
each suggest a different quantity when substituted for a metric’s name.

<a id="step-by-step"></a>

## Carry a rename through the paper

When two words may denote the same concept, report each file and line, quote
both words and suggest one to keep. Fix plain slips directly. Leave a
substantive choice to Brando or the first author.

For an agreed change, search every paper source, including the abstract,
methods, tables, captions, figure labels, appendix, README and code comments.
Check the notes Doc and reuse the term in result emails and chat updates.
For each concept, search its possible synonyms and read every hit.

```sh
grep -rniE "<candidate synonyms>" .
```

Search again for the old term after editing. For a whole paper, read the
abstract, one table caption and the appendix side by side. In the update,
give the terms used, any competing words and which one you kept, and the
locations of each rename.

<a id="dictionary-llm-wording-to-avoid-standard-ml-term"></a>
<a id="house-style-how-brandos-own-papers-word-things"></a>
<a id="why-brandos-words-10-31-2026"></a>

## Resolve unfamiliar wording

When an AI draft calls an experiment a set of “arms” or “cells,” look up
the intended meaning in [Brando’s word list](references/word-choices.md#translate-drafted-wording).
For a scaling-law caption, contribution list, or paper-specific phrasing,
see [examples from Brando’s papers](references/word-choices.md#follow-the-papers-house-style).
His [original comments](references/word-choices.md#brandos-wording) explain
why he expects agents to apply this to shared drafts.
