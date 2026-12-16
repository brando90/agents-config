---
name: repo-publish-remote
description: Use when a worker on SNAP or another host finishes a task or phase whose result belongs on main.
---

# Land a remote worker's result on main

Apply [Rule 81](../repo-publish/SKILL.md) throughout the run. Publish verified inputs
before dispatch and each verified milestone as it lands. Before a wait on a person, handoff
or exit, push unverified work too, as a `WIP:` commit in its experiment folder ([Hard Rule 2](../repo-publish/SKILL.md)). For each completed phase,
follow these steps on `main` without a branch or pull request.

1. **Record in `experiments/<name>/`:** a TLDR, the changes and reasons, verification commands with exit codes, any requested QA verdict, the actual model IDs ([Hard Rule 8](../model-budget/references/model-and-budget.md#hard-rule-8); both families for benchmark reference edits, [Rule 43](../qa-tiers/references/qa-tiers.md#trigger-rule-43)), and the `results.md` and `CKPT_<task>.md` paths.
2. **Before the push,** run and record the deterministic checks. Run any required or
   requested review and record its verdict ([Hard Rule 3](../qa-tiers/references/qa-tiers.md#hard-rule-3)).
   Otherwise omit QA. When review applies,
   push the reviewed change only on `VERDICT: PASS` or `FIXED` with `CRITICAL_ISSUES: 0`.
   On `FAIL` or any critical issue, keep that change off `main` and report the failed check;
   its experiment-folder record still goes up as `WIP:` before any wait on a person.
3. **Before each rebase,** fetch `origin/main`, record a worker-owned backup name, the old merge base and the fetched `main` commit in the checkpoint, commit that, then run `git branch <backup-name> HEAD`. The backup is local recovery, not a feature branch.
4. **After the rebase,** run `git range-diff <old-base>..<saved-tip> <fetched-main>..HEAD` and `git diff <saved-tip> HEAD -- <task-owned-paths>`. Prove each dropped or changed patch is already upstream or preserved by its replacement, and restore accidental losses. Check the content itself, even after a clean rebase or compile.
5. **Rerun the deterministic checks, then run `git push origin HEAD:main`.** If `main` moved, fetch, rebase, reverify and push again. Never force-push or force-update `main`. If branch protection rejects the push, say so and stop; a pull request opens only then.
6. **After `origin/main` has the commit,** delete the backup and any tool-created temporary branch (never another owner's). Confirm the landing in the originating chat with the commit link, and add it to any result email or run notice (the `mail` skill: Rules 14, 70 and 26). Email a push receipt only on request. Defer worktree cleanup while the worktree is active and record what remains; report the verified commit even if cleanup fails.
7. **Then signal:** write `LANDED <commit-id> <timestamp>` in `CKPT_<task>.md`, refresh `Last updated:` and the completed phase, and push that record the same way. A record-only follow-up needs documentation checks, sends no new email and adds no second `LANDED` line. Set `Status: DONE` only for the whole task; a landed phase of a longer campaign stays `RUNNING`.

**When the dispatcher sees the signal,** run `git fetch origin` and accept the landing only if `git merge-base --is-ancestor <commit-id> origin/main` succeeds and `git show "origin/main:<repo-relative CKPT path>"` shows the task's `LANDED` line and commit id. Then run `git pull --rebase --autostash origin main` only on local `main` in an exclusively owned checkout, after confirming every unpublished commit and uncommitted change is yours; for a shared checkout, sync an owned isolated worktree and report that. Verify the rebase and stash restoration, refresh the checkpoint and report LANDED with the commit link.

**When dispatching,** copy this protocol verbatim into the remote prompt (experiment folder, QA tier, direct push to `main`, email address, ledger and checkpoint paths), export `GH_TOKEN` from the token file in your `repo-publish-remote` settings for unattended `gh`, and record the landing watch in section 4 of the dispatcher's [Rule 45](../worker-board/references/master-checkpoint.md#trigger-rule-45) checkpoint. Before scheduling the local catch-up (one coordinator per project, normally every 30 minutes) or preparing Claude Code on SNAP, read that paragraph of [Rule 46](references/remote-workers.md#trigger-rule-46) and follow it.

## Rules of engagement

- **Authorized:** committing the verified result on `main`, pushing a fast-forward, deleting your own backup and temporary branches, pushing the `LANDED` record, and syncing the dispatcher checkout as above.
- **Ask only when:** the rule names no case. It stops and reports on `FAIL` or any critical issue, and on a branch-protection rejection.
- **Ends when:** `origin/main` contains the commit and the `LANDED <commit-id> <timestamp>` line, and the dispatcher's checkpoint reports LANDED with the commit link.

**Rule aliases:** [Trigger Rule 46](references/remote-workers.md#trigger-rule-46)
