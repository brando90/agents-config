# Paper builds and appendices

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/paper-build/references/paper-build.md>

**TLDR:** Full rule text for the `paper-build` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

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

## Guideline Rule 24

**Recompile and commit paper PDFs after a semantic `.tex` edit.** Follow mandatory
Trigger Rule 35.
