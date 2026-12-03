---
name: backup-summary-slides
description: Use when appending five backup slides to a research talk for questions, or turning a paper into a standalone five-slide executive summary.
---

<a id="backup-summary-slides"></a>

# Summarize a paper in five slides

Give the audience the takeaways, three results that support them and a final
slide explaining what the paper contributes.

<a id="shared-conventions"></a>
<a id="preserve-the-existing-deck"></a>

## Start from the deck the user will present

For an appendix, download the linked live deck or open the latest local
PowerPoint. Append after the last slide. Preserve the main deck’s text, order,
layouts, notes and comments unless the user requested an edit. Clone its
layouts and recheck for intervening live edits before writing back. For a
standalone pitch, use the user's template or the
[defense template](../phd-defense-slides/SKILL.md#preserve-the-current-deck).

Use the [defense visual style](../phd-defense-slides/SKILL.md#lay-out-the-claim-and-its-evidence)
and read [scientific-terminology](../scientific-terminology/SKILL.md) before
drafting. Use the [full talk workflow](../phd-defense-slides/SKILL.md) first if
the request includes the main talk. For Vals and Sanmi updates, use the
[daily deck workflow](../../workflows/daily-research-slides.md).

<a id="pipeline"></a>
<a id="1-storyboard"></a>
<a id="five-slide-architecture"></a>

## Choose the three results before drafting

Open the named paper’s LaTeX source or PDF and its canonical experiment results
(`RESULTS.md`, `STATUS.md` or equivalent). Lock the takeaways and the three
results that most directly support them. Extract the prior work and contribution
claims from the paper's Related Work or Introduction. Leave a comparison off
the slide if you cannot verify its citation and year there.

Keep the following order and use uppercase `BACKUP · k/5` corner tags throughout.

<a id="backup--15--main-takeaways"></a>

**BACKUP · 1/5 — Main takeaways.** Give three to four self-contained takeaways.
State the headline claim, then its mechanism or practical impact and the
mitigation or implication. Include a boundary condition when the paper shows
where the finding weakens or fails. Save the raw numbers and tables for the
evidence slides.

<a id="backup--2545--main-three-backing-results"></a>

**BACKUP · 2/5 through 4/5 — One result per slide.** Show one major empirical
or theoretical result supporting a takeaway. Give the verified values,
available confidence intervals, sample sizes, baselines and decisive caveats.
Keep the denominator, subtraction order and direction of comparison on screen.
Put source links and remaining methods in notes. Define terms again when
the summary must stand alone.

<a id="backup--55--related-work-and-novelty--contribution"></a>

**BACKUP · 5/5 — Related work and contribution.** Attribute each prior line of
work with its author, year and claim as the paper states it. Use a crimson or
otherwise highlighted block for what is strictly new, in the paper’s own terms.
Label later follow-up results separately.

<a id="2-batched-build-3--2"></a>

## Inspect slides 1–3 before building slides 4–5

Render the first three slides to images. Check each for overflow, clipping,
alignment, hierarchy, leftover template text and inconsistent type or tags.
Fix every defect in that batch, then build and inspect the last two.

<a id="3-finish-pass"></a>
<a id="4-source-and-visual-verification"></a>

## Check the join with the main talk

Apply the [whole-deck finish pass](../phd-defense-slides/SKILL.md#inspect-the-whole-deck)
to the new slides. Inspect a contact sheet of all five and, for an appendix,
the entire deck. Confirm the original slides kept their text, order, notes
and rendered appearance. Apply the [source checks](../phd-defense-slides/SKILL.md#verify-every-claim-against-its-source),
including every slide 5 citation and year. Keep unknowns off the slides after
a documented search. Fix, validate and re-render before delivery. Model review
requires an explicit tier under [Hard Rule 3](../../rules/safety-and-models.md#hard-rule-3).

<a id="delivery"></a>
<a id="boundaries"></a>

## Deliver the complete updated deck

Record the original main-deck slide count and source deck link and revision in
notes or supplemental provenance. Use [the shared delivery procedure](../phd-defense-slides/SKILL.md#deliver-the-deck-and-its-exports)
for the complete deck, synchronized PDF and text, root hash manifest, dates,
Drive sharing and verified destination link. Keep the artifacts beside the
existing deck where appropriate. Email or public posting needs a separate
request.

[Canonical skill on GitHub](https://github.com/brando90/agents-config/blob/main/skills/backup-summary-slides/SKILL.md)
