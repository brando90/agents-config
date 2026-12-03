---
name: mega-qa
description: "Mega QA (mega² QA): independent adversarial review by Gemini, Claude, Codex, and Cursor/Grok, each at top reasoning, on its own clean worktree of one fixed commit. Use before merging a non-trivial pull request, research result, or paper claim, and whenever Brando says mega QA."
---

# Mega QA (mega² QA) — 12-02-2026

**As of:** 12-02-2026

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/mega-qa/SKILL.md>

**TLDR:** Four frontier reviewers, one shared prompt, four clean worktrees of one commit, no GitHub writes. The orchestrator consolidates, fixes, and re-checks. A crash is not a pass.

Loaded by [Trigger Rule 97](../../rules/safety-and-models.md#trigger-rule-97). The older three-stage fix chain is [Trigger Rule 10](../../rules/safety-and-models.md#trigger-rule-10) and is not what the words "mega QA" mean.

## When

Run this before merging any non-trivial pull request, research result, or paper claim, and whenever Brando says "mega QA", "mega^2 QA", "mega2 QA", or "mega squared QA". Brando set that standing use on 12-02-2026. It is the opt-in. A git hook does not start it (Hard Rule 3).

Non-trivial means a change to behavior, results, experiments, shared policy, or a paper claim, number, or citation. Typo-only, comment-only, and formatting-only edits stay at deterministic checks.

Light QA and mid QA stay word-triggered. Do not mention them when they were not requested.

## Reviewers

All four providers Brando has, each at that provider's top reasoning setting. Use whatever is state of the art at the time, and record the actual model id and effort. Commands below are the 12-02-2026 forms. If a named id is no longer the frontier, substitute the current one and say so. Resolve a floating alias such as `opus` to the real id. Do not use the deprecated Gemini CLI (Hard Rule 7). Omit `--new-project` on `agy` (Trigger Rule 19).

| Provider | Launch |
|---|---|
| Gemini (`agy`) | `agy -p <prompt> --model gemini-4-carbon --effort high` (or `xhigh`; `agy` has no `max`) |
| Claude Code | `claude -p <prompt> --model opus --effort max` |
| Codex | `codex exec -c model_reasoning_effort=xhigh <prompt>` |
| Cursor / Grok | One seat. The installed `agent` or `grok` print mode, at the highest model and reasoning that CLI's help lists that day. Use `agent` when it is signed in, otherwise `grok`. |

A missing provider is not filled by a second pass from a provider that already ran. Record the gap. Do not count it as a pass.

## Isolation

1. Pin the commit under review (`QA_SHA`). Do not move it while reviews are in flight.
2. Give each reviewer its own clean worktree at that commit, detached so it cannot grow a branch ([worktrees](../../workflows/git-worktrees.md)):

```bash
WT="$HOME/.worktrees/<project>/<reviewer>"
git worktree add --detach "$WT" "$QA_SHA"
```

3. Send every reviewer the same prompt. Do not include another reviewer's findings or the builder's defense.
4. Reviewers must not commit, push, comment, or open or edit a GitHub issue or pull request. Findings come back as text. Delete the worktrees after the reports are saved ([Rule 19](../../rules/maintenance.md#trigger-rule-19)).

## What the prompt requires at the end

A severity-ranked list, Blocker then Major then Minor, each item with file and evidence. Then one final line, exactly:

```
VERDICT: MERGE
```

or

```
VERDICT: DO-NOT-MERGE
```

Ask for counterexamples. Reviewers do not edit the branch under review.

## Orchestrator

1. Wait until every reviewer has reported or failed. Do not merge while one is still running.
2. Consolidate. Deduplicate. Drop findings already fixed. Note which reviewer found each remaining item.
3. A crashed, timed-out, or off-task reviewer is noted. It is not a pass and not `VERDICT: MERGE`. Do not merge while a seat is missing unless Brando waives that seat.
4. Fix the valid issues on the branch under review. Reject a finding only with evidence.
5. Re-check the fixes (diff, the cited finding, and the repo's deterministic checks) before merge. A `VERDICT: DO-NOT-MERGE` blocks the merge until its blockers are fixed or rejected with evidence. Do not start another four-reviewer round for a fix that does not change the claim under review.

## Lessons from the first run (veribench-deps pull request #15)

- Run all four reviews before merging. That merge landed before three of the four reports came back, and an issue was closed by mistake.
- Write `Refs #N`, not `Fixes #N`, unless the issue is truly resolved.
- When consolidating someone else's branch, merge their commits, or `git mv`, rather than copying files, so they keep authorship.
- Check provenance claims (hashes, "X uses Y") against the repo itself.
- Check specs for vacuity. A type with only one inhabitant is a warning sign.
