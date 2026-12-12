# Maintain agents-config and agent instructions

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/instructions-maintain/references/maintain-instructions.md>

**TLDR:** Full rule text for the `instructions-maintain` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Hard Rule 6

**Refresh agents-config before each new non-trivial request.** Run
`git -C ~/agents-config pull --ff-only`. Reread
`~/agents-config/INDEX_RULES.md` and any changed machine or workflow files relevant to
your environment. In long sessions, check `date` and refresh when an hour has elapsed since
the last pull. Publish only verified changes you own. Apply Hard Rule 3 for model review.

## Hard Rule 7

**Use the supported update hook and package manager.** Claude Code's `SessionStart`
hook in `~/.claude/settings.json` runs `~/agents-config/scripts/auto-update-tools.sh`
at each session start. Major tools include `codex`, `claude` / `clauded` and
`antigravity` (install per https://antigravity.google). Extras include Cursor, Mistral,
Harmonic and Axiom. If a tool looks stale, use its package manager or give a one-line
reminder with the exact update command. For a Homebrew-installed binary, use Homebrew
and never assume `npm`.
Never install or use the deprecated Gemini CLI.

## Trigger Rule 6

**Reread and publish agents-config edits.**

_Trigger: you or the user modify a file under `~/agents-config/`._

Reread the changed files. Keep project-level references, such as a project's `CLAUDE.md`,
consistent. Commit and push before starting the next task.

## Guideline Rule 15

**Reference docs by path and load them on demand.** Cite paths as text, such as
`~/agents-config/machine/mac.md`. A reference here is a written path to a document.

## Guideline Rule 16

**Write all agent rules in pcattori style.** When creating or revising agent instructions,
read the [authoring guide](../../../docs/instruction-audit/README.md#write-agent-instructions). Apply it to shared and
project entries, Cursor rules, skills, and instructions that templates or hooks generate.

**Keep agents-config and installed instructions consistent.** Keep `INDEX_RULES.md`,
`README.md` and listed paths accurate. Mirror shared behavior reminders in Codex's
`AGENTS.md` and Claude's `CLAUDE.md`. Keep the full rule here or in its linked workflow.
On host setup, verify global files are nonempty and resolve to intended content.
Preserve local instructions when repairing links. Report the host, expanded paths and
whether the running agent actually reloaded them.
