# SNAP connection, Slurm and required paths

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/snap-access/references/snap.md>

**TLDR:** Full rule text for the `snap-access` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 38

**Verify the SNAP route and run the health check before dispatch.**

_Trigger: connecting to a Stanford Network Analysis Project (SNAP) node, recovering
its connection, or starting an agent, experiment, benchmark, watcher or setup command there._

1. Before asking for Cisco virtual private network (VPN) sign-in, Duo approval or a
   password-manager unlock, inspect the effective Secure Shell (SSH) route and test the
   official `whale.stanford.edu` gateway only when the shared cooldown permits. A
   direct-node timeout alone establishes neither a VPN requirement nor a cluster outage.
   [Connection recovery before Cisco](../../../machine/snap.md#connection-recovery-before-cisco)
2. Reuse connections. Automatic reconnect is allowed across skampere1–3 and mercury1–2.
   Share one 10-minute minimum interval between fresh connections across all five hosts.
   After failures before a target greeting, back off 15, 20, 30, then 60 minutes.
   Install the scoped SSH guard and extend the quiet period during a suspected block.
   Never bypass it with an explicit proxy or diagnostic loop. Leave other remote-workspace
   connections and keytab renewal unchanged.
   [Do not flood the gateway](../../../machine/snap.md#do-not-flood-the-gateway-10-15-2026)
3. Before dispatch run `bash ~/agents-config/scripts/snap_health.sh --node <host>`,
   or run the no-argument audit when choosing a host. Block dispatch on an unresolved
   `FAIL` relevant to the job. Use `--smoke` only with opt-in because it spends
   subscription tokens. Follow "Cluster health" for canonical tool paths, local file
   system (LFS) headroom, Slurm access and the exact Git fetch refspec.
   [SNAP guide](../../../machine/snap.md)
4. Give each agent job a dedicated distributed file system (DFS) clone. Never repair a
   dirty shared tree with stash, reset or checkout.

## Trigger Rule 78

**Mail Slurm job endings and failures to `brando.science@gmail.com`.**

_Trigger: writing, editing or submitting an `sbatch` script or array on any cluster,
including Sherlock, FarmShare, Slurm-gated SNAP nodes and Marlowe. Interactive
`srun --pty` and `salloc` shells are exempt._
[Sherlock](../../../machine/sherlock.md) · [FarmShare](../../../machine/farmshare.md)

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
  [Trigger Rule 70](../../mail/references/mail.md#trigger-rule-70)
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
[Keytab setup](../../../machine/init_no_passwords_snap_kinit.md) · [Keeping watchers alive](../../../README.md)

## ⚠ SNAP Slurm-gated access (audited 2026-09-03)

**Get an allocation before SSH to a gated node.** For `ampere*`, `hyperturing*`,
`turing*` and `blackwell1`, start at `ilc.stanford.edu`, confirm `showaccount`
lists `infolab`, and use `srun`/`sbatch`. These nodes require an allocation adopted by
`pam_slurm_adopt`. `skampere*` and `mercury*` allow direct SSH. If
`/dfs/scratch0/...` returns `Stale file handle` inside an allocation, file a ticket.
See "Slurm migration and node access" for the recipe and inventory. [SNAP guide](../../../machine/snap.md)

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
  `skills/snap-access/references/remote-job-dispatch.md` § "Is any job of mine running?"
- Every project directory such as `~/veribench` → `/dfs/scratch0/<user>/<project>`.
