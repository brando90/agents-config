# Slide decks

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/slides-commit/references/slides.md>

**TLDR:** Full rule text for the `slides-commit` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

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
