# SNAP Node Init & Verification

Copy-paste prompt for a new Claude Code / Codex session on a fresh SNAP node. It checks and fixes everything needed for the agents-config workflow.

Also useful as a periodic health check on existing nodes.

---

## Prerequisites

Before running this on a **brand-new node**, the DFS-level setup must already exist:
- `/dfs/scratch0/<user>/.bashrc` (shared shell config)
- `/dfs/scratch0/<user>/.claude/` (shared Claude auth)
- `/dfs/scratch0/<user>/agents-config/` (this repo, cloned)
- `/dfs/scratch0/<user>/keys/` (API keys)

If DFS isn't set up yet, run `~/veribench/snap_setup.sh` first (see [`snap.md`](snap.md) > New Node Setup).

---

## The Prompt

Paste this into a Claude Code session (or send via Remote Control) on the target node:

````
Check and fix my SNAP node setup. Run these checks and fix anything broken:

1. **Verify paths:**
   - `$HOME` should be `/lfs/<hostname>/0/brando9`
   - `$DFS` or equivalent should be `/dfs/scratch0/brando9`
   - `$AFS` or equivalent should be `/afs/cs.stanford.edu/u/brando9`

2. **Verify symlinks (create any that are missing):**
   - `~/.bashrc` -> `/dfs/scratch0/brando9/.bashrc`
   - `~/agents-config` -> `/dfs/scratch0/brando9/agents-config`
   - `~/CLAUDE.md` -> `~/agents-config/CLAUDE.md` (ancestor compatibility only)
   - Verify the active profile’s native user file (`~/.claude/CLAUDE.md` by default) is nonempty and routes to `~/agents-config/CLAUDE.md`, including sessions launched under `/dfs`; preserve existing local instructions and use a regular pointer file.
   - `~/.codex/AGENTS.md` -> `~/agents-config/AGENTS.md` (canonical Codex global entry point)
   - `~/AGENTS.md` -> `~/agents-config/AGENTS.md` (optional compatibility)
   - `~/agents.md` -> `~/agents-config/AGENTS.md` (legacy home-level compatibility)
   - `~/.claude` -> `/dfs/scratch0/brando9/.claude` (shared auth across nodes)
   - `~/keys` -> `/dfs/scratch0/brando9/keys`
   - `~/dfs` -> `/dfs/scratch0/brando9` (required by DFS job queue watcher and any `~/dfs/...` path). Create with `ln -sfn /dfs/scratch0/brando9 ~/dfs` if missing.
   - All project dirs under `~/` (e.g., `~/veribench`, `~/harbor-fork`) should be symlinks to `/dfs/scratch0/brando9/<project>`, NOT real directories. Run: `for d in /dfs/scratch0/brando9/*/; do name=$(basename "$d"); [ -L ~/"$name" ] || echo "WARNING: ~/$name is not a symlink to DFS"; done`

3. **Verify RC auth:**
   - `test -z "${CLAUDE_CODE_OAUTH_TOKEN:-}"` should succeed without printing a value
   - If it fails, locate the assignment in `/dfs/scratch0/brando9/.bashrc` and comment it out
   - `~/.claude/config.json` should NOT contain `primaryApiKey`
   - `.bashrc` should have `if [ -n "$TMUX" ]; then unset CLAUDE_CODE_OAUTH_TOKEN; fi`
   - `claude auth status --text` should show "Claude Max Account", no env overrides

4. **Verify agents-config is current:**
   - `git -C ~/agents-config pull --ff-only`
   - `python3 ~/agents-config/scripts/check_instruction_docs.py` must pass; both entries should show `Always-visible safeguards` and `TLDR-end`
   - `cat ~/agents-config/INDEX_RULES.md` should show a `## Hard Rules` section

5. **Verify tools:**
   - `which claude && claude --version`
   - `which codex && codex --version`
   - `bash ~/agents-config/scripts/install_agent_clis.sh --status` — expect `agent`, `grok`, and `agy` installed on DFS (`/dfs/scratch0/brando9`). If missing: `bash ~/agents-config/scripts/install_agent_clis.sh`. Do not install `@google/gemini-cli`. Login is a human browser step (`NO_OPEN_BROWSER=1 agent login`, `grok login`, `agy`). See [`agent-clis.md`](agent-clis.md).

