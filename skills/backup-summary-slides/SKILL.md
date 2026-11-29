---
name: backup-summary-slides
description: Use when appending backup summary slides to a research talk or creating a standalone five-slide executive summary of a paper.
---

# Backup summary slides

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/backup-summary-slides/SKILL.md>

**TLDR:** (Too long; didn't read.) Append or build five slides covering the takeaways, three backing results, and novelty for questions and answers or a short pitch. Preserve the existing deck and inspect each batch.

For a full talk, use [phd-defense-slides](../phd-defense-slides/SKILL.md) first; for daily Vals/Sanmi updates, use [daily research slides](../../workflows/daily-research-slides.md).

## Shared conventions

Read and apply the shared [visual style](../phd-defense-slides/SKILL.md#visual-style), [finish pass](../phd-defense-slides/SKILL.md#3-finish-pass), [source and visual verification](../phd-defense-slides/SKILL.md#4-source-and-visual-verification), and [delivery](../phd-defense-slides/SKILL.md#delivery) guidance. The five-slide architecture and two batches below replace the full-talk outline and count. Model-reviewer quality assurance (QA) remains explicit opt-in under [Hard Rule 3](../../rules/safety-and-models.md#hard-rule-3); this skill does not trigger it.

## Preserve the existing deck

Always start from the user's latest deck so no edits are lost.

- **Pull first:** Follow [preserve the current deck](../phd-defense-slides/SKILL.md#preserve-the-current-deck): download the live linked deck before editing and recheck for intervening edits before writing back. For a local PowerPoint (`.pptx`) file, use its latest version.
- **Append, don't replace:** Add the five backup slides after the existing slides. Do not rewrite, reorder, or restyle the main deck unless the user asked for that.
- **Inherit the look:** Clone layouts from the current deck; for a standalone summary use the user's template or the linked defense template. Apply the shared visual style and load [scientific-terminology](../scientific-terminology/SKILL.md) before drafting.
- **Corner tags:** Use uniform uppercase `BACKUP · k/5` tags, where `k` is the backup slide number (`BACKUP · 1/5` through `BACKUP · 5/5`).

> ❌️ Edit a stale local `.pptx` while the user has already changed the Google Slides file.
> ✅ Export the live deck the user linked, then append the five backup slides to that copy.

## Five-slide architecture

Keep this order and these roles. Do not collapse results onto the takeaways slide, and do not invent a fourth "results" slide.

### `BACKUP · 1/5` — Main Takeaways

Three to four crisp, self-contained executive takeaways that synthesize the whole talk or paper:

1. **Headline claim** — the central finding, stated so it stands alone.
2. **Mechanism or impact** — how it arises, or what it changes in practice.
3. **Mitigation or implication** — what to do about it, or what follows.
4. **Boundary condition** — where it holds, weakens, or does not apply (include this when the paper or results support one).

No raw tables of numbers here; point the audience to the next three slides for the evidence.

### `BACKUP · 2/5`–`4/5` — Main three backing results

One major empirical or theoretical result per slide, each directly backing the takeaways. Show verified values, available confidence intervals, sample sizes (`n`), baselines, and decisive caveats. Keep the denominator, subtraction order, and direction of each comparison visible; put full source links and remaining methods in speaker notes. Define terms again when the summary must stand alone.

Pick the three results that most strongly support the takeaways, not a tour of every experiment.

### `BACKUP · 5/5` — Related work and novelty / contribution

Contrast prior literature streams with **exact verified citations from the paper's actual Related Work or Introduction**. Never invent a citation, year, or paper title.

- **Prior work:** short, attributed bullets (author, year, and the claim as the paper states it).
- **What is strictly new:** a clear crimson or otherwise highlighted block stating the novelty and contributions of *this* paper, in the paper's own terms. Label later follow-up results separately.

> ❌️ Cite a well-known paper from memory because it "must be" in the related work.
> ✅ Copy citations and years from the named paper's Related Work or Introduction, or leave the comparison off the slide face.

## Pipeline

Do the phases in order. Do not skip inspection, and do not start the second batch until the first is visually clean.

### 1. Storyboard

Confirm the source of truth: the named paper's LaTeX source or Portable Document Format (PDF) export, and the experiment `RESULTS.md` / `STATUS.md` (or the repo's equivalent canonical results). Lock the takeaways and the three backing results against those sources before writing slide text. For slide 5, extract the related-work streams and contribution claims from the paper; do not draft citations from memory.

### 2. Batched build (`3 + 2`)

Edit in two small batches: slides 1–3, then slides 4–5. After each batch, render those slides to images and inspect every one for overflow, clipping, alignment, hierarchy, leftover template text, and inconsistent type or `BACKUP · k/5` tags. Fix all defects before starting the next batch.

> ❌️ Draft all five backup slides, then look at a PDF once at the end.
> ✅ Build `BACKUP · 1/5`–`3/5`, render, inspect, fix; then `BACKUP · 4/5`–`5/5`.

### 3. Finish pass

Apply the shared finish pass to the new slides, retaining the original deck's notes and comments. Inspect a contact sheet (a grid of slide thumbnails) of all five backup slides and, if appended, the full deck so the join is clean.

Package validation is not a substitute for looking at the rendered slides.

### 4. Source and visual verification

Apply the shared verification checks. Check every related-work citation and year on slide 5 against the paper's Related Work or Introduction, and confirm the original slide text, order, notes, and rendered appearance are preserved. Fix, re-validate, and re-render before delivery.

## Delivery

Follow the shared [delivery contract](../phd-defense-slides/SKILL.md#delivery) for the **complete updated deck**, including synchronized PDF/text siblings, the root hash manifest, dates, Drive sharing and filing, and an accurate destination link. Keep artifacts beside the existing deck where appropriate. Record the original main-deck slide count and source deck link/revision in notes or supplemental provenance so preservation can be checked.

## Boundaries

- **Source of truth:** the paper version, results files, and live deck the user named, not a stale draft or another agent's recap.
- **No invented evidence or citations:** unknown after a documented search stays off the slide face.
- **Do not silently rewrite the main deck:** backup slides append; main-deck edits need an explicit ask.
- **External actions:** creation-time sharing follows the shared delivery contract; drafting and uploading a deck does not authorize emailing collaborators or posting the talk.
- **Daily decks stay separate:** do not apply this 5-slide backup format to the Vals or Sanmi daily update decks.
