---
name: repo-publish
description: Use when editing a repository, preparing a handoff, pushing to main, merging work or opening a pull request.
---

# Publish verified work to main

**Pull often, push often.** Use `origin/main` as the source of truth for every project
on every host. Substitute the owner's default branch if it differs.

1. **At task start and every 15 minutes while working**, fetch and integrate upstream
   changes in each active project, even with nothing to push. Repeat before dispatch,
   a long wait, handoff or exit. Push each verified milestone immediately.
2. **Protect parallel work.** Use an isolated worktree based on `origin/main` when
   agents share a checkout. Never pull into a shared or dirty tree, stash another
   agent's edits or force-push. Fetch first. Integrate in your clean, owned worktree.
   If edits overlap, preserve both versions, resolve conflicts and rerun affected checks.
3. **Prepare the handoff.** Include needed prompts, fixes, scripts and evidence.
   Check ignored and generated files and scratch folders outside the checkout.
   Publish verified review inputs before dispatch and shareable reports as they arrive.
   Keep all acceptance gates on the change under review. Verify access to restricted
   or large files at their approved location. Report missing sources as unresolved. Never fabricate them.
4. **Commit only your verified changes.** Keep work in
   `experiments/NN_<setup_name>_start_<DDMonYYYY>/` on `main` ([Rule 39](../expt-folders/references/experiment-folders.md#trigger-rule-39)).
   Shared files stay in place. Inspect staged paths and the exact diff for secrets
   (load `secrets`), unintended changes and broken imports. Run deterministic checks.
   Require PASS or FIXED with zero critical issues for any applicable [review](../qa-tiers/references/qa-tiers.md#hard-rule-3).
   Major-only issues in inactive archives or historical results do not block.
5. **Before pushing**, run `git fetch origin && git status -sb` and `git pull --rebase origin main`.
   For unpushed merge commits, fetch and merge `origin/main` instead at every sync.
   Resolve conflicts, inspect the integrated diff and rerun affected checks. Push
   `git push origin HEAD:main` without asking. If `main` advanced, repeat this step.
   Skip empty commits.
6. **After pushing and before handoff or exit**, [verify the commit and files](references/publish-to-main.md#verify-the-handoff)
   on freshly fetched `origin/main`. Give the next agent the commit link and paths.
   Retry recoverable failures. If blocked, mark delivery pending and name the missing
   files, cause, last verified commit and next step.
7. **Track the owner's `origin/main` from local `main`.** Never set a read-only mirror (see your `repo-publish` settings) as its upstream, and never force-update `main`.
8. **If a tool created a temporary checkout branch with no merge commits,** rebase it onto current `main`, run `git push origin HEAD:main`, and delete the branch once `git merge-base --is-ancestor <tip> origin/main` holds. Land any other leftover branch or pull request under Rule 39, which merges it, and remove worktrees under [Rule 19](../repo-leftovers/references/leftovers.md#trigger-rule-19).
9. **If branch protection rejects the direct push,** say so and stop; never force-push. Open a pull request only then, or in a repository the owner does not push (it keeps that project's own review path), and say which applies. Write it as:
   - **Summary:** at most 10 concise bullets, fewer for small changes; self-contained for readers who stop there.
   - **Test plan:** 2-3 bullets with links to the experiment-folder Markdown report and relevant docs, plus an existing Weights & Biases (W&B) report when relevant; create one only on explicit request.
   - **Appendix** (optional): extended context or file lists.

## Rules of engagement

- **Authorized:** committing, rebasing and pushing finished work to `origin/main`. Never ask whether to merge.
- **Ask only when:** a requested QA result is `FAIL` or `CRITICAL_ISSUES > 0` (Rule 8). Do not push, and say why, on an explicit "don't push to main", failed verification, other owners' work in the way, or a benchmark reference without [Rule 43](../qa-tiers/references/qa-tiers.md#trigger-rule-43)'s two-family acceptance. Never bypass these.
- **Ends when:** the commit and required files are verified on `origin/main` and no branch or pull request holds the work.

**Rule aliases:** [Hard Rule 2](references/publish-to-main.md#hard-rule-2), [Trigger Rule 81](references/publish-to-main.md#trigger-rule-81), [Trigger Rule 8](references/publish-to-main.md#trigger-rule-8), [Trigger Rule 7](references/publish-to-main.md#trigger-rule-7)