6. **Verify keys exist:**
   - `ls -la ~/keys/` -- verify only credentials needed for the authorized task; do not print secret contents. Weights & Biases (W&B) credentials are optional and only relevant when the user explicitly requests W&B work. Experiment-folder Markdown reporting needs no W&B key.

7. **Check GPUs:**
   - `nvidia-smi --query-gpu=index,name,memory.total,memory.free --format=csv,noheader`

8. **Verify remote-job-dispatch infrastructure:**
   - **Kerberos ticket (enables SSH fire-and-forget):** `klist` should print a TGT with `Expires` in the future. If expired, `kinit` and retry.
   - **SSH to peers without password:** `ssh skampere2 hostname` should print the peer hostname with no prompt. If it prompts for a password, your local Kerberos TGT is almost certainly expired or missing — `kinit` and retry. (Peer-side keytab scope is rarely the real cause on SNAP.)
   - **ssh-submit.sh present:** `ls -la ~/agents-config/scripts/ssh-submit.sh` should show an executable file. If missing, `git -C ~/agents-config pull`.
   - **DFS watcher daemon alive on at least one node:** `ls -lt ~/dfs/job_queue/watchers/` and `cat ~/dfs/job_queue/watchers/*.heartbeat | jq '.hostname, .state, .last_heartbeat'`. `last_heartbeat` must be younger than ~3× `poll_interval_s`. If stale, start one: `bash ~/ultimate-utils/py_src/uutils/job_scheduler_uu/start_watcher.sh`.
   - **Git-inbox poller alive (phone dispatch bridge):** `cat ~/dfs/job_queue/git_inbox_heartbeat.json | jq '.hostname, .state, .last_heartbeat'`. If missing or stale, start one on the long-lived node (typically skampere1) — ONE poller total, not per-node: `tmux new -d -s git_inbox_poller "bash ~/agents-config/scripts/git-inbox-poller.sh"`.
   - **Full reference:** `~/agents-config/skills/snap-access/references/remote-job-dispatch.md`.

Report what passed, what failed, and what you fixed. End with a summary table.
````

---

## Expected Results (all pass)

| # | Check | Expected |
|---|-------|----------|
| 1 | Paths | `HOME=/lfs/<hostname>/0/brando9`, `DFS=/dfs/scratch0/brando9`, `AFS=/afs/cs.stanford.edu/u/brando9` |
| 2 | Symlinks (7 + project dirs) | All point to correct DFS/agents-config targets (including `~/dfs → /dfs/scratch0/brando9`); all `~/` project dirs are symlinks to DFS |
| 3 | RC auth | No `CLAUDE_CODE_OAUTH_TOKEN` in env, no `primaryApiKey`, TMUX guard present, Claude Max Account |
| 4 | agents-config | Up to date, both entries have Always-visible safeguards and the instruction checker passes, INDEX_RULES.md has Hard Rules |
| 5 | Tools | `claude` and `codex` on PATH with latest versions; `agent`, `grok`, and `agy` from `install_agent_clis.sh --status`; `auto-update-tools.sh` exists; SessionStart hook in `~/.claude/settings.json` |
| 6 | Keys | Existing credentials required by the authorized task are available; no W&B credential prerequisite for ordinary experiment reporting |
| 7 | GPUs | `nvidia-smi` shows GPUs (A100/H200/B200 depending on node) |
| 8 | Remote-job-dispatch | `klist` valid; `ssh <peer> hostname` passwordless; `ssh-submit.sh` present; ≥1 watcher heartbeat fresh; git-inbox poller heartbeat fresh (on one long-lived node) |

## Known Limitations

- **Codex sandbox on SNAP:** `codex exec` works for code tasks but `bwrap` sandbox fails with `RTM_NEWADDR: Operation not permitted` due to missing user namespace privileges on shared HPC nodes. Codex QA dispatch may need `--skip-git-repo-check` or must run from inside a git repo.
