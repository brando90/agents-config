---
name: repo-publish
description: Use when committing, pushing or merging verified work, opening a pull request, or deciding whether a change may land on main.
---

# Publish verified work to main

1. **At task start,** run `git fetch` to base the work on current `main` and catch overlapping work. Keep it in `experiments/NN_<setup_name>_start_<DDMonYYYY>/` on `main`, its canonical record, never in a long-lived branch or pull request ([Rule 39](../expt-folders/references/experiment-folders.md#trigger-rule-39)). Shared files (`README.md`, `AGENTS.md`, `CLAUDE.md`, the manuscript) stay where they belong.
2. **Before committing,** check the diff for secrets (load the `secrets` skill), unintended changes and broken imports. Run the relevant deterministic checks and report observed results and limitations. Mark unavailable source content unresolved; never fabricate it.
3. **Before any `git push`,** run `git fetch origin && git status -sb`. If upstream advanced, run `git pull --rebase` (or rebase onto the updated base) and rerun the relevant tests. If you hold an unpushed merge commit, `git fetch` and merge `origin/main` instead, because a rebase flattens the merge; this applies wherever another rule says `git pull --rebase`. Never force-push or clobber someone else's in-flight edits.
4. **When the deterministic checks pass and any QA the owner requested ([Hard Rule 3](../qa-tiers/references/qa-tiers.md#hard-rule-3)) returns PASS or FIXED with zero critical issues,** run `git commit` and `git push` to `main` without asking, with no branch or pull request. Major-only issues in inactive files (archives, historical results) do not block. If the default branch is not `main`, push that branch the same way.
5. **Track the owner's `origin/main` from local `main`.** Never set a read-only mirror (see your `repo-publish` settings) as its upstream, and never force-update `main`.
6. **If a tool created a temporary checkout branch with no merge commits,** rebase it onto current `main`, run `git push origin HEAD:main`, and delete the branch once `git merge-base --is-ancestor <tip> origin/main` holds. Land any other leftover branch or pull request under Rule 39, which merges it, and remove worktrees under [Rule 19](../repo-leftovers/references/leftovers.md#trigger-rule-19).
7. **If branch protection rejects the direct push,** say so and stop; never force-push. Open a pull request only then, or in a repository the owner does not push (it keeps that project's own review path), and say which applies. Write it as:
   - **Summary:** at most 10 concise bullets, fewer for small changes; self-contained for readers who stop there.
   - **Test plan:** 2-3 bullets with links to the experiment-folder Markdown report and relevant docs, plus an existing Weights & Biases (W&B) report when relevant; create one only on explicit request.
   - **Appendix** (optional): extended context or file lists.

## Rules of engagement

- **Authorized:** committing, rebasing and pushing finished work to `origin/main`. Never ask whether to merge.
- **Ask only when:** a requested QA result is `FAIL` or `CRITICAL_ISSUES > 0` (Rule 8). Do not push, and say why, on an explicit "don't push to main", failed verification, other owners' work in the way, or a benchmark reference without [Rule 43](../qa-tiers/references/qa-tiers.md#trigger-rule-43)'s two-family acceptance. Never bypass these.
- **Ends when:** the commit is on `origin/main` and no branch or pull request holds the work.

**Rule aliases:** [Hard Rule 2](references/publish-to-main.md#hard-rule-2), [Trigger Rule 81](references/publish-to-main.md#trigger-rule-81), [Trigger Rule 8](references/publish-to-main.md#trigger-rule-8), [Trigger Rule 7](references/publish-to-main.md#trigger-rule-7)
