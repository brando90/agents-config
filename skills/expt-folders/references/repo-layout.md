# Research repo layout

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/expt-folders/references/repo-layout.md>

**TLDR:** Full rule text for the `expt-folders` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 49

**Keep at most four top-level buckets.** Apply when adding root files or directories
to a research repo, onboarding it or tidying its layout.

- `experiments/` holds experiment-specific code, prompts, data, results and checkpoints
  under Rule 39, including importable code.
- `paper_latex_and_notes/` holds papers, notes, blog posts, talks, paper-support scripts and
  the technical report ([Rule 93](../../mega-tech-report/references/technical-report.md#trigger-rule-93)). It is the repo's only LaTeX folder.
  Never add a root `latex/`.
- `src/` holds shared code, prompts and tools, such as `src/py_src/`, `src/prompts/`
  and `src/scripts/`. Promote live experiment infrastructure here.
- `<name>_dataset/` or `data/` holds the shipped data artifact, only if the repo ships one.

**Allow only standard root entries.** Keep `README.md`, `CLAUDE.md` and `AGENTS.md`,
`LICENSE`, one package config, one lockfile, one setup script, `tests/` and dotfiles.
Put ambiguous items under `experiments/`. Use `.gitignore` for generated or ephemeral
files such as `tmp/`, `_build/`, caches or a lone `*_cache.json`. Never add a fifth
bucket, a directory for a single file, or an empty directory.

**Move unrelated work out safely.** Copy it somewhere safe before `git rm`. Confirm
that it falls outside the project's purpose. Check consumers beyond `git grep`,
including continuous integration (CI), other repos and people's workflows.

**Inventory in-flight work before moving paths.** Run `git worktree list`,
`gh pr list` and `git diff --name-only origin/main...<branch> | cut -d/ -f1` for
every unmerged branch. Move untouched paths now and announce a coordinated date for
the rest after open pull requests land. Branch additions and stale path strings can
bring old directories back.

**Move with `git mv` and verify the rename.** Use `git diff --cached -M --name-status`
to check for `R100 old new` (the `--stat` view uses `{old => new}/f`). Preserve
`git log --follow` and `git blame` history. Update packaging, CI, hooks, `CLAUDE.md`,
imports and runnable references. Preserve frozen manifests, recorded results and
archived READMEs. Check three failure modes.

1. Exercise hooks and CI path globs that can silently fall through, such as
   `*/paper_latex/*` in a `case` matcher.
2. If moving under `src/` breaks an implicit `sys.path` import, add `pythonpath` in
   the same commit and run the tests.
3. Recheck relative paths inside the moved files.

Leave the dated old-to-new map in the repo's `LAYOUT.md`, keeping it out of rules
files and project `CLAUDE.md`. Follow the full
[research repo layout procedure](../../../workflows/research-repo-layout.md).
