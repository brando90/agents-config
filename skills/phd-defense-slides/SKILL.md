---
name: phd-defense-slides
description: Use when building a paper or conference talk in Brando’s slide style, producing a doctoral defense deck, or revising an existing research talk.
---

<a id="doctor-of-philosophy-phd-defense-slides"></a>

# Build a research talk in Brando’s defense style

Give each slide a claim, a source and a reason to be in the talk. Inspect the
slides three at a time, then deliver the verified deck and its matching exports.

## Preserve the current deck

For an existing deck, export the live Google Slides file before editing. Keep
its text, notes, order and layouts except where the user requested changes.
Recheck the live revision before writing back and reconcile intervening edits.
For a new deck, copy the user's template or [Brando's defense template](https://docs.google.com/presentation/d/15acWF6e3MXNZskXCW49vFIrDur10-1E9upjWOHwoQtM/edit).

<a id="pipeline"></a>
<a id="1-storyboard"></a>

## Choose a claim for each slide

Plan 10–14 slides for a short talk, or use the count the user named. Start with
why the problem matters. Establish the phenomenon, ask whether the component
under study is needed, and show what works and where it fails. Close with what
the audience learned and what comes next. Separate contributions of the paper
from later follow-up results.

For a Stanford computer science defense spanning several papers, use the
[Stanford defense storyboard and timing](../phd-defense-stanford/SKILL.md).
For Vals or Sanmi daily updates, use the [daily deck workflow](../../workflows/daily-research-slides.md).

Render the template as a contact sheet (a grid of slide thumbnails). Choose a
role and matching layout for each claim. Before locking the outline, check the
claims, numbers, confidence intervals, sample sizes and model names in the
named paper's LaTeX source or PDF and its canonical experiment results
(`RESULTS.md`, `STATUS.md` or the repository equivalent).

<a id="visual-style"></a>

## Lay out the claim and its evidence

Inherit the existing deck’s layouts. A new deck uses these template defaults.

- **Type and color.** Use a white canvas, Stanford crimson (`#8C1515`) accents
  and charcoal/slate for hierarchy. Set bold 22-point headlines on at most two
  lines, 13-point subtitles on one line and 15-point crimson takeaways. Pair a
  bold metric value with a short label.
- **Role tags.** Use consistent uppercase corner tags such as `METHOD`,
  `RESULT`, `IMPACT`, `MITIGATIONS`, `SYNTHESIS` and `NEXT STEPS`.
- **Charts.** Use the same crimson/slate/charcoal palette. Include exact source
  labels, units, available confidence intervals and whether higher or lower is
  better. Beside each difference, show the subtraction order and what either
  sign means. Redraw paper figures only from verified source numbers.
- **Evidence on screen.** Give the decisive values, denominators, scope and any
  caveat that changes the conclusion. Add a short cue to the paper or results
  path and commit. Put full source links, methods and remaining detail in the
  notes. Follow [statistics reporting](../../workflows/statistics-reporting.md).
- **Terms.** Read [scientific-terminology](../scientific-terminology/SKILL.md)
  before drafting. Define acronyms and metric symbols when they first appear,
  including in a standalone backup slide.

<a id="2-batched-build"></a>

## Build and inspect three slides at a time

Build slides 1–3, render each to an image and check for overflow, clipping,
alignment, hierarchy, leftover template text and inconsistent type or tags.
Fix this batch before starting slides 4–6. Repeat through the end.

<a id="3-finish-pass"></a>

## Inspect the whole deck

Remove unused template slides, media, comments and visible note icons.
Preserve the user's notes and comments. Standardize type sizes and corner tags.
Test the PowerPoint archive with `python3 -m zipfile -t <deck>.pptx` and open
it in a slide editor or with `python-pptx`.

Render the deck with the [slide sync script](../../scripts/sync_slide_decks.py)
using LibreOffice (`soffice`) or its Keynote fallback. Convert the pages to
images with `pdftoppm` or equivalent and inspect a full-deck contact sheet.

<a id="4-source-and-visual-verification"></a>

## Verify every claim against its source

Check each number, interval, sample size, model name, citation and claim
against the named paper version and results files. For a new summary statistic,
document the calculation from existing data. If you cannot verify an interval
or a claim such as “about 2× the cost,” remove it from slides and notes and
record what the source lacks. Keep unknowns off the slide face after a
documented search. Label interpretations and show the evidence for them.

Inspect each rendered slide again. Fix defects, validate the package,
re-render and record what you removed or tightened. A model review requires
Brando’s explicit tier under [Hard Rule 3](../../rules/safety-and-models.md#hard-rule-3).
If requested, use the [tier procedure](../../workflows/qa-correctness.md#qa-tiers),
including [Rule 97](../../rules/safety-and-models.md#trigger-rule-97) for Mega QA.

<a id="delivery"></a>
<a id="boundaries"></a>

## Deliver the deck and its exports

Use [the delivery procedure](references/delivery.md) to synchronize the
PowerPoint, PDF, text/notes and root hash manifest, then verify the final
Google Slides file, destination and access. A deck request authorizes the
specified sharing. Emailing collaborators or posting the talk needs a separate
request.

[Canonical skill on GitHub](https://github.com/brando90/agents-config/blob/main/skills/phd-defense-slides/SKILL.md)
