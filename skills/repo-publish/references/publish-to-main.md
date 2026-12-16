# Publish verified work to main

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/repo-publish/references/publish-to-main.md>

**TLDR:** Full rule text for the `repo-publish` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Hard Rule 2

**Push to main early and often: unpushed work lives on one machine and blocks every other agent.** Apply the [sync procedure](../SKILL.md) in every project.

1. At task start and every 15 minutes of active work, fetch and integrate `origin/main`
   even if you have no changes. Use an isolated worktree for shared checkouts.
   Fast-forward a clean, behind-only checkout. Rebase owned commits onto the fetched
   tip. If a change is still in progress, integrate in a clean worktree, preserve
   local edits and reconcile them before continuing. Never overwrite another agent's work.
2. Push each verified milestone immediately. Before dispatch, a wait on a person,
   handoff or exit, push unverified work too, as a `WIP:` commit inside its experiment
   folder, and run the [handoff check](../SKILL.md). Before pushing, run
   `git fetch origin && git status -sb` and `git pull --rebase origin main`.
   With unpushed merge commits, fetch and merge `origin/main` instead at every sync.
   Resolve conflicts, inspect the resulting diff and rerun affected checks. If `main`
   advances, repeat. Never force-push.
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

**Land each verified milestone on `origin/main` immediately.**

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

### Verify the handoff

**Check the files the next agent needs.** List them from the task, including prompts,
scripts, fixes and evidence. A clean checkout can omit ignored or external files.
From the project root, pass the pushed commit and each required file to this Bash
function. Use the project's actual default branch if different.

```bash
verify_published_files() (
  test "$#" -ge 2 || exit 2
  commit=$(git rev-parse --verify "$1^{commit}") || exit 1
  shift
  git fetch origin refs/heads/main:refs/remotes/origin/main || exit 1
  tip=$(git rev-parse --verify refs/remotes/origin/main) || exit 1
  git merge-base --is-ancestor "$commit" "$tip" || exit 1
  for file in "$@"; do
    local_blob=$(git hash-object -- "$file") || exit 1
    pushed_blob=$(git rev-parse --verify "$commit:$file") || exit 1
    remote_blob=$(git rev-parse --verify "$tip:$file") || exit 1
    if test "$local_blob" != "$pushed_blob" || test "$remote_blob" != "$pushed_blob"; then
      printf 'File differs: %s\n' "$file" >&2
      exit 1
    fi
  done
  printf 'Verified %s on main at %s\n' "$commit" "$tip"
)
```

Run `verify_published_files "$(git rev-parse HEAD)" review/QUESTION.md review/scores.json` with your paths.
With a Git hosting service, check the commit and read each file from the remote branch.
If another agent changed a file, reconcile both versions and verify again. If a check
still fails, report the blocker and the last verified commit. Never claim delivery
from a local commit, a queued push or a copy on one machine.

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
