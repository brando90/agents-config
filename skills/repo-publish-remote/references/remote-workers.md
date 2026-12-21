# Land verified remote-worker work on main

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/repo-publish-remote/references/remote-workers.md>

**TLDR:** Full rule text for the `repo-publish-remote` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 46

**Land verified remote-worker work on `main` immediately and sync the dispatcher.**

_Trigger: a worker on SNAP or any machine other than the dispatcher's finishes a task
or a phase whose result belongs on `main`._

Before dispatch and throughout the run, [publish and verify inputs and checkpoints](../../repo-publish/SKILL.md).
Keep a pending review's inputs separate from the change awaiting acceptance.

1. **Commit the work on `main`.** Follow
   [Trigger Rule 81](../../repo-publish/references/publish-to-main.md#trigger-rule-81). Each piece of work lives in
   `experiments/<name>/` on `main`, never in a long-lived branch. Do not create a
   branch or pull request for that work. Record a TLDR, the changes and reasons,
   verification commands and exit codes, any requested quality assurance (QA)
   verdict, actual model IDs (Hard Rule 8, both families for benchmark reference
   edits under Rule 43), and the `results.md` and `CKPT_<task>.md` paths
   (Rules 37 and 44) in that folder.
2. **Verify before the push.** Run and record the deterministic checks. If Brando
   requested a QA tier, run the tier named in the runbook and record the verdict
   (Hard Rule 3). Plain or light QA uses one review by the other model family,
   followed by fixes and deterministic verification. Follow Hard Rule 3's routing
   for Rule 10's three-stage chain and Rule 97's high or mega QA. Omit QA mentions
   when no model review was requested or required. Push only after deterministic
   verification succeeds and any requested review returns `VERDICT: PASS` or
   `FIXED` with `CRITICAL_ISSUES: 0`. For `FAIL` or any critical issue, do not
   push, report the failed check and stop.
3. **Rebase onto current `main` and push a fast-forward.**

   - Fetch `origin/main`. Before each rebase, record a worker-owned local backup
     name, the old merge base and the fetched `main` commit in the checkpoint.
     Commit the checkpoint update to leave a clean tree, then save the tip with
     `git branch <backup-name> HEAD`. The backup is local recovery, not a feature
     branch and not the home of the work.
   - Rebase onto the fetched commit. Inspect the patch series and owned content:
     `git range-diff <old-base>..<saved-tip> <fetched-main>..HEAD` and
     `git diff <saved-tip> HEAD -- <task-owned-paths>`. For each dropped or changed
     patch, prove that it is already upstream or its replacement preserves the
     result. Restore accidental losses. If the new series is empty, compare the
     saved changes directly with fetched `main`. Check the actual content even
     after a successful rebase or compile, especially after non-interactive
     conflict resolution.
   - Rerun the deterministic checks. Push only a fast-forward of `main`:

     ```bash
     git push origin HEAD:main
     ```

     If the push is rejected because `main` moved, fetch, rebase, reverify and
     push again. Never force-push and never force-update `main`. If branch
     protection rejects the direct push, say so and stop. Open a pull request
     only in that case, and say that the direct push was blocked.
   - After `origin/main` contains the commit, delete the local backup and any
     temporary branch a tool created. Inspect a rejection. Do not delete another
     owner's branch. Defer local Rule 19 cleanup while the worktree is active and
     record what remains. Never switch another session's checkout or delete an
     active worktree. Report the verified commit even if cleanup fails.
4. **Confirm the landing in the originating chat.** Give the commit link on
   `main`. Email a push receipt only on request. Include that commit link in any
   applicable Rule 14 result or Rule 70 run notice and use Rule 26 recipients.
5. **Signal and sync through Git.**

   - After confirming the commit is on `origin/main`, write
     `LANDED <commit-id> <timestamp>` in `CKPT_<task>.md`.
     Refresh `Last updated:` and the completed phase. Set ledger `Status: DONE`
     only for the whole task. A landed phase of a longer campaign stays `RUNNING`.
   - Commit that record directly to `main` with the same fetch, rebase and
     fast-forward push. A record-only follow-up needs deterministic documentation
     checks. It sends no new completion email and creates no further `LANDED` line.
   - Start the dispatcher watch at dispatch. Accept the landing only when
     `git merge-base --is-ancestor <commit-id> origin/main` succeeds after
     `git fetch origin`, and
     `git show "origin/main:<repo-relative CKPT path>"` shows this task's
     `LANDED` line and commit id. Use a path relative to the repo root even if
     the runbook gives an absolute path.
   - On that signal, run `git pull --rebase --autostash origin main` only on local
     `main` in an exclusively owned checkout, after confirming every unpublished
     commit and uncommitted change is yours. For a shared checkout, sync an owned
     isolated worktree and report the shared-checkout condition. Verify the rebase
     and stash restoration, preserving anything unresolved. Refresh the dispatcher
     checkpoint and report LANDED with the commit link.

**Schedule local catch-up.** Designate one coordinator per project, normally every
30 minutes, to check remote progress and sync Brando's named local checkout.

- Verify the schedule is enabled and perform an initial check. Record its identifier,
  owner, cadence, checkout paths, last successful run and actual local/remote commit
  IDs in the master checkpoint. Keep remote execution and Rule 48 recovery independent
  of local app and computer availability. Reconcile missed changes on the next run.
- Fetch and distinguish unpublished local commits from commits already on
  `origin/main`. For a user-designated shared
  checkout, update local `main` only during an exclusive check/update/verification window
  agreed with known writers. A lock alone is insufficient. Verify no tracked/staged
  changes, unpublished commits or untracked/ignored path collisions. Pin the fetched
  main commit and merge only that commit with `--ff-only --no-autostash --no-overwrite-ignore`.
  Never automatically stash, reset, clean, rebase or switch that checkout.
- If ownership, activity or file safety is unclear, sync an owned isolated checkout after
  checking its ownership, and report that the editor checkout is behind. Do not open
  a pull request to download work that is already on `main`.
- Set a total deadline, per-operation timeouts and a retry limit. Prevent overlaps before
  receipt or checkout writes and bound lock acquisition. On timeout retain unknown or
  stale status and defer extended recovery to its owner.
- Report meaningful progress, completion, changed blockers and sync failures.
  Deduplicate unchanged checks. Pause after owned jobs are verified complete or canceled,
  required publications are confirmed and the named checkout is current, or on explicit
  cancellation. Preserve other manually paused schedules.
- At a rename, verify one canonical active experiment path and preserve untracked
  leftovers before taking them out of the active list. A fetch or pull alone leaves
  them in place. Local catch-up does not verify remote recovery by itself.

**Carry the landing protocol verbatim in the remote dispatch prompt.** Include the
experiment folder, QA tier, direct push to `main`, email address, ledger and
checkpoint paths. Export `GH_TOKEN` from `~/keys/.brando90_github_token.txt` for
unattended `gh`. Record the landing watch in section 4 of the dispatcher's Rule 45
checkpoint so a successor can restart it.

**Use the direct-push sequence.** Fetch, rebase onto `origin/main`, rerun
deterministic verification, then fast-forward `main`. Never force-update `main`.

**Prepare Claude Code on SNAP.** Run Rule 38's health check before dispatch. For a
dispatch already authorized to spend, check authentication on the regular tier with
`claude --model claude-sonnet-5-5 -p PONG`. A flagship probe can fail on allowance alone.
Verify entitlement to the selected model by starting the worker.

- Use the long-lived `claude setup-token` credential:
  `export CLAUDE_CODE_OAUTH_TOKEN=$(cat ~/keys/claude_code_oauth_token.txt)`.
  Inspect the worker through tmux and its log because this token has no Remote Control.
  Never copy the laptop's interactive login. See the header of
  `scripts/push_claude_vals_creds.sh` for refresh-credential rotation.
- If the token fails, choose the next eligible executor in the master's verified Rule 48
  plan and record actual model and effort. Never automatically assign a flagship or
  change scientific pins. Use Hard Rule 8's bounded procedure for review dispatches.
- Use a private per-node copy of `claude` named `claude-pinned` or `claude` (the
  launcher's and board's recognized executable names), in a worker-owned directory
  with `DISABLE_AUTOUPDATER=1`. Never overwrite an executable while a worker uses it.
  Keep the laptop-side relocation in a named tmux session too.
