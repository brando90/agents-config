---
name: phd-defense-slides
description: Use when creating or revising a doctoral-defense, paper, or conference talk deck in Brando's slide style.
---

# Doctor of Philosophy (PhD) defense slides

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/phd-defense-slides/SKILL.md>

**TLDR:** (Too long; didn't read.) Build a source-grounded research talk in Brando's Stanford defense style, inspecting each three-slide batch and delivering synchronized artifacts.

This skill is for paper, defense, and conference talk decks (typically 10–14 slides). For daily Vals/Sanmi updates, use [daily research slides](../../workflows/daily-research-slides.md).

For a Stanford computer science defense across papers, use [phd-defense-stanford](../phd-defense-stanford/SKILL.md) for the storyboard and timing in place of the short outline below. Keep the production checks here.

## Preserve the current deck

**Existing deck:** Export or download the user's live Google Slides file before editing; preserve their text, notes, order, and layouts except where the request calls for changes. Recheck the live revision before writing back and reconcile any intervening edits. A stale local export must not overwrite newer work.

**New deck:** Copy the user's chosen template, or Brando's [PhD-defense Google Slides template](https://docs.google.com/presentation/d/15acWF6e3MXNZskXCW49vFIrDur10-1E9upjWOHwoQtM/edit), then pick matching layouts for each slide's role.

## Visual style

Inherit the current deck's layouts. For a new deck, use the template rather than blank slides; these are the default visual settings.

- **Canvas and color:** clean white canvas; Stanford crimson (`#8C1515`) accent; charcoal/slate hierarchy.
- **Type:** bold claim headlines, up to two lines at 22 points (pt); 13pt single-line subtitles; 15pt crimson takeaway lines. Use concise metric cards with a bold value and a short label.
- **Corner tags:** uniform uppercase role tags, used consistently (`METHOD`, `RESULT`, `IMPACT`, `MITIGATIONS`, `SYNTHESIS`, `NEXT STEPS`, or the closest matching role).
- **Charts:** custom plots in the same crimson/slate/charcoal palette, with exact source labels, units, and available confidence intervals. State the subtraction order and what positive/negative values mean beside each difference; label whether higher or lower is better. Redraw a paper figure only from verified source numbers.
- **Evidence:** keep decisive values, denominators, scope, and caveats that change the conclusion on the slide, plus a short source cue (paper or results path and commit). Put full source links, methods, and remaining detail in speaker notes, following [statistics reporting](../../workflows/statistics-reporting.md).
- **Language:** expand acronyms and define metric symbols on first use, including in standalone backup slides. Load [scientific-terminology](../scientific-terminology/SKILL.md) before drafting; reuse one term per concept.

## Pipeline

Do the four phases in order. Do not skip inspection, and do not start the next batch until the current one is visually clean.

### 1. Storyboard

Plan 10–14 slides (or the count the user named). Use the source-backed arc: **Part 1 — why it matters → Part 2 — establish the phenomenon → Part 3 — is the questioned component needed? → Part 4 — what works and what does not → synthesis and next steps.** Adapt the question to the paper; distinguish follow-up results from the paper's contributions.

Assign each slide a role, layout, and claim. Verify planned numbers, confidence intervals, sample sizes, model names, and claims against the named paper's LaTeX source or Portable Document Format (PDF) export and canonical experiment results (`RESULTS.md`, `STATUS.md`, or the repo's equivalent) before writing. Render a contact sheet (a grid of slide thumbnails) of the template, then lock the outline.

### 2. Batched build

Edit **three slides at a time**. After each batch, render those slides to images and inspect every one for overflow, clipping, alignment, hierarchy, leftover template text, and inconsistent type or tags. Fix all defects before starting the next batch.

> ❌️ Draft all 12 slides, then look at a PDF once at the end.
> ✅ Build slides 1–3, render, inspect, fix; then 4–6; and so on.

### 3. Finish pass

Remove unused template slides, media, comments, and visible note icons without deleting the user's notes or comments. Standardize font sizes and corner tags. Check PowerPoint (`.pptx`) archive integrity with `python3 -m zipfile -t <deck>.pptx` and confirm it opens in a slide editor or `python-pptx`. Render with [the slide sync script](../../scripts/sync_slide_decks.py), which uses LibreOffice (`soffice`) or the supported Keynote fallback. Convert rendered pages to images with `pdftoppm` or an equivalent renderer and inspect a full-deck contact sheet.

Package validation is not a substitute for looking at the rendered slides.

### 4. Source and visual verification

**Default:** verify sources, package integrity, and rendered slides yourself. A model-reviewer quality assurance (QA) pass runs only at the tier Brando explicitly requests under [Hard Rule 3](../../rules/safety-and-models.md#hard-rule-3); loading this skill is not a request. If he asks, follow [the QA tiers](../../workflows/qa-correctness.md#qa-tiers) for that tier, including [Trigger Rule 97](../../rules/safety-and-models.md#trigger-rule-97) for Mega QA.

- **Facts:** check every number, confidence interval, sample size (`n`), model name, citation, and claim against the named sources. Follow [statistics reporting](../../workflows/statistics-reporting.md); any new summary statistic must be reproducible from existing data and documented. Remove unsupported numbers from slides and notes; mark unavailable statistics honestly. Label interpretations as interpretations and retain their supporting evidence.
- **Visuals:** inspect every rendered slide again for the defects in the batched-build pass.
- **Close the loop:** fix, re-validate, and re-render before delivery. Record what you removed or tightened.

> ❌️ Leave a plausible-looking interval or "about 2×" cost on a slide because it seems right.
> ✅ Use verified source values or documented calculations from existing data, with their uncertainty and limitations.

## Delivery

**Repository artifacts:** Follow [Trigger Rule 40](../../rules/writing.md#trigger-rule-40). Usually keep these under `slides/<slug>/` in the project repo:

- the verified `<deck>.pptx`
- its rendered `<deck>.pptx.pdf` and generated text/notes `<deck>.pptx.md`
- the hash manifest `.slide-sync.json` at the **repo root**

Run `python3 ~/agents-config/scripts/sync_slide_decks.py <path/to/deck>.pptx` from the project repo, then repeat with `--check`. Regenerate after every deck change; never hand-edit derivatives. Existing `.txt` and `.sha256.json` files may remain as supplemental exports/provenance, but do not replace these required artifacts. Record source paper/results revisions, source and destination deck links, and build time in notes or supplemental provenance. Date the deck title or filename and opening slide, with dated updates in notes, per [Trigger Rule 90](../../rules/responses.md#trigger-rule-90).

**Google delivery:** Edit the named live deck in place when supported, preserving intervening edits. Otherwise upload the verified `.pptx` and convert it to a **new** native Google Slides file; return the new edit link and identify which file changed. Keep the prior deck. Read back the final text/notes and inspect the converted rendering; if conversion changes content, reconcile the repo export and regenerate its siblings.

**Sharing and filing:** At creation or copy, set “Anyone with the link” to Viewer by default, or Editor when readers must fill it in; keep private or sealed content restricted under [Trigger Rule 68](../../rules/services.md#trigger-rule-68). Preserve existing-file permissions. File human-readable copies in the project's [Agent Sync Drive folder](../../rules/services.md#trigger-rule-95), inheriting its authorized access, and report the verified link and access level.

**Repository publication:** When committing is authorized, include the deck, both generated siblings, and root manifest together; verify the staged set with `python3 ~/agents-config/scripts/sync_slide_decks.py --check-staged`. Follow the project's branch policy and any no-commit/no-push request. If a connector cannot transfer binaries, use local Git or another supported route; report delivery incomplete if the required artifacts cannot be synchronized.

## Boundaries

- **Source of truth:** the paper version and results files the user named, not a stale draft or another agent's recap.
- **No invented evidence:** unknown after a documented search stays off the slide face.
- **External actions:** creation-time sharing follows Rule 68 above; drafting and uploading a deck does not authorize emailing collaborators or posting the talk.
- **Daily decks stay separate:** do not apply this 10–14-slide defense format to the Vals or Sanmi daily update decks.
