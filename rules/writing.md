# Writing: detailed rules

**Doc link:** <https://github.com/brando90/agents-config/blob/main/rules/writing.md>

**TLDR:** Read the matching sections when routed here by `~/agents-config/INDEX_RULES.md`.

## Trigger Rule 13

**Load the research-writing guide before top-venue paper work.** Apply to
NeurIPS, ICML or ICLR-style work, including LaTeX edits, claims, numbers,
tables, artifact and citation choices, and proof or result validity.
Follow the Scientific Rigor and Sentence-Level Prose Discipline sections
of the [machine learning writing guide](../writing/ml_research/ml_research_writing.md).

- **Check sentences while drafting.** Read aloud and check claim count,
  citation count and word count for every sentence that will ship.
- **Keep LaTeX prose one sentence per line.** Break after each full
  sentence and never mid-sentence (LaTeX Source Layout). Check with
  `python3 ~/agents-config/scripts/latex_sentence_lines.py --check FILE.tex`.
- **Use train, validation (val) and test** (Data-Split Names). Avoid
  “dev set” and “development panel”. Keep sections in separate files, from
  `00_abstract.tex` through `990_appendix_*.tex`. Put the preamble and
  `\input` list in `main.tex` so parallel editors can work in separate files.
- **Pick and name the template** when starting or reframing the paper.
  [Neel Guha's eight paper archetypes](../writing/ml_research/paper-archetypes.md)
- **Load the terminology skill too.** Define one term per concept and
  reuse it exactly (Rule 85).
  [Scientific terminology skill](../skills/scientific-terminology/SKILL.md)

**For reviewing, refereeing or giving paper feedback, follow the review
recipe.** It replaces the drafting guide for that task.
[Paper review skill](../skills/review-paper/SKILL.md)

## Trigger Rule 21

**Load the introduction guide before drafting or revising a paper's
introduction.** Follow its Stanford CS197 six-move structure, voice,
citation discipline and compile workflow. Apply the general writing guide
under Rule 13 when both apply.
[Introduction guide](../writing/ml_research/write-intro.md)

## Trigger Rule 22

**Load the abstract guide before drafting or revising a paper abstract.**
Follow its six-move CS197 structure at about 150 words and provide alternate
openings. Lead with the failure mode, name the metric, use memorable terms
and concrete numbers, and end with the research vision. In LaTeX, add or
retain `% CS197 move ...` comments just above the corresponding sentences.
Apply Rule 13 when it also applies.
[Abstract guide](../writing/ml_research/write-abstract.md)

## Trigger Rule 25

**Load the personal-blog guides for Brando's site.** Apply to drafting,
revising, polishing or publishing posts, including rough ideas intended for
the site and requests referencing `~/brandomiranda/`, his scalable oversight
post, agents-config post or recent blog style. Read
[blog rules](../writing/blog/rules.md), [blog voice](../writing/blog/blog_writing.md)
and the [post guide](../writing/blog/write-blog-post.md) before acting.
If the site is local, skim the recent anchor posts named in the blog rules.

**Write in direct first person around one central question.** Keep the
technical reasoning rigorous, short and memorable. State uncertainty
honestly, follow the Jekyll mechanics and apply Rules 23–24. For a Stanford
AI Lab (SAIL) or other lab research blog, use its workflow. For a requested
personal adaptation of a SAIL-style post, read both routes and state which
format you are writing in.
[Lab blog workflow](../workflows/blog-posts.md)

## Trigger Rule 29

**Turn screenshots into a numbered question packet on exact `Q go`.**
When screenshots come with that phrase, follow the
[screenshot intake workflow](../workflows/question-screenshot-ingest.md).

1. Save the images to root-level `questions/<NN>_<slug>/assets/` and
   transcribe the handwritten question.
2. Create `README.md`, `transcription.md`, `pre_prompt.md`, `PROTOCOL.md`,
   `coding_agent_prompt.md` and `issue.md`. Open the GitHub issue from
   `issue.md`.
3. Use only the review tier explicitly requested under Hard Rule 3.
   Commit only relevant files, push to `main` and verify `origin/main`.

## Trigger Rule 30

**Load the poster guide before creating or revising a conference,
workshop or paper poster.** Use the Stanford Beamer poster template
(`RylanSchaeffer/Stanford-LaTeX-Poster-Template`), Gemini theme and XeLaTeX.
Ingest the paper from the arXiv source tarball first, then repo `.tex`,
then PDF scraping. Map the six moves to poster blocks within 800 words.
Design for an exhausted passerby, with figures carrying the motivation,
intuitive results and takeaway. Follow the size, column, banner and QR
settings. Compile, render and inspect the poster. Apply Rule 13 for
voice and Rules 23–24 for language.
[Poster guide](../writing/ml_research/write-poster.md)

## Trigger Rule 31

**Load the lab-blog guides before writing a SAIL post or roundup.** Use
them for lab explainers of papers and “SAIL at ICML/NeurIPS/CVPR <year>”
conference roundups, including their Google Forms. Read the
[SAIL blog skill](../skills/sail-blog-writing/SKILL.md) and
[SAIL post guide](../writing/ml_research/write-sail-blog-post.md).

**Follow the source and review order.** Use the guides' paper-ingestion
order and prepare the applicable deliverables (full SAIL-format explainer,
optional teaser, roundup blurb and editor pitch). Get coauthor sign-off
and submit pull requests to `StanfordVL/sail-blog` on the `source` branch.
Never publish directly. Use Rules 23–24 and 85, plus
`ml_research_writing.md` antipattern #15 on AI-tell phrasing. For Brando's
personal site use `writing/blog/` and Rule 25.
[SAIL format spec](../workflows/blog-posts.md)

## Trigger Rule 32

**Load the thread guide before announcing a paper or release on X.**
Use the CoDaPO-style 6–9 post structure and programmatically verify
at most 280 characters per post. Use only numbers from the paper and
preserve hedges. Omit author handles by default and follow the anonymity
and private-repo instructions. Deliver a repo file, pull request and one
review email per paper. Offer the accompanying LinkedIn post (Rule 33).
For a full launch bundle with a project page, thread, blog and links, also
read the launch workflow.
[Thread guide](../writing/ml_research/write-tweet-thread.md) ·
[Format and voice](../workflows/tweprints.md) ·
[Launch workflow](../workflows/research-launch-stack.md)

## Trigger Rule 33

**Load the LinkedIn guide before announcing a paper or release there.**
Write about 350–500 words in the CoDaPO format. Open with excitement,
title and venue, then credit the institutional collaboration. Present
the problem, diagnosis, ➡️ method components, exact-number result bullets,
links and hashtags in that order. For large author lists defer to the user
on who to name. Follow anonymity and private-repo instructions. Deliver a
repo file, pull request and one review email per paper, bundled with the X
thread when both ship.
[LinkedIn guide](../writing/ml_research/write-linkedin-post.md)

## Trigger Rule 35

**Commit a current PDF with paper-source edits.** Build when the semantic
edit is complete, including changes to paragraphs, figures, tables, macros,
citations and section placement in `.tex` or `.bib`. Cosmetic changes
need no per-edit build. Track the PDF at each active venue's paper-directory
root (e.g., `paper_latex_and_notes/ICLR_2027_VeriBench/00_main_iclr_2027.pdf`),
readable on GitHub next to the sources. Include the current rebuilt PDF in
the same commit as any `.tex` or `.bib` changes.

1. **Probe the toolchain** with `command -v tectonic || command -v latexmk`.
   Prefer `tectonic`, which resolves the bibliography in one pass. Fall back to
   `latexmk -pdf -interaction=nonstopmode -f -outdir=_build <main>.tex`.
   Brando's personal Mac has TeX Live at
   `/usr/local/texlive/2024/bin/universal-darwin` with latexmk and no tectonic.
   The Vals MacBook Air has Homebrew tectonic and no TeX Live. Exit 127
   indicates a missing command. Put auxiliary files in gitignored `_build/`.
2. **Start the build in the background and keep working.** After a substantive
   edit, read `_build/STATUS` and `_build/compile.log`. Fix `FAILED`,
   `^!` errors and undefined references or citations before reporting done.
   Verify the PDF and status refreshed when a hook handles the edit.
   Claude's PostToolUse hook generally sees only Edit/Write. Compile by hand
   after a Bash edit, such as `sed`, Python or a redirect.
3. **Keep hooks venue-agnostic.** A project hook such as VeriBench's
   `.claude/hooks/compile_paper_on_edit.sh` must match every
   `paper_latex_and_notes/<VENUE_DIR>/`. When adopting the pattern,
   ignore `_build/`, add `!<main>.pdf` if PDFs are ignored, and record
   the paper folder and main file in the project's `CLAUDE.md`. Put the
   ignore and negation entries in `.gitignore`.

**Keep Mac PDFs current for every editor.** Cursor, shell and Codex edits
and `git pull` do not fire the Claude hook. Each Mac runs
`scripts/paper_watch.py` as a launchd user agent. Install it with
`bash ~/agents-config/scripts/install_paper_watch.sh ~/veribench [more repos]`.
The `com.brando.paper-watch` service restarts at login or on crash and
polls `paper_latex*/<VENUE>/` every 2 s. When a `.tex`, `.bib`, style or figure
file changes, it runs the repo's compile hook or uses `latexmk` if absent,
refreshing the tracked `00_main_*.pdf`. Check
`~/Library/Logs/paper_watch.log` and
`launchctl print gui/$(id -u)/com.brando.paper-watch`. Open the PDF in the
Cursor viewer for automatic reload. Still verify freshness at commit time.

**Build both PDFs when supplementary material is toggleable.** Use `make`
and commit the venue PDF (`00_main_<venue>.pdf`, without supplementary)
and arXiv PDF (`00_main_arxiv.pdf`, with supplementary) together.
[Supplementary switch and build](#trigger-rule-89)

## Trigger Rule 40

**Commit slide decks with fresh, verified siblings.** Apply when adding,
editing or committing `.pptx`, `.key`, `.ppt` or `.odp`, including exports
from Google Slides or Keynote. Edit the source deck, regenerate its
derivatives and commit them together. Text-authored decks (e.g., Marp)
have a separate authoring workflow.

- **Use the full source filename.** Every format gets a rendered PDF
  (e.g., `<deck>.pptx.pdf`, such as `Thesis Plan.pptx.pdf`). Cursor opens
  it with `tomoki1207.pdf`. PowerPoint `.pptx` also gets `<deck>.pptx.md`
  with slide titles, nested bullets, tables, speaker notes and image counts
  for searchable text and readable diffs. Export Keynote directory packages
  as single-file `.key` first. Both checks reject package directories.
  Keep extensions lowercase and preserve spaces, punctuation and the
  original extension in derivative names. A rule such as `!**/*.pptx.pdf`
  can override a blanket `*.pdf` ignore when the parent directory is visible.
- **Record source and derivative hashes.** The repo-root `.slide-sync.json`
  stores the SHA-256 of the deck and every required derivative. Use hashes
  for freshness, with no reliance on mtimes or a Markdown header hash
  alone. Write a derivative's manifest entry only after successfully
  producing it, so a failed render keeps the check failing. Both checks
  cover the full derivative set. Reject `--check --md-only` and
  `--check --pdf-only`.
- **Use the sync tool.** Run `python3 ~/agents-config/scripts/sync_slide_decks.py`
  without arguments to sync every deck under the current Git repo root.
  `--check` verifies the working tree, `--check-staged` verifies the index
  for pre-commit, `--md-only` skips rendering when no converter is
  installed, and `--force` regenerates all. Use Python 3.8+ standard
  library, with no pip install.
- **Check staged files with NUL-delimited Git paths.** The pre-commit
  check uses Python with `-z` and `--diff-filter=ACMRTDU`, including
  renames, type changes and unresolved merges. Fail on Git inspection
  errors. Avoid filtering quoted names from `git diff --cached --name-only`.
- **Render with a scratch profile.** Use LibreOffice
  (`soffice --headless --convert-to pdf` with scratch
  `-env:UserInstallation`). Stage output to a temporary file and move
  it into place. Install with `brew install --cask libreoffice` on macOS
  or the distro package on Linux. The macOS Keynote/AppleScript fallback
  requires granting the calling terminal Automation permission
  interactively in System Settings → Privacy & Security → Automation.
  Without it the fallback can return `-600 Application isn't running`.
- **Install the hook in new repos.** Run `sync_slide_decks.py --install-hook`.
  It finds the effective directory with `git rev-parse --git-path hooks`
  (including `core.hooksPath` and linked worktrees) and installs a standalone
  `slide-deck-sync-check`. If pre-commit already exists, add the line it
  prints where it can run, before any early exit. Add the needed
  `.gitignore` negations and commit `.slide-sync.json`.

**Use the PowerPoint-only backup exception only on request.** Set
`"backup_only": true` for that deck in `.slide-sync.json`, and record the
live link and verified revision in the project. The tool tracks the export
hash and checks that PDF and Markdown companions are absent. Applies to
`defense/defense_slides.pptx` in the thesis repo as of 12-03-2026.

## Trigger Rule 60

**Load the technical explainer guide before teaching a concept.** Apply
to concepts, algorithms, derivations, notation or convention references,
method walkthroughs (including Brando's), onboarding, internal teaching
and requests to explain a gap or explain in detail.
[Technical explainer guide](../writing/explanations/technical-explainer-style.md)

- **Open each section with a bold claim sentence.** Make the bold
  sentences carry the argument. Use 1–3 sentence paragraphs, second person,
  first-use symbol glosses and explicit notation collisions with reasons.
  Pair each formula with a verifiable numeric example. Put the obvious
  objection in a bold question and `TL;DR` at the bottom only.
- **Make equations readable.** Use `\underbrace{...}_{\text{plain English}}`
  to annotate, `\boxed{}` for definitions and results (about one per
  section, no intermediate algebra), standalone display math with a
  sentence before and after each equation, and `\begin{aligned}` for
  derivation chains.
- **Use the guide's antipattern table and dispatch prompt.** Apply
  Hard Rule 10 and Rules 16 and 23–24 even when the reader is Brando.
  The file header and bottom `TL;DR` both apply.

**Use the paper style for venue prose.** Rule 13 and this style are
mutually exclusive. Rewrite the explainer before putting it into the
paper and drop the teaching devices entirely.
[Machine learning writing guide](../writing/ml_research/ml_research_writing.md)

## Trigger Rule 85

**Load the terminology skill for all machine learning research writing.**
Before writing, editing, reviewing or summarizing papers, appendices,
reports, research Docs, results, posters, slides or supplied AI drafts,
define one term per concept and reuse it exactly. Flag competing names
and propagate a rename everywhere. Avoid synonyms for style.
[Scientific terminology skill](../skills/scientific-terminology/SKILL.md)

## Trigger Rule 89

**Cap core appendices and build two PDFs from one source.** Apply when
adding, expanding, organizing or compiling a research paper's appendix or
supplementary material (e.g., `paper_latex_and_notes/<VENUE_DIR>/`), or
preparing venue and arXiv versions.

1. **Keep the core appendix within about 1.5× the main body.** Exclude
   references from the body count. A four-page body allows about six
   appendix pages, and an eight- to nine-page body allows about 12–14.
   Keep core derivations, proofs and primary ablations here.
2. **Put overflow after `\appendix`, behind a switch.** Move exhaustive
   per-model and per-task tables, transcripts, failure ledgers and secondary
   sweeps to a separate file such as `10-supplementary.tex` or
   `995_supplementary.tex`. Use
   `\newif\ifsupplementary\ifdefined\withsupplementary\supplementarytrue\else\supplementaryfalse\fi`.
   In the main body and core appendices, refer to “the supplementary
   material” in prose and avoid supplementary-only `\label{...}` references.
   Check that the no-supplementary build has zero undefined `??` references.
3. **Track the venue and arXiv PDFs.** Compile `00_main_<venue>.tex` or
   `main.tex` with `\supplementaryfalse` into `00_main_<venue>.pdf` with
   body, references and core appendix. Use a thin three-line
   `00_main_arxiv.tex` wrapper setting
   `\def\withsupplementary{1}\input{00_main_<venue>}` to build
   `00_main_arxiv.pdf` with the supplementary section. Update `Makefile`
   so `make` builds both cleanly, and commit both refreshed PDFs with
   any semantic `.tex` or `.bib` edit.
   [Same-commit build rule](#trigger-rule-35)

## Trigger Rule 91

**Deliver maths to Brando as a LaTeX-typeset PDF.** Apply to derivations,
equations, proofs, loss or metric formulas and explanations needing symbols,
including work for his projects. Keep plain-text and Unicode maths out of
chat, email and Docs.
[Derivation PDF guide](../writing/ml_research/write-derivation-pdf.md)

1. **Write the full derivation.** At the top, state in words and equations
   what the result establishes and where its conclusions stop. Include
   applicable assumptions and which moments or features a metric or loss
   can learn (e.g., first moments or linear features only). Define every
   symbol at first use, show every step, box the final formulas and include
   a table per term for a multi-term loss or metric. Test any superiority
   claim experimentally, including claims with limited data, or mark it
   untested.
2. **Put the `.tex`, `.md` and `.pdf` in the GitHub experiment folder
   on main.** Use no branch or pull request. Check that GitHub renders the
   math in the Markdown.
   [Experiment folder naming](research.md#trigger-rule-88)
3. **Put the same three files in Google Drive.** Share with anyone with
   the link as Commenter. Fall back to Viewer if comment access is
   unavailable. In Google Docs use actual equations or rendered LaTeX
   images. Keep raw LaTeX and plain-text equations out.
4. **Date and verify.** Put the date in the title and at the top of the
   body, with an As-of line for each update. Render using `pdftoppm` and
   inspect each page for cutoffs and undefined symbols. Open the Drive
   link before sending it.
   [Dates and updates](responses.md#trigger-rule-90)
5. **Send the PDF link first.** Follow with the Doc and GitHub links as
   each becomes ready.
