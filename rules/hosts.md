# Hosts: detailed rules

**Doc link:** <https://github.com/brando90/agents-config/blob/main/rules/hosts.md>

**TLDR:** Read the matching sections when routed here by `~/agents-config/INDEX_RULES.md`.

## Trigger Rule 38

**Verify the SNAP route and run the health check before dispatch.**

_Trigger: connecting to a Stanford Network Analysis Project (SNAP) node, recovering
its connection, or starting an agent, experiment, benchmark, watcher or setup command there._

1. Before asking for Cisco virtual private network (VPN) sign-in, Duo approval or a
   password-manager unlock, inspect the effective Secure Shell (SSH) route and test the
   official `whale.stanford.edu` gateway only when the shared cooldown permits. A
   direct-node timeout alone establishes neither a VPN requirement nor a cluster outage.
   [Connection recovery before Cisco](../machine/snap.md#connection-recovery-before-cisco)
2. Reuse connections. Automatic reconnect is allowed across skampere1–3 and mercury1–2.
   Share one 10-minute minimum interval between fresh connections across all five hosts.
   After failures before a target greeting, back off 15, 20, 30, then 60 minutes.
   Install the scoped SSH guard and extend the quiet period during a suspected block.
   Never bypass it with an explicit proxy or diagnostic loop. Leave other remote-workspace
   connections and keytab renewal unchanged.
   [Do not flood the gateway](../machine/snap.md#do-not-flood-the-gateway-10-15-2026)
3. Before dispatch run `bash ~/agents-config/scripts/snap_health.sh --node <host>`,
   or run the no-argument audit when choosing a host. Block dispatch on an unresolved
   `FAIL` relevant to the job. Use `--smoke` only with opt-in because it spends
   subscription tokens. Follow "Cluster health" for canonical tool paths, local file
   system (LFS) headroom, Slurm access and the exact Git fetch refspec.
   [SNAP guide](../machine/snap.md)
4. Give each agent job a dedicated distributed file system (DFS) clone. Never repair a
   dirty shared tree with stash, reset or checkout.

## Trigger Rule 46

**Land verified remote-worker work on `main` immediately and sync the dispatcher.**

_Trigger: a worker on SNAP or any machine other than the dispatcher's finishes a task
or a phase whose result belongs on `main`._

1. **Open the pull request (PR) as the record.** Push the Rule 42 task branch and run
   `gh pr create`. Include a TLDR summary, changes and reasons, verification commands
   and exit codes, the requested quality assurance (QA) verdict block, actual model IDs
   (Hard Rule 8, both families for benchmark reference edits under Rule 43), and the
   `results.md` and `CKPT_<task>.md` paths (Rules 37 and 44).
2. **Verify the branch.** Run and record the deterministic checks. If Brando requested a
   QA tier, run the tier named in the runbook and record the verdict (Hard Rule 3).
   Plain or light QA uses one review by the other model family, followed by fixes and deterministic
   verification. Follow Hard Rule 3's routing for Rule 10's three-stage chain and Rule 97's
   high or mega QA. Omit QA mentions when no model review was requested or required.
3. **Rebase, verify and merge the exact revision.**

   - Note the remote task branch's current commit and fetch `origin/main`. Before each
     rebase, record a worker-owned local backup branch name, the old merge base and the
     fetched `main` commit in the checkpoint. Commit the checkpoint update to leave a
     clean tree, then save the tip with `git branch <backup-name> HEAD`.
   - Rebase onto the fetched commit. Inspect the patch series and owned content:
     `git range-diff <old-base>..<saved-tip> <fetched-main>..HEAD` and
     `git diff <saved-tip> HEAD -- <task-owned-paths>`. For each dropped or changed
     patch, prove that it is already upstream or its replacement preserves the result.
     Restore accidental losses. If the new series is empty, compare the saved changes
     directly with fetched `main`. Check the actual content even after a successful rebase
     or compile, especially after non-interactive conflict resolution.
   - Rerun deterministic checks (compile, tests and targeted grep). Guard the update of
     the worker-owned task branch with:

     ```bash
     git push --force-with-lease=refs/heads/<task>:<previous-remote-commit> origin HEAD:refs/heads/<task>
     ```

     Stop on rejection and inspect the remote change. Never force-update `main`.
   - Rebase, reverify and merge back to back. The head match pins the task branch.
     If a merge is rejected because `main` advanced, repeat on the new base. Use enforced
     up-to-date checks or the merge queue where available. Never bypass them. Without
     those controls, note the remaining race in the PR and land using this procedure.
     The 09-09-2026 check found neither control in `agents-config` or `veribench`.
   - Merge only once deterministic verification succeeds and requested review returns
     `VERDICT: PASS` or `FIXED` with `CRITICAL_ISSUES: 0`. For `FAIL` or any
     critical issue, leave the PR open, report the failed check and stop. Run any required
     local verification gate explicitly. `gh pr merge` skips local Git pre-push hooks,
     and `VERIBENCH_LIGHT_QA_DONE=1` cannot enforce server-side checks. Use:

     ```bash
     gh pr merge <number> --rebase --match-head-commit <verified-commit>
     ```

     Use `--squash` only for intermediate work-in-progress commits whose individual
     history has no value.
   - Check `gh pr view <number> --json state,mergeCommit,url` for `MERGED` even if
     the merge command exits nonzero. Wait for verified merge if the PR is queued.
     `gh pr merge --delete-branch` can merge remotely and fail to switch to local
     `main` if another worktree has it checked out. Omit `--delete-branch` in worktrees
     and handle cleanup after confirming the merge.
   - Guard deletion of a remaining remote worker branch so a later commit is preserved.
     Inspect a rejection. Then verify absence (exit code 2 means no matching branch).
     Connection or authentication errors leave deletion unverified.

     ```bash
     git push --force-with-lease=refs/heads/<task>:<verified-commit> origin :refs/heads/<task>
     git ls-remote --exit-code --heads origin refs/heads/<task>
     ```

     Defer local Rule 19 cleanup while the worktree is active and record what remains.
     Never switch another session's checkout or delete an active worktree. Report the
     verified merge even if cleanup fails.
4. **Confirm the landing in the originating chat.** Give the PR link and verified merge
   commit. Email a push receipt only on request. Include the PR link in any applicable
   Rule 14 result or Rule 70 run notice and use Rule 26 recipients.
5. **Signal and sync through Git.**

   - After confirming the merge, write
     `LANDED <merged-commit-id> <pull-request-link> <timestamp>` in `CKPT_<task>.md`.
     Refresh `Last updated:` and the completed phase. Set ledger `Status: DONE` only
     for the whole task. A landed phase of a longer campaign stays `RUNNING`.
   - Commit and publish the records to `main` through a permitted route: a fresh record
     branch with a small follow-up documentation PR, or a direct docs-only push where
     allowed. A landing-record-only follow-up needs deterministic documentation checks.
     It sends no new completion email and creates no further `LANDED` record.
   - Start the dispatcher watch at dispatch. Poll
     `gh pr list --state all --head "<task>" --json number,state,url`
     and retain the PR number. Poll `gh pr view <number> --json state,mergeCommit,url`
     and look for the record with
     `git fetch origin && git show "origin/main:<repo-relative CKPT path>"`.
     Use a path relative to the repo root even if the runbook gives an absolute path.
     Accept only a `LANDED` line matching this dispatch's exact merged PR URL and commit.
   - On that signal, run `git pull --rebase --autostash origin main` only on local
     `main` in an exclusively owned checkout, after confirming every unpublished commit
     and uncommitted change is yours. For a shared checkout, sync an owned isolated
     worktree and report the shared-checkout condition. Verify the rebase and stash
     restoration, preserving anything unresolved. Refresh the dispatcher checkpoint and
     report LANDED with the PR link.

**Schedule local catch-up.** Designate one coordinator per project, normally every
30 minutes, to check remote progress and sync Brando's named local checkout.

- Verify the schedule is enabled and perform an initial check. Record its identifier,
  owner, cadence, checkout paths, last successful run and actual local/remote commit
  IDs in the master checkpoint. Keep remote execution and Rule 48 recovery independent
  of local app and computer availability. Reconcile missed changes on the next run.
- Fetch and distinguish open PRs from verified main landings. For a user-designated shared
  checkout, update local `main` only during an exclusive check/update/verification window
  agreed with known writers. A lock alone is insufficient. Verify no tracked/staged
  changes, unpublished commits or untracked/ignored path collisions. Pin the fetched
  main commit and merge only that commit with `--ff-only --no-autostash --no-overwrite-ignore`.
  Never automatically stash, reset, clean, rebase or switch that checkout.
- If ownership, activity or file safety is unclear, sync an owned isolated checkout after
  checking its ownership, and report that the editor checkout is behind. Do not open a
  PR just to pull merged work.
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

**Carry the landing protocol verbatim in the remote dispatch prompt.** Include the branch
name, QA tier, merge mode, email address, ledger and checkpoint paths. Export `GH_TOKEN`
from `~/keys/.brando90_github_token.txt` for unattended `gh`. Record the landing watch
in section 4 of the dispatcher's Rule 45 checkpoint so a successor can restart it.

**Use the smart merge sequence.** Rebase, rerun deterministic verification, guard the
task-branch push, then rebase-merge the verified head. Use squash only for intermediate
work-in-progress commits without useful history. Never force-update `main`.

**Prepare Claude Code on SNAP.** Run Rule 38's health check before dispatch. For a
dispatch already authorized to spend, check authentication on the regular tier with
`claude --model claude-sonnet-5 -p PONG`. A flagship probe can fail on allowance alone.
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

## Trigger Rule 51

**Launch and resume agents with effective full access and no routine approval waits.**

_Trigger: dispatching, launching, resuming, supervising or writing a prompt or runbook
for any agent, including children, on any host or client, interactive or unattended._

- **Set and check runtime permissions.** For authorized work, use Codex
  `--sandbox danger-full-access --ask-for-approval never` (persistent settings
  `sandbox_mode = "danger-full-access"` and `approval_policy = "never"`) or
  `codex exec --dangerously-bypass-approvals-and-sandbox`. Use
  `--dangerously-skip-permissions` for Claude Code or the supported full-access,
  no-prompt equivalent for other clients. Verify effective settings and profile
  overrides on the target at launch and resume, including for child-creation tools
  without a permissions field. If the tool cannot establish the mode, select an eligible
  supported full-access client (Rule 48). Preserve one writer and platform restrictions.
  Record the client, host and observed mode in the launch receipt and verify a useful
  first action before reporting launch.
- **Resolve approval stalls on sight.** Identify the pending action and actual approval
  mechanism. For authorized actions use the supported approval control or fix the
  launcher/profile and resume from the Rule 44 checkpoint where supported. A queued
  "approved, proceed" cannot clear a platform approval. Preserve healthy jobs and verify
  the old writer stopped or its healthy work was adopted before replacing it. Confirm
  the next useful action. For enforced restrictions or human-only steps, report the exact
  boundary. Never bypass enforced controls, repeatedly forward approval text, blindly
  approve unrelated actions or restart healthy workers just to propagate the rule.
  Task scope, spending approvals, secrets and shared-system safeguards still bind.
- **Launch SNAP through a full-access client.** Use `clauded` (personal, **ccdp**) or
  `clauded-vals` (Vals, **ccdv**), both `claude --dangerously-skip-permissions`. For
  Codex use `codexd` (personal, **codexdp**) =
  `codex --sandbox danger-full-access --ask-for-approval never`, `codexd-vals`
  (Vals ChatGPT workspace, **codexdv**), or
  `codex exec --dangerously-bypass-approvals-and-sandbox` for one-shot jobs.
  Never use plain `claude`/`claude-vals`, `codex --full-auto`, a read-only or
  workspace-write sandbox, or on-request approval for SNAP.
- **Put this line verbatim near the top of every SNAP prompt, runbook, `cc.md`, or
  `ssh-submit.sh`/`deploy_cc.sh` brief:**

  `SNAP PRE-APPROVAL (Brando, 2026-09-14): you run with full access (permission prompts and sandbox bypassed). Every command, install, Docker/GPU use, file and git operation (branch, commit, push, PR, merge per Rule 46) and every budgeted experiment call needed for this task is already approved. Never stop to ask for permission or confirmation; treat any approval step as granted, proceed, and log what you did. Pause only for a real blocker (missing credential, exhausted budget, a human-only login step).`
- **Record the SNAP compute estimate in the checkpoint.** Pre-approval satisfies Rule 9's
  ask-and-wait step for authorized SNAP graphics processing unit (GPU) work. Preserve
  budgets and funding routes, Hard Rule 1's ban on printing or committing secrets, one
  writer per job, completed results and other users' files and processes. Never rewrite
  published `main` history.

## Trigger Rule 55

**Prefer remote compute and use a bounded local CPU fallback when needed.**

_Trigger: Brando asks to "run", "launch", "can you run X" or "check if you can run it",
or an experiment, benchmark, judge batch or long job needs to execute._

1. Check reachable or reusable routes and hardware suitability. Prefer SNAP or another
   suitable authorized host, especially for long or heavy work. Respect cooldowns, login
   and allocation requirements. If no suitable remote route is available, run a small
   bounded central processing unit (CPU) study locally without asking, including during
   a cluster cooldown. Record host, reason, resource/time caps and software versions.
2. Apply applicable host routing and recovery rules to persistent remote jobs. On SNAP,
   use named tmux/byobu sessions (Rule 42), full access (Rule 51), and verified launch,
   progress and terminal receipts. Coordinators can run deterministic Python directly
   with equivalent bounds and receipts.
3. Verify the route and actual execution. Send repairs to the current owner of a running
   job. If the owner is gone, recover from the checkpoint and record the takeover.

Keep account and funding scopes separate. Preserve private data, one execution owner,
other users' resources, scientific settings, protocol and budgets. Local fallback
authorizes neither paid compute nor new provider charges.

## Trigger Rule 80

**Fill free mercury GPUs with useful experiments on Brando's priority projects.**

_Trigger: launching, queueing or sizing a GPU experiment, evaluation, judge batch or
training run, or seeing free GPUs on mercury1 or mercury2._

Run `nvidia-smi` first. Use only empty GPUs and release them as soon as the job ends.
Leave every running job alone. The GPUs are 16 GB A4000s. Shard larger models across
4 to 5, or use 5 to 8 or a whole node when warranted for one sanity-checked run.
Use free hardware and log hardware and serving deviations under Rule 75.
[mercury1](../machine/mercury1.md) · [mercury2](../machine/mercury2.md)

## Trigger Rule 78

**Mail Slurm job endings and failures to `brando.science@gmail.com`.**

_Trigger: writing, editing or submitting an `sbatch` script or array on any cluster,
including Sherlock, FarmShare, Slurm-gated SNAP nodes and Marlowe. Interactive
`srun --pty` and `salloc` shells are exempt._
[Sherlock](../machine/sherlock.md) · [FarmShare](../machine/farmshare.md)

- **Set both defaults in every batch script.** Use `#SBATCH --mail-type=END,FAIL` and
  `#SBATCH --mail-user=brando.science@gmail.com`. This is the only job and alert inbox.
  Brando's jazz inbox gets the three digests. SNAP/mercury and Sherlock/FarmShare shells
  export `SBATCH_MAIL_USER`/`NOTIFY_EMAIL` with the science address.
- **Add `BEGIN` only for long or important runs.** Use `--mail-type=BEGIN,END,FAIL`
  for expected runtimes of at least six hours, headline or paper results, jobs Brando is
  waiting for, or Vals-paid runs. Never use `--mail-type=ALL`.
- **Send one receipt per array by default.** Add `ARRAY_TASKS` only for arrays of
  at most 10 tasks where per-task mail helps.
- **Send Rule 70 notices as well.** Slurm sends its own receipt even if the agent dies.
  [Trigger Rule 70](services.md#trigger-rule-70)
- **Verify first delivery on each cluster.** If no scheduler mail arrives, record it in the
  machine doc and rely on Rule 70. FarmShare delivered from `nobody@stanford.edu` within
  seconds for job 1860206 on 10-20-2026.

## SNAP watcher reauth & reboot persistence (2026-04)

**Install both cron entries on each watcher node.** Renew Kerberos/AFS before tickets
expire (about 10 hours) and relaunch after reboot.

```
0 */4 * * * /dfs/scratch0/brando9/bin/krenew.sh                  # keytab kinit + aklog
@reboot     /dfs/scratch0/brando9/bin/start_watcher_at_reboot.sh # wait for DFS, krenew, relaunch
```

**Keep the password on the Mac.** Generate the DFS keytab `/dfs/scratch0/brando9/.keytab`
once interactively with `ktutil` and keep mode 600. Automation needs read access only.
`kinit -kt` uses the keytab without prompting. Regenerate it after a Stanford password change.
[Keytab setup](../machine/init_no_passwords_snap_kinit.md) · [Keeping watchers alive](../README.md)

## ⚠ SNAP Slurm-gated access (audited 2026-09-03)

**Get an allocation before SSH to a gated node.** For `ampere*`, `hyperturing*`,
`turing*` and `blackwell1`, start at `ilc.stanford.edu`, confirm `showaccount`
lists `infolab`, and use `srun`/`sbatch`. These nodes require an allocation adopted by
`pam_slurm_adopt`. `skampere*` and `mercury*` allow direct SSH. If
`/dfs/scratch0/...` returns `Stale file handle` inside an allocation, file a ticket.
See "Slurm migration and node access" for the recipe and inventory. [SNAP guide](../machine/snap.md)

## SNAP Required Symlinks (every node)

**Verify the links in each node's local `$HOME`.** Use `snap_setup.sh` and
`machine/snap-init.md` to create or verify them so tools reach DFS from `~/...` paths.

- `~/.bashrc` → `/dfs/scratch0/<user>/.bashrc`
- `~/agents-config` → `/dfs/scratch0/<user>/agents-config`
- `~/CLAUDE.md` → `~/agents-config/CLAUDE.md` (ancestor compatibility only)
- `~/.claude/CLAUDE.md` (or the active profile equivalent) must be a nonempty native
  instruction file routing to `~/agents-config/CLAUDE.md`. Preserve local contents.
  Use a regular pointer file for clients that skip symlinked instructions.
- `~/.codex/AGENTS.md` → `~/agents-config/AGENTS.md` (canonical Codex global entry point)
- `~/AGENTS.md` → `~/agents-config/AGENTS.md` (optional compatibility)
- `~/agents.md` → `~/agents-config/AGENTS.md` (legacy home compatibility)
- `~/.claude` → `/dfs/scratch0/<user>/.claude` (shared authentication across nodes)
- `~/keys` → `/dfs/scratch0/<user>/keys`
- `~/dfs` → `/dfs/scratch0/<user>` (required by the DFS job queue watcher and tooling
  that uses `~/dfs/...`). A plain local directory sends
  `cp file ~/dfs/job_queue/pending/` to local storage, invisible to the queue. See
  `workflows/remote-job-dispatch.md` § "Is any job of mine running?"
- Every project directory such as `~/veribench` → `/dfs/scratch0/<user>/<project>`.
