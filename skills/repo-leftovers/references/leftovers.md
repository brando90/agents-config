# Temporary checkouts, branches and home files

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/repo-leftovers/references/leftovers.md>

**TLDR:** Full rule text for the `repo-leftovers` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 19

**Keep one canonical project and remove finished temporary checkouts.**

_Trigger: creating a worktree, temporary clone or file/folder directly in `~`,
`~/Documents` or `~/Desktop`, completing or canceling that task, or landing a temporary checkout._

**Choose the checkout and owner.** Reuse a suitable owned checkout first. For a worktree,
use the app's managed location or `~/.worktrees/<project>/<task>`. On compute hosts, use
approved job storage. Keep temporary clones out of the project list and off sibling paths
such as `~/project-wt-*` or `~/project-task*`. Record the canonical path, temporary path
and cleanup owner in the task checkpoint. Keep distinct source, data and publishing repos
separate. The worker owns cleanup before completion. The dispatcher takes over if it exits.

**Inspect before removal.** Check registered worktrees, processes and their working
directories, scheduled consumers and active owners. Inspect staged and unstaged changes,
untracked and ignored files, all local refs and unpublished commits, including detached
commits. A clean `git status` or merged branch still needs these checks. Preserve active
or shared work and locked worktrees. Never stop another owner's process to clean up or
delete unique work based on age.

**Verify preservation.** Confirm the intended changes landed and needed results, checkpoints,
private and ignored artifacts reached the canonical project or experiment. Check transfers
against the originals. For canceled or unfinished work, retain the smallest sufficient
recovery package: needed Git history, patches for staged and unstaged changes, untracked
and ignored artifacts, and restoration instructions. Apply the secret and private-data rules.
Verify recovery before removing the checkout. If unresolved, record and report the exact
remaining work, reason, owner and cleanup condition.

**Remove the owned checkout before reporting completion.**

- From a surviving checkout run `git worktree remove <path>`. Respect dirty and locked
  checks. Use the owning app's supported archive or removal operation for its worktrees
  after preserving needed ignored files. Remove standalone temporary clones only after
  verifying all needed refs and files elsewhere.
- Prune only confirmed stale registrations. Verify the old folder is gone, remaining
  registrations resolve and the canonical project works.
- Remove merged task branches with `git branch -d <name>` and
  `git push origin --delete <name>`. Preserve active, shared, release and integration
  branches. If squash or rebase makes `-d` refuse, inspect `git log <branch> --not main`
  and verify the landing and recoverable history before any deliberate forced deletion.
- Remove the actual retired copy. Renames, Finder hiding, full-copy archives and symlinks
  leave cleanup incomplete. Use a temporary compatibility link only for a verified live
  consumer. Record its owner and removal condition, update the consumer, then remove
  the link and checkout. Keep only the recovery evidence still needed.

**Keep new entries out of `~`, `~/Documents` and `~/Desktop`.** This includes dated
task folders (`<task>-MM-DD-YYYY`), smoke/test/audit/evidence folders, `*_worktrees` or
`*_runs`, copies such as `<project>-dt`, loose logs, notes and configs. Use these locations:

- Repository work in its canonical project, with experiments under `experiments/`.
- Worktrees under `~/.worktrees/<project>/<task>` or the app's managed location.
- Scratch files in the session scratchpad or `~/.agent-tasks/<MM-DD-YYYY>-<task>/`.
  Remove them at task end.
- Durable non-repository evidence, screenshots and receipts for Brando in
  `~/Documents/agent-reports/<MM-DD-YYYY>-<task>/` with the Google companion.
  [Rule 16](../../doc-conventions/references/documents.md#trigger-rule-16)
- Tool logs and configs in `~/.config`, `~/.cache` or the tool's dot folder. Redirect or
  remove stray files a tool drops into `~`.

At task start, run
`python3 ~/agents-config/scripts/home_clutter_audit.py --snapshot <scratch>/home.json`.
Before reporting completion, run it with `--diff` on that file. Move or remove each new
entry, or record its reason, owner and removal condition in the checkpoint. For existing
clutter, run the script without arguments. Apply the same checks before moving or removing
finished agent-made items. List items with unclear ownership or uniqueness for Brando.
Leave Brando's own folders alone.

**Sweep for abandoned checkouts.** Start and end any task that creates a worktree, and
investigate any leftover checkouts, with
`python3 ~/agents-config/scripts/stale_checkout_sweep.py --conservative --json`.
Reconcile each result under the [cleanup workflow](../../../workflows/checkout-cleanup.md).
The sweep covers `~/.worktrees`, `~/.codex/worktrees`, `~/.cursor/worktrees` and
worktrees registered by repos in `~`. Conservative removal requires an inactive, unlocked
checkout untouched for 24 hours, no local or ignored files or hidden index changes, a HEAD
landed on the remote default branch, and preserved recovery history. Leave app-managed
worktrees to their apps. For each KEEP, reconcile owners and dependencies, then land
authorized work or verify a recovery package before removing it. Never override KEEP based
on age. If a limit stops the owner, list its worktrees in the checkpoint and have the
continuation agent finish and remove them. [Rule 44](../../worker-recovery/references/limits-and-recovery.md#trigger-rule-44)

**Run the daily backstop as well as task cleanup.** Follow the
[daily checkout-cleanup workflow](../../../workflows/checkout-cleanup.md). Verify the recurring
job is active in the Codex app. For unattended runs, use `--conservative`, check active
owners and scheduled consumers, then apply only explicit `--only` paths after a successful
fetch. Keep unresolved work with its reason. Never force removal, delete task branches in
this backstop or count a symlink alias as a second clone. Fix contradictory path examples
at their source.

**Keep `--new-project` out of `agy` commands.** Each `agy -p` starts an isolated
conversation under `default-cli-project` (`CLI Project`). The extra flag writes permanent,
non-deduplicated UUID JSON in `~/.gemini/config/projects/` and leaves "No conversations yet"
entries in Antigravity Desktop because the GUI hides `CORTEX_TRAJECTORY_SOURCE_CLI`
trajectories. Omit the flag in evaluation scripts and QA prompts. Backstop with
`python3 ~/agents-config/scripts/prune_agy_ghost_projects.py --apply`, installed by
`install_agy_project_prune.sh` as the Sunday 04:00 AM LaunchAgent
`com.brando.agy-project-prune`.

## Trigger Rule 18

**Land appendix, numeric refresh and small polish branches on `main`.**

_Trigger: changes are limited to appendices (for example,
`paper_latex_and_notes/.../9*_appendix*.tex`), factual or numeric refreshes from a
completed evaluation (including abstract numbers consistent with appendix tables), small
polish or sections few reviewers read closely._

1. Run `git diff --stat origin/main...<branch>` and read the diffs.
2. For changes within scope, push directly to `main` after `git pull --rebase` (or
   after merging `origin/main` if you hold a merge commit). Do not open a pull request
   unless branch protection blocks that push.
3. Hold and ask if the diff changes substantive claims beyond consistency with new appendix
   numbers. This includes the abstract argument, introduction framing, method definitions
   or new headline evaluation numbers. Honor an explicit "don't push to main".
