# Workflow: Git worktrees for parallel agent isolation

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/repo-worktrees/references/git-worktrees.md>

**TLDR:** Give parallel agents separate working directories that share one repository's Git history. Keep temporary checkouts under `~/.worktrees/<project>/<task>` or the client's managed worktree area, and remove them after preserving their work under [Rule 19](../../repo-leftovers/references/leftovers.md#trigger-rule-19).

## Ownership and location

Reuse a suitable owned checkout before creating another. Each concurrent writer needs its own working directory so it does not clobber another writer's uncommitted edits. Never switch another agent's checkout. Publish by rebasing onto current `main` and pushing `main`. Do not open a feature branch or pull request, and do not leave a long-lived branch. Each piece of work lives in `experiments/<name>/` on `main`. The canonical project stays at `~/project`; temporary checkouts must not become sibling projects such as `~/project-cc-work`.

Record the canonical path, temporary path, task and cleanup owner in the existing task checkpoint. The worker owns cleanup; its dispatcher takes over if the worker exits or runs out of context or allowance. Creating a worktree is not permission to discard another owner's changes.

## Create and use worktrees

Run these commands from a shell that stops on errors. A failed worktree creation must remain visible and stop the dependent launch; do not suppress it or continue in an unintended checkout.

```bash
set -euo pipefail
PROJECT="$HOME/project"
CC_WORKTREE="$HOME/.worktrees/project/cc-task"
CODEX_WORKTREE="$HOME/.worktrees/project/codex-task"
mkdir -p "$HOME/.worktrees/project"

git -C "$PROJECT" fetch origin
git -C "$PROJECT" worktree add --detach "$CC_WORKTREE" origin/main
git -C "$PROJECT" worktree add --detach "$CODEX_WORKTREE" origin/main
git -C "$PROJECT" worktree list
```

Point each agent at its assigned checkout with full access and no routine approval waits, as required by [Rule 51](../../worker-dispatch/references/dispatch.md#trigger-rule-51):

```bash
# Terminal 1: Claude Code
set -euo pipefail
cd "$HOME/.worktrees/project/cc-task"
claude --dangerously-skip-permissions
```

```bash
# Terminal 2: Codex
set -euo pipefail
cd "$HOME/.worktrees/project/codex-task"
codex --sandbox danger-full-access --ask-for-approval never
```

## Persistent sessions

For work that needs a persistent terminal, follow [Rule 42](../../worker-dispatch/references/dispatch.md#trigger-rule-42) and the [dispatch workflow](../../worker-dispatch/references/reliable-agent-dispatch.md). After successful creation of the worktrees above, these commands start named local sessions:

```bash
set -euo pipefail
byobu new-session -d -s cc-project-task \
  -c "$HOME/.worktrees/project/cc-task" \
  'claude --dangerously-skip-permissions'
byobu new-session -d -s codex-project-task \
  -c "$HOME/.worktrees/project/codex-task" \
  'codex --sandbox danger-full-access --ask-for-approval never'
byobu list-sessions
```

Give each agent its task brief. Verify its actual process, effective permissions, working directory and first useful action before reporting that it is running; session creation alone is not execution evidence. Select model and effort under [Hard Rule 8](../../model-budget/references/model-and-budget.md#hard-rule-8), preserving explicit task requirements.

## Finish and remove

Before removing a checkout, inspect active owners, processes and scheduled consumers; staged and unstaged changes; untracked and ignored files; and unpublished history. Rebase onto current `origin/main` and push `HEAD:main`. If that push is rejected, rebase and retry. Never force-push. Verify the commits are on `origin/main` before the worktree is removed. A clean status alone does not establish that removal is safe. Follow [Rule 19](../../repo-leftovers/references/leftovers.md#trigger-rule-19) and [Rule 81](../../repo-publish/references/publish-to-main.md#trigger-rule-81).

Once the owned checkout is inactive and its needed work is preserved:

```bash
set -euo pipefail
git -C "$HOME/.worktrees/project/cc-task" fetch origin
git -C "$HOME/.worktrees/project/cc-task" rebase origin/main
git -C "$HOME/.worktrees/project/cc-task" push origin HEAD:main
git -C "$HOME/project" worktree remove "$HOME/.worktrees/project/cc-task"
git -C "$HOME/project" worktree list
```

Do not force past a dirty, locked or unmerged refusal. Prune only registrations verified stale, and remove only empty task containers. Run the Rule 19 sweep at the start and end of tasks that create worktrees; its dry run shows retained work and the reasons:

```bash
python3 "$HOME/agents-config/scripts/stale_checkout_sweep.py" --conservative --json
```

Follow the [daily cleanup workflow](../../repo-leftovers/references/checkout-cleanup.md) for conservative apply with explicit paths after the required checks. App-managed worktrees follow their supported cleanup operation. Confirm the retired folder is gone, surviving registrations resolve, and the canonical checkout still works before reporting completion.
