---
name: sail-blog-writing
description: Use when pitching a paper to the Stanford AI Lab blog, drafting or revising a SAIL explainer or teaser, or preparing a conference roundup blurb.
---

<a id="sail-blog-writing"></a>

# Turn a paper into a Stanford AI Lab post

Give a machine learning reader outside the subfield a reason to care, one
figure that makes the result visible, and a link to the evidence. Draft for
coauthor review. A pitch asks the editors about fit. Sharing the full draft
with editors or opening an upstream pull request requires coauthor sign-off.
[Lab blog workflow](../../rules/writing.md#trigger-rule-31)

Use the [paper-to-draft guide](../../writing/ml_research/write-sail-blog-post.md)
and [SAIL format guide](../../workflows/blog-posts.md). For Brando’s personal
site, use the [personal blog skill](../write-blog-post/SKILL.md)
and [its routing rule](../../rules/writing.md#trigger-rule-25).

<a id="eligibility-and-timing-check"></a>
<a id="six-step-workflow"></a>
<a id="step-1--ingest-the-paper-and-extract-figures"></a>

## Establish eligibility and gather the evidence

Check the current [SAIL blog requirements](https://github.com/StanfordVL/sail-blog/tree/source).
At least one coauthor must be SAIL faculty or affiliated faculty. Aim for
before the conference or within about six months of publication. For work
over a year old, frame a recent update from the past six months. A paper may
be accepted, under review, or publicly available on arXiv or in a repository
with the principal investigator’s email approval or SAIL editor review.

Prefer the arXiv LaTeX tarball for original figures, then the repository’s
`.tex` and `figures/`, then the full PDF. From the source, collect:

- **Credit and status.** Check the exact title, spelling of every author’s
  name, venue, review status and faculty affiliation.
- **Finding.** Identify a failure or question a broad reader would recognize.
  Record the metrics, splits, baselines, sample sizes, denominators and
  intervals. Carry null results, single-seed runs, model-specific failures
  and untested handoffs into the draft.
- **Visuals and links.** Extract high-resolution PNGs of Figure 1 and 1–3
  result figures, plus a wide `feature-img` and a homepage `thumbnail`.
  Inspect each crop for readable labels and clean margins. Collect the
  preprint, public code and data links. Mark a missing URL `[TODO: ...]`.

<a id="three-deliverable-formats"></a>

## Choose the format

| Editors or coauthors need | Target | Include |
|---|---|---|
| Full explainer | About 1,200–2,000 words | Title, authors, date, 2–3-sentence TL;DR with artifact links, motivating introduction, diagram-level method, results illustrated by at least 2–3 figures, one-paragraph conclusion with links, Bigfoot footnotes and BibTeX. |
| Short teaser | About 400–700 words | Title, authors, date, a motivating Figure 1, 2–3 short finding sections, and paper or repository link. |
| “SAIL at <venue>” roundup | About 80–150 words | Paper title, full author list, venue and status, links, 2–3-sentence TL;DR, hero image and caption, contact author and email, and optionally a social blurb of at most 280 characters. |

Compare [published explainers and a teaser](references/sail-format-and-examples.md#reference-exemplars-and-quality-bar)
when choosing the depth of the story.

<a id="step-2--pitch-and-confirm-fit-with-sail-editors"></a>

## Confirm fit before converting the post

Pitch `sail-blog-editors@googlegroups.com` before investing in Jekyll
conversion. Check the latest SAIL call for the current editors. Give the paper
title, all authors, SAIL faculty coauthor, venue and status, and 2–3 sentences
on the finding. Ask whether the editors prefer a full post or teaser.
If a roundup or seasonal deadline may have passed, tell Brando and ask the
editors whether the call is still open. Use the [pitch and email details](references/sail-format-and-examples.md#address-the-pitch).

<a id="non-negotiables-and-prose-discipline"></a>
<a id="step-3--draft-the-google-doc-ready-post-and-jekyll-markdown"></a>

## Write for a reader outside the subfield

Show a concrete failure or a visual in the opening. Lead each results
subsection with its takeaway. Prefer an animation or GIF for an explanation that unfolds over time,
then a clear figure before a long passage of prose. Keep paragraphs to five sentences or fewer
and cite the paper using Bigfoot footnotes and BibTeX. Respect prior work as
context. SAIL prohibits attacks on other researchers or organizations.

Expand acronyms and explain unfamiliar language at first use. If the paper
uses two terms for one quantity, note the equivalence once in parentheses,
then use one term in the post and captions. Use the [terminology skill](../scientific-terminology/SKILL.md),
[terminology rule](../../rules/writing.md#trigger-rule-85),
[acronym rule](../../rules/responses.md#hard-rule-10) and
[audience guidance](../../rules/responses.md#trigger-rule-24).

Keep “bit flip,” “north star” and “killer demo” in private planning notes.
If you need scaffolding, use `<!-- move N: ... -->` comments. Cut “leverage,”
“seamless,” “delve,” “robust” as praise, “it’s worth noting that,” “in this
section we will,” “smoke test” and tutorial scaffolding. For the title and
prose, use [paper-title-writing](../paper-title-writing/SKILL.md),
[the research writing skill](../ml-research-writing/SKILL.md)
and [the planning-jargon rule](../../rules/responses.md#trigger-rule-23).

Prepare the Jekyll Markdown draft with front matter, figure embeds, Bigfoot
citations and a BibTeX footer. Delimit the **Pitch / Roundup Blurb** and
**Short Teaser Variant** blocks at the top. Also render the explainer body as
Google Doc-ready HTML without front matter or Liquid tags. Coauthors and SAIL
editors review in Google Docs with Docs footnotes before final Markdown
conversion. [Jekyll template and examples](references/sail-format-and-examples.md)

<a id="step-4--stage-for-co-author-review-repo-vs-local-fallback"></a>
<a id="step-5--sail-editorial-pass-and-stanfordvlsail-blog-pr"></a>

## Get the draft to coauthors and editors

Stage the draft in the paper repository under
`blog/<yyyy-mm>-<venue-slug>-<paper-slug>-sail-draft.md` with its `assets/`.
Follow the [repository workflow](../../rules/research.md#trigger-rule-39).
If the paper repository is unavailable locally, use the
[local and Drive fallback](references/sail-format-and-examples.md#stage-a-draft-without-the-paper-repository).

After coauthors sign off, send the Google Doc link with comment or edit access
to the SAIL editors for assignment to a primary and a secondary editor.
Allow about a week per pass. Resolve their feedback, follow the
[conversion checklist](references/sail-format-and-examples.md#convert-the-approved-google-doc),
preview the post locally, open the pull request against `source` and notify
the assigned editor. Deployment regenerates `master` from `source`.

<a id="step-6--verification-and-qa-boundary"></a>

## Check the draft and figures

Check the names (including Brando Miranda), every number and caveat against
the source, paragraph and social-blurb limits, banned wording, each figure’s
labels and margins, and the one-to-one correspondence between footnotes and
citations. Include artifact links in both the explainer’s TL;DR and conclusion.
[Spelling rule](../../rules/responses.md#trigger-rule-79)

Drafting a post does not itself call for a model review. When a requested tier
or standing Mega QA occasion applies, follow the [tier definitions](../../rules/safety-and-models.md#hard-rule-3)
and [Mega QA rule](../../rules/safety-and-models.md#trigger-rule-97). Omit
review commentary when none was requested.

[Skill source](https://github.com/brando90/agents-config/blob/main/skills/sail-blog-writing/SKILL.md)
