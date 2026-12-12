# Publish verified work to main

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/repo-publish/references/publish-to-main.md>

**TLDR:** Full rule text for the `repo-publish` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Hard Rule 2

**Fetch at task start and verify before pushing.**

1. Fetch at task start to base work on current `main` and catch overlapping work.
   Each piece of work lives in `experiments/<name>/` on `main`, never in a
   long-lived branch or pull request. [Trigger Rule 39](../../expt-folders/references/experiment-folders.md#trigger-rule-39)
2. Before any `git push`, run `git fetch origin && git status -sb`. If upstream advanced,
   run `git pull --rebase` or rebase onto the updated base, then rerun the relevant tests.
   If you hold an unpushed merge commit, `git fetch` and merge `origin/main` instead,
   because a rebase flattens the merge. This exception applies wherever another rule
   says `git pull --rebase`.
   Never force-push. Never clobber someone else's in-flight edits.
3. Check the diff for secrets, unintended changes and broken imports. Never fabricate
   unavailable source content. Mark it unresolved. Run the relevant deterministic checks and report observed
   results and limitations.
4. Commit and push directly to `main`, following the owner's standing instruction.
   Do not create a branch or pull request for that work. Use
   `experiments/NN_<setup_name>_start_<DDMonYYYY>/` as the canonical record.
   Shared files such as `README.md`, `AGENTS.md`, `CLAUDE.md` and the manuscript
   stay where they belong. If the repository's default branch is not `main`,
   push that branch the same way.
   [Trigger Rule 81](#trigger-rule-81)

## Trigger Rule 81

**Land finished work on `origin/main` immediately.**

_Trigger: work in any Brando repository, by any agent or host, passes deterministic checks
and any requested QA returns PASS or FIXED with no critical issues._

1. Commit and push directly to `main`, following the owner's standing instruction.
   Inspect changes and preserve concurrent work: `git pull --rebase` before pushing
   (`git fetch` and merge `origin/main` if you hold a merge commit), never force-push,
   and never clobber someone else's in-flight edits. Do not create
   a branch or pull request for that work. Each piece of work lives in
   `experiments/<name>/`
   on `main`, never in a long-lived branch. Use
   `experiments/NN_<setup_name>_start_<DDMonYYYY>/` as the canonical record.
   Shared files such as `README.md`, `AGENTS.md`, `CLAUDE.md` and the manuscript
   stay where they belong.
   [Trigger Rule 39](../../expt-folders/references/experiment-folders.md#trigger-rule-39) [Hard Rule 2](#hard-rule-2)
2. Track the user's `origin/main` from local `main`. Never set a read-only mirror such
   as `vals/main` as its upstream or force-update `main`. When the default branch is
   not `main`, push that branch with the same rebase rule.
3. Land without asking whether to merge, and do not park finished work on a branch or
   open pull request. If a tool created a temporary checkout branch with no merge
   commits, rebase it onto current `main`, fast-forward `main` to its tip with
   `git push origin HEAD:main`, and delete the temporary branch once
   `git merge-base --is-ancestor <tip> origin/main` holds. Land any other leftover branch or pull request under
   [Trigger Rule 39](../../expt-folders/references/experiment-folders.md#trigger-rule-39), which merges it. Remove worktrees
   under Trigger Rule 19.

If branch protection rejects the direct push, say so and stop. Do not force-push.
Open a pull request only in that case. Honor an explicit "don't push to main",
failed verification or requested QA FAIL, other owners' work, and Rule 43's
two-family acceptance for benchmark references. Never bypass those requirements.
A repository the owner does not push keeps that project's own review path.

## Trigger Rule 8

**Commit and push immediately after verification.**

_Trigger: deterministic checks pass and any quality assurance (QA) Brando requested
under Hard Rule 3 returned PASS or FIXED with zero critical issues._

Run `git commit` and `git push` without asking. Escalate to Brando only for a
requested QA result of FAIL or CRITICAL_ISSUES > 0. Major-only issues in inactive files,
such as archives or historical results, do not block the commit.

## Trigger Rule 7

**Open a short pull request only when a direct push is blocked.**

_Trigger: creating a pull request._

Owner repositories do not open a pull request by default. Commit and push
directly to `main` under [Trigger Rule 81](#trigger-rule-81). Use this format
only when branch protection rejected that push, or when the change is in a
repository the owner does not push. Say so when that is the reason. Never
force-push.

- Start with **Summary** (at most 10 concise bullets, fewer for small changes).
- Follow with **Test plan** (2–3 bullets). Include links to the experiment-folder Markdown
  report and relevant docs. Link an existing Weights & Biases (W&B) report when relevant.
  Create one only on explicit request.
- Use an optional **Appendix** for extended context or file lists. Keep the summary
  self-contained for readers who stop there.
