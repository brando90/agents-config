# Workflow: Repo Init — Migrating to agents-config

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/repo-init/references/repo-init.md>

**TLDR:** Onboard an existing or new repo to the
`~/agents-config/` three-layer system (global rules → workflow refs →
per-repo `CLAUDE.md` + uppercase `AGENTS.md`). Run this once per new repo and
again whenever the global rules drift from what the repo expects.

---

## Why migrate

Old pattern: each repo had a monolithic `CLAUDE.md` (or `/init` command) with all rules, machine config, and project docs baked in. This leads to drift, duplication, and stale instructions across repos.

New pattern: global rules and machine/workflow docs live in `~/agents-config/`. Each project's `CLAUDE.md` redirects to agents-config first, then contains only project-specific instructions.

There are two tiers of migration:
- **Minimal** (recommended for most projects): Add the redirect header to `CLAUDE.md`, keep project docs inline, and add uppercase `AGENTS.md`. This is what most repos need.
- **Full split** (when instructions are lengthy, duplicated or mostly task-specific; measure bytes/words as well as lines): Split project docs into `docs/agent-docs/` with a project-level `INDEX.md`. See `~/agents-config/README.md` § "Migrating from a Monolithic CLAUDE.md" for the full split procedure.

This checklist covers the **minimal** tier.

**Layout:** onboarding is also the moment to check the repo's root against the four-bucket
layout — `experiments/`, `paper_latex_and_notes/`, `src/`, and an optional data bucket.
See [`research-repo-layout.md`](../../expt-folders/references/research-repo-layout.md) (Trigger Rule 49) for the canonical
tree, the "where does X go?" table, and the staged migration procedure.

---

## Migration checklist

### 1. Add the redirect header to the project's `CLAUDE.md`

