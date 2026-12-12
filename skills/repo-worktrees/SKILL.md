---
name: repo-worktrees
description: Use when parallel agents need separate checkouts of one repository, or when you create, use or remove a git worktree.
---

# Isolate parallel agents in worktrees

1. **Before you create a worktree,** reuse a suitable owned checkout. Give each concurrent writer its own; never switch another agent's. Keep temporary ones at `~/.worktrees/<project>/<task>` or in the client's managed worktree area, never at a sibling path like `~/project-cc-work`; the canonical project stays at `~/project`.
2. **When you create one,** record the canonical path, temporary path, task and cleanup owner in the existing task checkpoint. The worker owns cleanup; its dispatcher takes over if the worker exits or runs out of context or allowance.
3. **To create worktrees,** use a shell that stops on errors (`set -euo pipefail`), so a failed creation stays visible and stops the dependent launch. Run `git -C "$PROJECT" fetch origin`, then per agent `git -C "$PROJECT" worktree add --detach "$WORKTREE" origin/main` ([script](references/git-worktrees.md#create-and-use-worktrees)).
4. **When you launch an agent,** start it inside its own worktree with full access and no routine approval waits ([Rule 51](../worker-dispatch/references/dispatch.md#trigger-rule-51)): Claude Code `--dangerously-skip-permissions`, Codex `--sandbox danger-full-access --ask-for-approval never`.
5. **For a persistent terminal,** load the `worker-dispatch` skill and start the named session only after the worktree exists ([commands](references/git-worktrees.md#persistent-sessions)). Select model and effort under [Hard Rule 8](../model-budget/references/model-and-budget.md#hard-rule-8), keeping explicit task requirements. Report it running only after verifying its process, effective permissions, working directory and first useful action.
6. **To publish,** run `git fetch origin`, `git rebase origin/main`, `git push origin HEAD:main`; if rejected, rebase and retry. Never force-push, open a feature branch or pull request, or leave a long-lived branch: work lives in `experiments/<name>/` on `main` ([Rule 81](../repo-publish/references/publish-to-main.md#trigger-rule-81)). Verify the commits are on `origin/main` before the worktree goes.
7. **Before you remove a checkout,** inspect active owners, processes and scheduled consumers; staged and unstaged changes; untracked and ignored files; and unpublished history ([Rule 19](../repo-leftovers/references/leftovers.md#trigger-rule-19)). A clean status alone is not enough. Once it is inactive and its needed work is preserved, run `git -C "$HOME/project" worktree remove <path>`. Prune only registrations verified stale and remove only empty task containers. App-managed worktrees follow their supported cleanup operation.
8. **At the start and end of any task that creates worktrees,** run `python3 "$HOME/agents-config/scripts/stale_checkout_sweep.py" --conservative --json`; its dry run shows what is retained and why. Apply only with explicit paths after the required checks, per the [daily cleanup workflow](../repo-leftovers/references/checkout-cleanup.md).

## Rules of engagement

- **Authorized:** creating and using worktrees for the task, pushing finished work to `origin/main`, and removing your own inactive worktree once its work is preserved.
- **Ask only when:** the rules name no case. Never force past a dirty, locked or unmerged refusal or discard another owner's changes; that checkout stays.
- **Ends when:** the retired folder is gone, surviving registrations resolve and the canonical checkout still works.
