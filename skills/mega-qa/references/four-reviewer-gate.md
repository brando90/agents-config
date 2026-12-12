# Four-reviewer gate

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/mega-qa/references/four-reviewer-gate.md>

**TLDR:** Full rule text for the `mega-qa` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 97

**Run four independent frontier reviews.** Run them before merging a
non-trivial pull request, research result or paper claim. Also run them when
Brando says `high QA`, `mega QA`, `mega² QA`, `mega^2 QA`, `mega2 QA` or `mega squared QA`,
or sets a `[high-qa]` or `[mega-qa]` tag or opt-in environment flag. A Git hook cannot
start these reviews. The standing trigger authorizes only this tier.

1. **Load the [Mega QA skill](../SKILL.md).** Use Gemini via `agy`,
   Claude Code, Codex, and one of Cursor or Grok at their providers' top reasoning
   settings. Give each the same prompt and a separate clean worktree of one fixed
   commit. Reviewers do not push or edit GitHub.
2. **Wait for all four reports.** Require a Blocker / Major / Minor list and
   `VERDICT: MERGE` or `VERDICT: DO-NOT-MERGE`. Record crashes and off-task reviews
   as missing. Deduplicate findings, drop already-fixed items, attribute findings,
   fix valid issues and recheck before merging. Check provenance and vacuous
   specifications against the repository.
3. **Preserve authorship and issue state.** Merge collaborators' commits or use
   `git mv` when moving their files. Use `Refs #N` unless the issue is truly resolved.
