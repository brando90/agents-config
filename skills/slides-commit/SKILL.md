---
name: slides-commit
description: Use when adding, editing or committing a .pptx, .key, .ppt or .odp slide deck.
---

# Commit each slide deck with fresh siblings

**Before committing a `.pptx`, `.key`, `.ppt` or `.odp`,** including Google Slides or Keynote exports, edit the source deck, regenerate its derivatives and commit them together. Text-authored decks such as Marp have a separate workflow.

1. **Sync.** Run `python3 ~/agents-config/scripts/sync_slide_decks.py` with no arguments to sync every deck under the Git repo root. `--check` verifies the working tree, `--check-staged` the index (pre-commit), `--md-only` skips rendering when no converter is installed, `--force` regenerates all. It uses Python 3.8+ standard library only.
2. **Name siblings from the full source filename.** Every format gets a rendered PDF, `<deck>.pptx.pdf` (for example `Thesis Plan.pptx.pdf`), which Cursor opens with `tomoki1207.pdf`. A `.pptx` also gets `<deck>.pptx.md` with slide titles, nested bullets, tables, speaker notes and image counts. Export a Keynote directory package as a single-file `.key` first; both checks reject package directories. Keep extensions lowercase and keep spaces, punctuation and the original extension. Where `*.pdf` is ignored, add `!**/*.pptx.pdf` once the parent directory is visible.
3. **Record hashes.** The repo-root `.slide-sync.json` stores the SHA-256 of the deck and every required derivative. Judge freshness by hashes, never by mtimes or a Markdown header hash alone. Write a derivative's entry only after producing it, so a failed render keeps the check failing. Both checks cover the full derivative set; reject `--check --md-only` and `--check --pdf-only`.
4. **Render with LibreOffice:** `soffice --headless --convert-to pdf` with a scratch `-env:UserInstallation`, written to a temporary file and moved into place. Install with `brew install --cask libreoffice` on macOS or the distro package on Linux. The macOS Keynote/AppleScript fallback needs the calling terminal granted Automation permission interactively (System Settings, Privacy & Security, Automation); without it the fallback can return `-600 Application isn't running`.

## In a new repo

Run `sync_slide_decks.py --install-hook`. It finds the hooks directory with `git rev-parse --git-path hooks` (covering `core.hooksPath` and linked worktrees) and installs a standalone `slide-deck-sync-check`. If a pre-commit hook exists, add the line the installer prints where it can run, before any early exit. Add the needed `.gitignore` negations and commit `.slide-sync.json`.

The pre-commit check reads staged paths with Python, `-z` and `--diff-filter=ACMRTDU` (renames, type changes, unresolved merges), fails on Git inspection errors, and never filters quoted names from `git diff --cached --name-only`.

## PowerPoint-only backup exception

Use it only on request. Set `"backup_only": true` for that deck in `.slide-sync.json` and record the live link and verified revision in the project. The tool then tracks the export hash and checks that the PDF and Markdown companions are absent. Decks that use it are in your `slides-commit` settings.

## Rules of engagement

**Authorized:** regenerating the siblings, updating `.slide-sync.json` and committing them with the deck; installing the hook in a new repo.
**Ask only when:** the Keynote fallback needs Automation permission, which is granted interactively.
**Ends when:** the deck, its siblings and `.slide-sync.json` are in one commit and `--check` passes.

**Rule aliases:** [Trigger Rule 40](references/slides.md#trigger-rule-40)
