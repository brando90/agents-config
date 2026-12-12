---
name: instructions-maintain
description: Use when editing agents-config or a project's agent instructions, refreshing the shared rules, or changing a client's hooks or installer.
---

# Maintain agents-config and agent instructions

1. **Before each new non-trivial request,** run `git -C ~/agents-config pull --ff-only`, then reread `~/agents-config/INDEX_RULES.md` and any changed machine or workflow files relevant to your environment. In a long session, check `date` and refresh again once an hour has passed since the last pull.
2. **Before writing or revising any agent instruction** (shared or project entries, Cursor rules, skills, and instructions that templates or hooks generate), read the "Write agent instructions" section of the [authoring guide](../../docs/instruction-audit/README.md) and write in pcattori style.
3. **When you or the user modify a file under `~/agents-config/`,** reread the changed files, keep project-level references (such as a project's `CLAUDE.md`) consistent, and commit and push before starting the next task. Publish only verified changes you own; for model review apply [Hard Rule 3](../qa-tiers/references/qa-tiers.md#hard-rule-3).
4. **While editing,** keep `INDEX_RULES.md`, `README.md` and listed paths accurate. Mirror shared behavior reminders in Codex's `AGENTS.md` and Claude's `CLAUDE.md`. Keep the full rule in its skill reference or linked workflow. Cite other documents by written path (for example `~/agents-config/machine/mac.md`) and load them on demand.
5. **On host setup,** verify the global instruction files are nonempty and resolve to the intended content, and preserve local instructions when repairing links. Report the host, the expanded paths and whether the running agent actually reloaded them.
6. **To keep tools current,** rely on Claude Code's `SessionStart` hook in `~/.claude/settings.json`, which runs `~/agents-config/scripts/auto-update-tools.sh` at each session start. Major tools: `codex`, `claude` / `clauded`, `antigravity` (install per https://antigravity.google); extras: Cursor, Mistral, Harmonic, Axiom. If a tool looks stale, use its package manager or give a one-line reminder with the exact update command; for a Homebrew-installed binary use Homebrew and never assume `npm`. Never install or use the deprecated Gemini CLI.

## Rules of engagement

- **Authorized:** pulling `~/agents-config` with `--ff-only`, and committing and pushing verified edits you own.
- **Ask only when:** the rules name no case.
- **Ends when:** the edit is pushed, the changed files are reread, and the mirrors, project references and routes agree.

**Rule aliases:** [Hard Rule 6](references/maintain-instructions.md#hard-rule-6), [Hard Rule 7](references/maintain-instructions.md#hard-rule-7), [Trigger Rule 6](references/maintain-instructions.md#trigger-rule-6), [Guideline Rule 15](references/maintain-instructions.md#guideline-rule-15), [Guideline Rule 16](references/maintain-instructions.md#guideline-rule-16)
