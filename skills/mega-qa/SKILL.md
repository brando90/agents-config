---
name: mega-qa
description: Use when Brando requests high QA or mega QA or a non-trivial merge, research result or paper claim triggers the four-reviewer rule.
---

# Run four independent reviews

Pin one commit. Give each reviewer the same question and a separate clean
worktree. Ask for a concrete counterexample to the proposed change.

## Keep the reviews independent

Apply [Rule 97](references/four-reviewer-gate.md#trigger-rule-97) and the
[reviewer selection and launch instructions](references/procedure.md).
Use Gemini, Claude, Codex and one of Cursor or Grok at their strongest
available settings. Record the actual model and effort for each.

Reviewers return findings without writing to GitHub. Wait for all four
reports. A crash or an off-task response leaves a missing reviewer.
Only Brando can waive that requirement.

## Launch with the runner

Run [`mega_qa_runner.py`](../../tools/mega-qa-runner/README.md) on the pinned
worktree to start all four seats at once, with logged transcripts, deadlines and
a verdict table. A missing seat makes the run `INCOMPLETE`; the runner never
fills it with another provider.

## Resolve the findings

Combine duplicates and keep the supporting evidence. Fix each confirmed
issue or explain why the evidence rules it out. A blocking verdict stays
open until every blocker is resolved. Recheck the diff and tests, save
the reports and remove the review worktrees before merging.

**Rule aliases:** [Trigger Rule 97](references/four-reviewer-gate.md#trigger-rule-97).
