---
name: phd-defense-slides
description: Build a PhD-defense-style research slide deck from a paper and its results, iteratively in 3-slide batches with visual inspection and a mandatory Mega QA pass. Use when asked for paper slides, a defense deck, a talk deck, conference slides, or a PhD-defense-style presentation.
---

# PhD-defense slides

Build a short, source-grounded research talk deck in the Stanford PhD-defense visual language. Never one-shot the whole deck.

This skill is for paper, defense, and conference talk decks (typically 10–14 slides). It is not the daily Vals/Sanmi update workflow; use [daily research slides](../../workflows/daily-research-slides.md) for those.

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/phd-defense-slides/SKILL.md>

## Visual style

Start from a template, never from blank slides. Default is Brando's [PhD-defense Google Slides template](https://docs.google.com/presentation/d/15acWF6e3MXNZskXCW49vFIrDur10-1E9upjWOHwoQtM/edit). If the user names another template, use that one. Copy it, then pick distinct matching layouts from the template for each slide's role.

- **Canvas and color:** clean white canvas; Stanford crimson (`#8C1515`) accent; charcoal/slate hierarchy.
- **Type:** 22pt two-line headlines; 13pt single-line subtitles; 15pt crimson takeaway lines; key metrics in bold.
- **Corner tags:** uniform uppercase role tags, used consistently (`METHOD`, `RESULT`, `IMPACT`, `MITIGATIONS`, `SYNTHESIS`, `NEXT STEPS`, or the closest matching role).
- **Charts:** custom plots in the same crimson/slate/charcoal palette, with exact source labels, units, and confidence intervals. Do not restyle a screenshot of a paper figure if a clean chart can be drawn from the same numbers.
- **Citations:** a short source cue on the slide; full URLs, denominators, and caveats in speaker notes.
- **Language:** expand each acronym on first use; keep one term per concept, as in [scientific-terminology](../scientific-terminology/SKILL.md).

## Pipeline

Do the four phases in order. Do not skip inspection, and do not start the next batch until the current one is visually clean.

### 1. Storyboard

Plan 10–14 slides (or the count the user named). Assign each slide a role, a template layout, and the claims it will carry. Verify every planned number, confidence interval, sample size, model name, and claim against the live paper LaTeX/PDF the user named and the experiment `RESULTS.md` / `STATUS.md` (or the repo's equivalent canonical results) *before* writing slide text. Render a contact sheet of the copied template so the layouts are visible, then lock the outline.

### 2. Batched build (`g1`–`g4`)

Edit **three slides at a time**. After each batch, render those slides to images and inspect every one for overflow, clipping, alignment, hierarchy, leftover template text, and inconsistent type or tags. Fix all defects before starting the next batch.

> ❌️ Draft all 12 slides, then look at a PDF once at the end.
> ✅ Build slides 1–3, render, inspect, fix; then 4–6; and so on.

### 3. Finish pass

Strip leftover template comments and note icons. Drop unused leftover template slides and media (`office pptx clean` when that tool is available). Standardize font sizes and corner tags across the deck. Validate the package (`office validate`, 0 issues, when available). Compile a `.pdf`. Inspect a full-deck contact sheet.

Package validation is not a substitute for looking at the rendered slides.

### 4. Mandatory Mega QA

Run an independent high-effort audit after the finish pass, even if no one asked for "QA" by name. This skill is the opt-in for that audit on talk decks.

- **Facts:** check every number, confidence interval, denominator (`n`), model name, and claim against the live paper LaTeX/PDF and the experiment results files. Follow [statistics reporting](../../workflows/statistics-reporting.md). If a number is not in those sources, remove it or move any interpretation to speaker notes, labeled as interpretation.
- **Visuals:** inspect every rendered slide again for the defects in the batched-build pass.
- **Close the loop:** fix, re-validate, and re-render before delivery. Record what you removed or tightened.

> ❌️ Leave a plausible-looking interval or "about 2×" cost on a slide because it seems right.
> ✅ Only slide-face numbers that appear in the named paper or results files, copied exactly.

## Delivery

Deliver all of the following, usually under `slides/<slug>/` in the project repo:

- the verified `.pptx` and compiled `.pdf`
- a text sibling (`.txt`) with each slide's on-slide text, speaker notes, and the live Google Slides link
- a SHA-256 manifest (`.sha256.json`) with file hashes, the source paper/repo commit, and the build timestamp

Upload the verified `.pptx` to Google Drive and convert it to native Google Slides. Conversion creates a **new** Slides file; it does not overwrite a placeholder the user already made. If the user gave a destination URL, try to edit that file in place when the tools allow it. Otherwise return the new live edit link, and do not claim the placeholder was updated.

Commit the artifacts to the project repo's `main` branch. If the available git path cannot take binaries, still commit the text sibling and manifest, deliver the `.pptx` and `.pdf` another way, and make sure the committed hashes match the delivered files.

## Boundaries

- **Source of truth:** the paper version and results files the user named, not a stale draft or another agent's recap.
- **No invented evidence:** unknown after a documented search stays off the slide face.
- **No external publish:** drafting and uploading the deck is not permission to email collaborators, post the talk, or change sharing settings beyond what the user asked.
- **Daily decks stay separate:** do not apply this 10–14-slide defense format to the Vals or Sanmi daily update decks.
