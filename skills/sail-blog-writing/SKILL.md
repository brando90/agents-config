---
name: sail-blog-writing
description: Write, revise, or pitch Stanford AI Lab (SAIL) blog posts (full explainers, short teaser posts, or conference roundup blurbs) from a research paper, following official StanfordVL/sail-blog guidelines, broad-ML scientific communication, and Brando's co-author review workflow.
---

# SAIL blog writing

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/sail-blog-writing/SKILL.md>

**TLDR:** Turn a research paper (arXiv/OpenReview link, repo path, or PDF) into a Stanford AI Lab (SAIL) blog package—pitch email, Google Doc-ready text, Jekyll Markdown draft with extracted figures, and conference-roundup or teaser variant—for co-author review before submitting to SAIL editors.

Pair this skill with [scientific-terminology](../scientific-terminology/SKILL.md) (one term per concept across post, captions, and links), [paper-title-writing](../paper-title-writing/SKILL.md) (sharp hooks), [ml_research_writing.md](../../writing/ml_research/ml_research_writing.md) (prose discipline and no Artificial Intelligence (AI)-tell phrasing), [write-sail-blog-post.md](../../writing/ml_research/write-sail-blog-post.md), and [blog-posts.md](../../workflows/blog-posts.md). For Jekyll templates, CSS figure classes, category tags, Bigfoot citations, and live exemplars, read [SAIL format, templates, and examples](references/sail-format-and-examples.md). For Brando's personal blog (`~/brandomiranda/`), use [personal blog writing](../../writing/blog/write-blog-post.md) instead ([Trigger Rule 25](../../rules/writing.md#trigger-rule-25)).

## Eligibility and timing check

Check the official `StanfordVL/sail-blog` requirements before drafting or pitching:

- **SAIL faculty co-author:** At least one co-author must be SAIL faculty or SAIL-affiliated faculty.
- **Recency:** Cover a recent paper (either before its conference or within roughly 6 months of publication; avoid work older than a year unless framing a recent update within 6 months).
- **Review status:** The paper must be peer-reviewed/accepted, under peer review, or public on arXiv/repository with Principal Investigator (PI) email approval or SAIL editor review.
- **Required links and citations:** Cite the paper(s) with BibTeX and Bigfoot footnotes, link the preprint (arXiv/Stanford Digital Repository) when available, and link open-source code or datasets when public.
- **Late or unclear timing:** If a conference roundup deadline or fall/spring call may have passed, state that clearly to the user and email `sail-blog-editors@googlegroups.com` to ask whether submissions are still open and whether a full explainer or short teaser fits best.

## Three deliverable formats

Pick the format that fits the stage of the paper and what the editors or co-authors ask for:

