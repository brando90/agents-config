---
name: paper-build
description: Use when editing paper source or its appendix, rebuilding PDFs, or preparing venue and preprint versions.
---

# Commit a current PDF with every paper edit

**After each semantic edit** to `.tex` or `.bib` (paragraphs, figures, tables, macros, citations, section placement), rebuild and commit the refreshed PDF in the same commit as the source. Cosmetic changes need no per-edit build. Track each active venue's PDF at its paper-directory root (`paper_latex_and_notes/<VENUE_DIR>/00_main_<venue>.pdf`) so it reads on GitHub next to the sources.

1. **Probe the toolchain** with `command -v tectonic || command -v latexmk`. Prefer `tectonic`; fall back to `latexmk -pdf -interaction=nonstopmode -f -outdir=_build <main>.tex`. Exit 127 means a missing command; each host's installed tools are in your `paper-build` settings. Keep auxiliary files in gitignored `_build/`.
2. **Build in the background and keep working.** After a substantive edit, read `_build/STATUS` and `_build/compile.log`. Fix `FAILED`, `^!` errors and undefined references or citations before reporting done. If a hook handles the edit, verify the PDF and status refreshed. Claude's PostToolUse hook generally sees only Edit and Write, so compile by hand after a Bash edit (`sed`, Python, a redirect).
3. **Keep hooks venue-agnostic.** A project hook such as `.claude/hooks/compile_paper_on_edit.sh` must match every `paper_latex_and_notes/<VENUE_DIR>/`. When adopting it, ignore `_build/`, add `!<main>.pdf` to `.gitignore` if PDFs are ignored, and record the paper folder and main file in the project's `CLAUDE.md`.
4. **Verify freshness at commit time.** Cursor, shell and Codex edits and `git pull` do not fire the hook. Each Mac runs `scripts/paper_watch.py` as a launchd user agent (install with `bash ~/agents-config/scripts/install_paper_watch.sh <repo> [more repos]`), which polls `paper_latex*/<VENUE>/` every 2 s and refreshes the tracked `00_main_*.pdf`. Check `~/Library/Logs/paper_watch.log` and `launchctl print gui/$(id -u)/<label>`, with the label from your settings.

## Appendix and supplementary material

**When adding or expanding an appendix,** keep the core appendix within about 1.5x the main body, references excluded: a four-page body allows about six appendix pages, an eight- to nine-page body about 12-14. Core derivations, proofs and primary ablations stay there.

**Put overflow after `\appendix`, behind a switch.** Exhaustive per-model and per-task tables, transcripts, failure ledgers and secondary sweeps go in a separate file such as `10-supplementary.tex` or `995_supplementary.tex`, gated by `\newif\ifsupplementary\ifdefined\withsupplementary\supplementarytrue\else\supplementaryfalse\fi`. In the main body and core appendices, say "the supplementary material" in prose and avoid supplementary-only `\label{...}` references. Check that the no-supplementary build has zero undefined `??` references.

**Build two PDFs from one source.** Compile `00_main_<venue>.tex` or `main.tex` with `\supplementaryfalse` into `00_main_<venue>.pdf` (body, references, core appendix). A three-line `00_main_arxiv.tex` wrapper setting `\def\withsupplementary{1}\input{00_main_<venue>}` builds `00_main_arxiv.pdf` with the supplementary section. Update the `Makefile` so `make` builds both cleanly, and commit both refreshed PDFs with any semantic `.tex` or `.bib` edit.

## Rules of engagement

**Authorized:** building and committing the PDFs with each semantic edit; installing the paper watcher on a Mac.
**Ask only when:** the rules name no case.
**Ends when:** one commit holds the source edit and its refreshed PDF(s), with no `FAILED`, `^!` error or undefined reference.

**Rule aliases:** [Trigger Rule 35](references/paper-build.md#trigger-rule-35), [Trigger Rule 89](references/paper-build.md#trigger-rule-89), [Guideline Rule 24](references/paper-build.md#guideline-rule-24)
