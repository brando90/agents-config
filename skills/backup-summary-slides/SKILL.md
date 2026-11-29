---
name: backup-summary-slides
description: Append or build a 5-slide executive backup summary (main takeaways, three core backing results, and related work vs. novelty) for a research talk or paper deck, in 3+2 batches with visual inspection and a mandatory Mega QA pass. Use when asked for backup slides, a 5-slide summary, an executive summary of a talk, Q&A slides, or a short pitch of the main takeaways, results, and novelty.
---

# Backup summary slides

Append a tight 5-slide executive backup summary to the end of an existing research, paper, or talk deck — or build it standalone as a 5-slide exec summary — so the main takeaways, three core backing results, and novelty versus related work are immediately presentable in Q&A or a short pitch.

This skill is the 5-slide backup appendix, not a full 10–14-slide talk. For a new paper, defense, or conference deck, use [phd-defense-slides](../phd-defense-slides/SKILL.md) first, then this skill to add the backup set. It is not the daily Vals/Sanmi update workflow; use [daily research slides](../../workflows/daily-research-slides.md) for those.

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/backup-summary-slides/SKILL.md>

## When to use

- The user already has a talk deck and wants a 5-slide backup summary at the end.
- The user wants a standalone 5-slide exec summary of a paper or talk (main takeaways, three results, related work and novelty).
- Q&A, short pitches, or "just the highlights" need to be presentation-ready without rebuilding the main deck.

## Preserve the existing deck

Always start from the user's latest deck so no edits are lost.

- **Pull first:** If the user names a Google Slides or Drive URL, export or download that live file before editing. If they point at a repo `.pptx` or a local file, use that latest version, not a stale earlier export.
- **Append, don't replace:** Add the five backup slides after the existing slides. Do not rewrite, reorder, or restyle the main deck unless the user asked for that.
- **Inherit the look:** Clone existing layouts from the current deck (or, for a standalone summary, from Brando's [PhD-defense Google Slides template](https://docs.google.com/presentation/d/15acWF6e3MXNZskXCW49vFIrDur10-1E9upjWOHwoQtM/edit) or the style already in use). Never start from blank slides. Match the deck's visual language — typically a clean white canvas, Stanford crimson (`#8C1515`) accent, charcoal/slate hierarchy, 22pt two-line headlines, 13pt single-line subtitles, 15pt crimson takeaway lines, and key metrics in bold. Keep one term per concept, as in [scientific-terminology](../scientific-terminology/SKILL.md).
- **Corner tags:** Use uniform uppercase `BACKUP · k/5` tags (`BACKUP · 1/5` through `BACKUP · 5/5`) on every backup slide.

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

One major empirical or theoretical result per slide, each directly backing the takeaways. On the slide face, include only exact verified numbers, confidence intervals (CIs), sample sizes (`n`), baselines, and the key caveat that belongs on the face. Put remaining caveats, denominators, and source URLs in speaker notes.

Pick the three results that most strongly support the takeaways, not a tour of every experiment.

### `BACKUP · 5/5` — Related work and novelty / contribution

Contrast prior literature streams with **exact verified citations from the paper's actual Related Work or Introduction**. Never invent a citation, year, or paper title.

- **Prior work:** short, attributed bullets (author, year, and the claim as the paper states it).
- **What is strictly new:** a clear crimson or otherwise highlighted block stating the novelty and contributions of *this* paper, in the paper's own terms.

> ❌️ Cite a well-known paper from memory because it "must be" in the related work.
> ✅ Copy citations and years from the named paper's Related Work or Introduction, or leave the comparison off the slide face.

## Pipeline

Do the phases in order. Do not skip inspection, and do not start the second batch until the first is visually clean.

### 1. Storyboard

Confirm the source of truth: the live paper LaTeX/PDF the user named, and the experiment `RESULTS.md` / `STATUS.md` (or the repo's equivalent canonical results). Lock the takeaways and the three backing results against those sources *before* writing slide text. For slide 5, extract the related-work streams and contribution claims from the paper; do not draft citations from memory.

### 2. Batched build (`3 + 2`)

Edit in two small batches: slides 1–3, then slides 4–5. After each batch, render those slides to images and inspect every one for overflow, clipping, alignment, hierarchy, leftover template text, and inconsistent type or `BACKUP · k/5` tags. Fix all defects before starting the next batch.

> ❌️ Draft all five backup slides, then look at a PDF once at the end.
> ✅ Build `BACKUP · 1/5`–`3/5`, render, inspect, fix; then `BACKUP · 4/5`–`5/5`.

### 3. Finish pass

Strip leftover template comments and note icons. Standardize font sizes and `BACKUP · k/5` tags. Validate the package (`office validate`, 0 issues, when available). Compile a `.pdf`. Inspect a contact sheet of the five backup slides (and, if appended, a full-deck sheet so the join with the main deck is clean).

Package validation is not a substitute for looking at the rendered slides.

### 4. Mandatory Mega QA

Run an independent high-effort audit after the finish pass, even if no one asked for "QA" by name.

- **Facts:** check every number, confidence interval, denominator (`n`), model name, and claim against the live paper LaTeX/PDF and the experiment results files. Follow [statistics reporting](../../workflows/statistics-reporting.md). If a number is not in those sources, remove it or move any interpretation to speaker notes, labeled as interpretation.
- **Citations:** check every related-work citation and year on slide 5 against the paper's actual Related Work or Introduction.
- **Visuals:** inspect every rendered backup slide again for the defects in the batched-build pass. Confirm the main deck was not altered.
- **Close the loop:** fix, re-validate, and re-render before delivery. Record what you removed or tightened.

> ❌️ Leave a plausible-looking interval or a remembered citation on a backup slide because it seems right.
> ✅ Only slide-face numbers and citations that appear in the named paper or results files, copied exactly.

## Delivery

Deliver all of the following, usually under `slides/<slug>/` in the project repo (or beside the existing deck artifacts):

- the updated `.pptx` and compiled `.pdf`
- a text sibling (`.txt`) with each backup slide's on-slide text, speaker notes, and the live Google Slides link (and, if appending, a note of the main-deck slide count)
- a SHA-256 manifest (`.sha256.json`) with file hashes, the source paper/repo commit, the source deck URL or commit, and the build timestamp

Upload the verified `.pptx` to Google Drive and convert it to native Google Slides. Conversion creates a **new** Slides file; it does not overwrite the deck the user already made. If the user gave a destination URL, try to edit that file in place when the tools allow it. Otherwise return the new live edit link, and do not claim the previous file was updated.

Commit the artifacts to the project repo's `main` branch. If the available git path cannot take binaries, still commit the text sibling and manifest, deliver the `.pptx` and `.pdf` another way, and make sure the committed hashes match the delivered files.

## Boundaries

- **Source of truth:** the paper version, results files, and live deck the user named, not a stale draft or another agent's recap.
- **No invented evidence or citations:** unknown after a documented search stays off the slide face.
- **Do not silently rewrite the main deck:** backup slides append; main-deck edits need an explicit ask.
- **No external publish:** drafting and uploading the deck is not permission to email collaborators, post the talk, or change sharing settings beyond what the user asked.
- **Daily decks stay separate:** do not apply this 5-slide backup format to the Vals or Sanmi daily update decks.
