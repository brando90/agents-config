---
name: repo-init
description: Use when onboarding a new or existing repository to agents-config, adding or fixing its CLAUDE.md and AGENTS.md redirect, or checking that a project loads the shared rules.
---

# Onboard a repository to agents-config

Follow [the migration checklist](references/repo-init.md#migration-checklist) in order. It is the minimal tier; for lengthy, duplicated or mostly task-specific instructions (measure bytes and words, not only lines) use the full split in the [README](../../README.md) section "Migrating from a Monolithic CLAUDE.md". While onboarding, also check the repo root against the [four-bucket layout](../expt-folders/references/research-repo-layout.md).

1. **Add the redirect header to the project's `CLAUDE.md`** from the template in [step 1 of the checklist](references/repo-init.md#migration-checklist): replace `PROJECT` with the repository name and make the authoring-guide link point at the URL the step names. Apply the shared [authoring guide](../../docs/instruction-audit/README.md) to both entries and each Cursor rule body, preserving Cursor activation fields.
2. **Add uppercase `AGENTS.md` at the project root** with the same startup and authoring instructions, telling the agent to read [the project's rules](references/repo-init.md#4-keep-project-specific-content) in `CLAUDE.md` before working. Keep local paths relative to the entry.
3. **Remove stale init patterns from `CLAUDE.md`:** `@/dfs/...` or `@/path/to/...` references to cluster-specific copies, duplicated machine-specific instructions (now in `~/agents-config/machine/`), duplicated workflow instructions (QA, experiments, git worktrees) and `/init` slash command definitions.
4. **Keep project-specific content.** `CLAUDE.md` and `AGENTS.md` keep the standing publication rule in the exact words of [step 4](references/repo-init.md#4-keep-project-specific-content), never replaced by a feature branch or pull request ([Rule 81](../repo-publish/references/publish-to-main.md#trigger-rule-81)); `CLAUDE.md` also keeps the project-specific content listed there.
5. **Verify the actual global instruction files:** resolved paths, nonempty contents and what a fresh session loads (a running session is not proven reloaded; [details](references/repo-init.md#5-verify-actual-global-instruction-files)). Claude Code uses `~/.claude/CLAUDE.md` (under the active `CLAUDE_CONFIG_DIR` for a separate profile): keep its local content, add the shared reference when missing and never eagerly import the large on-demand rule files. Codex uses `$CODEX_HOME/AGENTS.md`; check for a nonempty `AGENTS.override.md`, which takes precedence. For the optional home-level links see [step 5a](references/repo-init.md#5a-optional-home-level-compatibility-symlinks).
6. **Test the chain:** the active Claude user file leads to the shared `CLAUDE.md`, then `~/agents-config/INDEX_RULES.md` and its rule and doc routing (check the optional home-level link separately); `~/<project>/CLAUDE.md` starts with the shared-rule route, then project docs; `~/<project>/AGENTS.md` exists and redirects to both `INDEX_RULES.md` and `CLAUDE.md`; the agent loads the right machine config for the current environment.
7. **Create the `~/<project>` symlink on every node (REQUIRED).** On every SNAP node where a repo in `/dfs/scratch0/<user>/` should be reachable, run `bash ~/agents-config/scripts/relink-dfs-projects.sh` (idempotent: only creates missing links); without the link, tooling that assumes `~/<project>/...` silently breaks there. Do this before marking the repo's entry `[x]` in [Migrated repos](references/repo-init.md#migrated-repos).

## Rules of engagement

- **Authorized:** the checklist edits to the project's `CLAUDE.md` and `AGENTS.md`, the optional step 5a links when missing or stale, and the relink script on each SNAP node.
- **Ask only when:** the checklist names no case; preserve existing local content and back up files before replacing them.
- **Ends when:** the chain test passes, the relink has run on every node that needs the repo and its Migrated repos entry is `[x]`.