| Format | Length | Best when | Required elements |
|---|---|---|---|
| **Full explainer post** | ~1,200–2,000 words | Flagship paper, rich story, multiple figures (e.g., [Clover](https://ai.stanford.edu/blog/clover/), [ScholarCatalyst](https://github.com/StanfordVL/sail-blog/blob/source/_posts/2026-11-09-scholarcatalyst.md)) | Title, authors, date, 2–3-sentence TL;DR + artifact links, motivating intro, diagram-level method, takeaway-first results with >=2–3 figures, 1-paragraph conclusion, Bigfoot footnotes, BibTeX |
| **Short teaser post** | ~400–700 words | Focused highlight or fast turnaround (e.g., [teaser-global](https://ai.stanford.edu/blog/teaser-global/)) | Title, authors, date, motivating hero figure (Figure 1), 2–3 crisp finding subsections, paper/repo link |
| **Conference roundup blurb** | ~80–150 words | "SAIL at `<VENUE>`" Google Form calls | Paper title, full author list, venue + status, links, 2–3-sentence TL;DR, hero image + caption, contact author/email, optional `<= 280`-char X/Twitter blurb |

## Non-negotiables and prose discipline

1. **Draft-for-review, never publish directly.** SAIL posts require co-author sign-off and SAIL editor review ([Trigger Rule 31](../../rules/writing.md#trigger-rule-31)). Never share an unapproved full draft externally with SAIL editors or open a `StanfordVL/sail-blog` pull request (PR) without co-author sign-off.
2. **Broad Machine Learning (ML) audience.** Write for someone outside your subfield. Expand every acronym and define every project-specific term on first use ([Hard Rule 10](../../rules/responses.md#hard-rule-10)), and translate subfield jargon into plain ML terms ([Trigger Rule 24](../../rules/responses.md#trigger-rule-24)).
3. **One term per concept.** Follow [scientific-terminology](../scientific-terminology/SKILL.md) ([Trigger Rule 85](../../rules/writing.md#trigger-rule-85)). Pick one canonical term per metric or concept and reuse it verbatim; if the source paper uses two names for the same quantity, note the equivalence once in parentheses and keep one term everywhere else.
4. **No internal planning jargon in prose.** Keep CS197/lab shorthand (*bit flip*, *north star*, *killer demo*) out of reader-facing text ([Trigger Rule 23](../../rules/responses.md#trigger-rule-23)); use `<!-- move N: ... -->` HTML comments only if scaffolding.
5. **No AI-tell phrasing.** Ban *leverage*, *seamless*, *delve*, *robust* as praise, *it's worth noting that*, *in this section we will*, *smoke test*, and tutorial scaffolding ([ml_research_writing.md](../../writing/ml_research/ml_research_writing.md)).
6. **Showcase research, never attack others.** Official SAIL editorial guidelines prohibit criticizing other researchers or research organizations; frame prior work respectfully as context and motivation.
7. **Exact, source-grounded numbers with caveats preserved.** Every number, denominator, sample size, interval, and limitation (e.g., single-seed runs, model-specific failures, untested handoffs) must trace directly to the paper. Mark missing public URLs as `[TODO: ...]` rather than guessing.
8. **Visual-first and scannable.** Prefer GIFs/animations > clear figures > dense prose. Keep every paragraph to **at most 5 sentences**, lead every results subsection with its takeaway, and include artifact links in both the **TL;DR** and the **Conclusion**.

## Six-step workflow

### Step 1 — Ingest the paper and extract figures

Read the paper in order of fidelity: arXiv LaTeX tarball -> repository `.tex` + `figures/` -> full PDF read. Extract:
- Exact title, full co-author roster (verify spelling against named source, never memory), venue/review status, and SAIL faculty affiliation.
- The failure mode or core question why any ML researcher or agent builder should care.
- Precise definitions of key metrics, splits, and experimental setups.
- Headline numbers with exact sample sizes, denominators, baselines, uncertainty intervals, and caveats (null results, single-seed limits, model-dependent failures).
- High-resolution PNG crops of Figure 1 plus 1–3 key result figures, a `feature-img` (for social previews), and a `thumbnail` (for the SAIL homepage card). Visually inspect every extracted PNG via `read_file` to ensure clean margins and readable labels.

### Step 2 — Pitch and confirm fit with SAIL editors

Before investing in Jekyll conversion, email `sail-blog-editors@googlegroups.com` (check the latest SAIL blog call or `StanfordVL/sail-blog` for current editor names; as of Fall 2026: Leon, Nitya, Jessica, Max, and Joachim) to confirm fit and ask whether a full explainer post or short teaser is preferred (and whether any current call deadline is still open):
- Name the paper title, full author list (highlighting the SAIL faculty co-author), venue/review status, and a crisp 2–3 sentence summary of the finding.
- Follow [email defaults](../../personal/email-signature.md) and [Trigger Rule 26](../../rules/services.md#trigger-rule-26): send from Brando's signed-in account, Blind Carbon Copy (BCC) only `brando.science@gmail.com` (no visible CC unless requested), write in Brando's concise first-person voice, end with `Brando (drafted with <agent>)` and his standard signature, and include **no** `TLDR-end:` or `Assistant:` lines in external emails.

### Step 3 — Draft the Google Doc-ready post and Jekyll Markdown

SAIL editors review drafts in **Google Docs** first (using Docs footnotes for citations) before Markdown conversion. Produce:
- **Jekyll Markdown draft** (`.md`) with valid front matter, Bigfoot footnotes (`[^key]`), `{% figure %}` embeds, BibTeX footer, and clearly delimited **Pitch / Roundup Blurb** and **Short Teaser Variant** blocks at the top.
- **Google Doc-ready HTML** (`.html`) rendered cleanly from the explainer body (without YAML front matter or Liquid tags) so Brando or co-authors can open and paste/import directly into Google Docs.

### Step 4 — Stage for co-author review (repo vs. local fallback)

- **Paper repo exists locally:** Save the draft and figures in `<paper_repo>/blog/<yyyy-mm>-<venue-slug>-<paper-slug>-sail-draft.md` (with `assets/`) and share for co-author review per the repo's workflow ([Trigger Rule 31](../../rules/writing.md#trigger-rule-31) / [Trigger Rule 39](../../rules/research.md#trigger-rule-39)).
- **Paper repo is NOT on this computer:** Never create a duplicate repo or clutter `~` ([Trigger Rule 19](../../rules/maintenance.md#trigger-rule-19)). Stage all artifacts under `~/Documents/agent-reports/<MM-DD-YYYY>-<slug>-sail-blog/`, mirror to Google Drive `Agent Sync (human-readable)/<slug>-sail-blog/` ([Trigger Rule 95](../../rules/services.md#trigger-rule-95); share by link per [Trigger Rule 68](../../rules/services.md#trigger-rule-68) when Drive API is available) and append a one-line entry with the Drive link to your side's `log.md` in `brando90/agent-sync` (keeping the artifact files out of `agent-sync`), and email the lead author requesting the GitHub repo URL (and access if private) along with the draft attached for early feedback.

### Step 5 — SAIL editorial pass and `StanfordVL/sail-blog` PR

Once co-authors approve the Google Doc draft:
1. Email `sail-blog-editors@googlegroups.com` with the Google Doc link (set to comment/edit access for editors) to get primary and secondary SAIL editors assigned (allow ~1 week per pass).
2. After editor feedback is resolved, fork/clone `StanfordVL/sail-blog` on the **`source` branch** (**never commit posts only to `master`**, because `master` is regenerated from `source` and overwrites direct edits).
3. Copy `new_post_template.md` to `_posts/YYYY-MM-DD-<slug>.md`, place high-res PNGs/GIFs plus `feature-img` and `thumbnail` under `assets/img/posts/YYYY-MM-DD-<slug>/`, verify topic tags against `_data/post_categories.yml`, convert citations to Bigfoot `[^key]` footnotes, preview locally with `./scripts/serve_jekyll`, and open a PR to `StanfordVL/sail-blog` (`source` branch) + notify the assigned editor.

### Step 6 — Verification and QA boundary

- **Deterministic checks (always):**
  - Cross-check every number, sample size, model name, and caveat against the source paper.
  - Check paragraph lengths (`<= 5` sentences), tweet blurb (`<= 280` chars), zero banned AI-tell or CS197 terms, spell-check (`Brando Miranda` and all co-author names per [Trigger Rule 79](../../rules/responses.md#trigger-rule-79)), and 1-to-1 Bigfoot `[^key]` footnote matching.
  - Verify extracted PNG figures visually via `read_file`.
- **No auto-triggered model quality assurance (QA):** following [Hard Rule 3](../../rules/safety-and-models.md#hard-rule-3), running this skill never starts a model-reviewer QA pass on its own and does not mention QA in replies when none was requested; run `light QA` (1 model, 1 stage), `mid QA` / `qa` (2 stages, stepping up one tier smarter or running a fresh ultra-critical pass at max), or Mega QA ([Trigger Rule 97](../../rules/safety-and-models.md#trigger-rule-97): four independent reviewers) when he says mega QA or its standing occasions apply.