Start with one project title and the steps the client must follow. Use the
[shared authoring guide](../../../docs/instruction-audit/README.md#write-agent-instructions)
for both entries and the body of each Cursor rule. Preserve the Cursor activation fields.

```markdown
# Work on PROJECT

Refresh the shared rules at the start of a task. If the checkout is missing, run
`git clone https://github.com/brando90/agents-config.git ~/agents-config`.
Run `git -C ~/agents-config pull --ff-only` when it already exists.
Offline, use the local copy. Read `~/agents-config/INDEX_RULES.md` and its matching rules.

When writing agent rules, follow the [pcattori authoring guide](../../../workflows/URL).
```

Replace `PROJECT` with the repository name and `URL` with
<https://github.com/brando90/agents-config/blob/main/docs/instruction-audit/README.md#write-agent-instructions>.

### 2. Add uppercase `AGENTS.md` for Codex / other agents

Use the same startup and authoring instructions in the project root's `AGENTS.md`.
Tell the agent to read [the project's rules](#4-keep-project-specific-content)
in the repository's `CLAUDE.md` before working. Keep local paths relative to the entry.

### 3. Remove stale init patterns

Remove from the project's `CLAUDE.md`:
- Old `@/dfs/...` or `@/path/to/...` references that pointed to cluster-specific CLAUDE.md copies
- Duplicated machine-specific instructions that now live in `~/agents-config/machine/`
- Duplicated workflow instructions (QA, experiments, git worktrees) that now live in `~/agents-config/workflows/`
- Any `/init` slash command definitions that were bootstrapping what agents-config now handles

### 4. Keep project-specific content

The project's `CLAUDE.md` and `AGENTS.md` should still contain the standing publication rule, in these words:

> Commit and push directly to `main`, following the owner's standing instruction.
> Inspect changes and preserve concurrent work: `git pull --rebase` before pushing,
> never force-push, and never clobber in-flight edits. Each piece of work lives in
> `experiments/<name>/` on `main`, never in a long-lived branch. Use
> `experiments/NN_<setup_name>_start_<DDMonYYYY>/` as the canonical record.
> Do not create branches or pull requests for that work. Shared files such as
> `README.md`, `AGENTS.md`, `CLAUDE.md` and the manuscript stay where they belong.

The detailed procedure is [Trigger Rule 81](../../repo-publish/references/publish-to-main.md#trigger-rule-81). Do not replace it with a feature branch or a pull request.

The project's `CLAUDE.md` should still contain:
- Project overview and architecture
- Build / test / run commands specific to the project
- Dataset and file format conventions
- Environment variables specific to the project
- Key entry points
- Experiment-specific details (Harbor adapters, metrics, etc.)

### 5. Verify actual global instruction files

Claude Code's user-wide instruction file is `~/.claude/CLAUDE.md` (under the
active `CLAUDE_CONFIG_DIR` for a separate profile). Preserve any local content
and add a reference to the shared entry when missing. A Claude `@` import of
the small shared `CLAUDE.md` is supported; do not eagerly import the large
on-demand rule files. A home-level `~/CLAUDE.md` is only an ancestor instruction,
so it does not replace the user-wide file for projects outside the home tree.
Codex uses `$CODEX_HOME/AGENTS.md` (normally `~/.codex/AGENTS.md`); check for a
nonempty `AGENTS.override.md` that would take precedence. Other clients follow
[their own discovery rules](../../../docs/instruction-audit/README.md#client-compatibility).
Verify resolved paths, nonempty contents and what a fresh session actually
loads. Existing running sessions are not automatically proven reloaded.

### 5a. Optional home-level compatibility symlinks

```bash
# These should already exist (one-time setup):
ls -la ~/CLAUDE.md              # → ~/agents-config/CLAUDE.md
ls -la ~/.codex/AGENTS.md       # → ~/agents-config/AGENTS.md

# If missing or stale (backs up existing non-symlink files, then force-creates symlinks):
[ -f ~/CLAUDE.md ] && [ ! -L ~/CLAUDE.md ] && mv ~/CLAUDE.md ~/CLAUDE.md.bak
[ -f ~/.codex/AGENTS.md ] && [ ! -L ~/.codex/AGENTS.md ] && mv ~/.codex/AGENTS.md ~/.codex/AGENTS.md.bak
ln -sf ~/agents-config/CLAUDE.md ~/CLAUDE.md
mkdir -p ~/.codex
ln -sf ~/agents-config/AGENTS.md ~/.codex/AGENTS.md
ln -sf ~/agents-config/AGENTS.md ~/AGENTS.md       # optional compatibility
ln -sf ~/agents-config/AGENTS.md ~/agents.md       # legacy home-level compatibility
```

### 6. Test the chain

After migration, verify the full routing chain works:
1. Active Claude user file → shared `CLAUDE.md` → `~/agents-config/INDEX_RULES.md`; verify the optional home-level link separately
2. `~/agents-config/INDEX_RULES.md` → global rules + doc routing
3. `~/project/CLAUDE.md` → starts with the shared-rule route, then project docs
4. `~/project/AGENTS.md` → exists and redirects to both `INDEX_RULES.md` and `CLAUDE.md`
5. Agent loads the right machine config for current environment

### 7. Create the `~/<project>` symlink on every node (REQUIRED)

If the repo lives in `/dfs/scratch0/<user>/` but has no `~/<project>` symlink on a given SNAP node, tooling that assumes `~/<project>/...` paths silently breaks on that node. The `snap.md` new-node-setup loop only runs at initial node bring-up, so newly-migrated repos need an explicit relink:

```bash
bash ~/agents-config/scripts/relink-dfs-projects.sh
```

This is idempotent (only creates missing links). Run it on every SNAP node where the new repo should be accessible via `~/<project>`. Do this before marking the migration checklist entry below as `[x]`.

---

## Migrated repos

Track repos that have completed migration:

- [x] `~/veribench/` — migrated 2026-04-02, GitHub fallback added 2026-04-10
- [x] `~/veribench-dt/` — migrated 2026-04-10
- [x] `~/veribench-deps/` — migrated 2026-04-10
- [x] `~/veri-veri-bench/` — migrated 2026-04-07, GitHub fallback added 2026-04-10
- [x] `~/agentic-nl-fl-maths/` — migrated 2026-04-07, GitHub fallback added 2026-04-10
- [x] `~/cert-judge/` — migrated 2026-04-10
- [x] `~/formal-6-437/` — migrated 2026-04-10
- [x] `~/harbor-fork/` — migrated 2026-04-10
- [x] `~/KoyejoLab-Crucible/` — migrated 2026-04-10
- [x] `~/KoyejoLab-Memorization-Scoring-vs-Sampling/` — migrated 2026-04-10
- [x] `~/lean-ebm/` — migrated 2026-04-10
- [x] `~/no-gold-ref-judge/` — migrated 2026-04-10
- [x] `~/verina/` — migrated 2026-04-10
- [x] `~/pass-tests-fail-proofs-/` — migrated 2026-04-07, GitHub fallback added 2026-04-10
- [x] `~/tvdmi-judge-asymptotics/` — migrated 2026-04-07, GitHub fallback added 2026-04-10
- [x] `~/diversity-for-predictive-success-of-meta-learning/` — migrated 2026-04-11
- [x] `~/ultimate-utils/` — migrated 2026-04-14
- [x] `mercury2 ~/` (home dir) — migrated 2026-04-14, machine config added
- [x] `~/htdr/` — migrated 2026-04-15, NeurIPS position paper with split .tex sections
- [x] `~/agent-sync/` — onboarded 11-12-2026 (`AGENTS.md`, `CLAUDE.md`, `.cursor/rules/project.mdc`)
