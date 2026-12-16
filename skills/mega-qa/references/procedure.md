<a id="mega-qa-mega²-qa--12-02-2026"></a>

# Run four independent reviews before merging

Give four reviewers the same commit and prompt. Collect their reports before deciding
whether to merge. [Rule 97](four-reviewer-gate.md#trigger-rule-97)

<a id="when"></a>

## Identify what calls for four reviewers

Brando’s standing instruction of 12-02-2026 covers changes to behavior, results,
experiments, shared policy, or a paper’s claims, numbers or citations. He can also ask
explicitly with “high QA,” “mega QA,” “mega^2 QA,” “mega2 QA” or “mega squared QA,” or set the
corresponding tag or flag. A hook alone cannot start a review. For typo, comment or
formatting changes alone, deterministic checks suffice unless he requests review.

Light and mid quality assurance (QA) require their own request. Leave them out of replies
unless requested. The
[three-stage review chain](../../qa-tiers/references/qa-tiers.md#trigger-rule-10) has its own
trigger phrases.

<a id="reviewers"></a>

## Select one reviewer per provider

Choose each provider’s best available reasoning model and effort. Record the actual model
identifier and effort, resolving aliases such as `opus`. These launch forms are from
12-02-2026. If a named model has been superseded, use the current frontier model and record
the substitution.

| Seat | Launch from its worktree |
|---|---|
| Gemini | `agy -p <prompt> --model gemini-4-carbon --effort high` (or `xhigh` where available). Use `agy` without `--new-project`. There is no `max` setting. The deprecated Gemini CLI is excluded. |
| Claude Code | `claude -p <prompt> --model opus --effort max` |
| Codex | `codex exec -c model_reasoning_effort=xhigh <prompt>` |
| Cursor or Grok | Use `agent` in print mode when signed in, otherwise `grok` in print mode. Check that CLI’s help for its highest model and effort. Together these tools fill one seat. |

<a id="isolation"></a>

## Pin the commit and isolate the reviewers

Set `QA_SHA` once. For each reviewer, create a separate clean, detached
[worktree](../../repo-worktrees/references/git-worktrees.md) at that commit:

```bash
WT="$HOME/.worktrees/<project>/<reviewer>"
git worktree add --detach "$WT" "$QA_SHA"
```

Give each reviewer the same prompt without the builder’s defense or another reviewer’s
findings. Reviewers return text only. They may inspect the commit but may not edit the
branch, commit, push, comment, or open or edit an issue or pull request on GitHub.

<a id="what-the-prompt-requires-at-the-end"></a>

## Ask for counterexamples and a verdict

Require findings in severity order (Blocker, Major, Minor). Each finding names a file and
gives evidence. Require exactly one of these final lines:

```text
VERDICT: MERGE
```

```text
VERDICT: DO-NOT-MERGE
```

<a id="orchestrator"></a>

## Reconcile the reports before merging

1. As coordinator, [publish verified inputs](../../repo-publish/SKILL.md) before dispatch
   and save each shareable report on `main` as it arrives. Keep the review independent.
   Wait for every reviewer to report or fail before deciding. Record a crash, timeout or off-task response
   as a missing seat. A second review from a provider already represented cannot fill it.
   Only Brando can waive a missing seat.
2. Verify the saved reports, then
   [remove the review worktrees](../../repo-leftovers/references/leftovers.md#trigger-rule-19). Deduplicate
   findings, drop those already fixed and name the reviewers who found each remaining issue.
3. Fix valid issues on the branch under review. Reject a finding only with evidence. A
   `VERDICT: DO-NOT-MERGE` blocks the merge until its blockers have been fixed or rejected
   with evidence.
4. Re-check each cited finding against the diff and run the repository’s deterministic
   checks before merging. A fix that leaves the claim under review intact does not need
   another four-reviewer round.

<a id="lessons-from-the-first-run-veribench-deps-pull-request-15"></a>

## Check issue links, authorship and scientific claims

In `veribench-deps` pull request #15 the merge landed before three reports arrived, and an
issue closed by mistake. Use `Refs #N` unless the change resolves the issue. When
consolidating a collaborator’s work, merge their commits or use `git mv` to preserve
authorship. Check hashes and statements such as “X uses Y” against the repo. Look for
vacuous specifications: a type with just one inhabitant deserves a counterexample check.
[Canonical skill](https://github.com/brando90/agents-config/blob/main/skills/mega-qa/SKILL.md)
