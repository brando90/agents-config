# Machine: Mac — macOS (Apple Silicon)

**Doc link:** <https://github.com/brando90/agents-config/blob/main/machine/mac.md>

**Shell: zsh** (`~/.zshrc`). Read `~/.zshrc` for paths, envs, aliases, and tool locations.

## Default assistant computer

**Use Sanmi’s MacBook Air for visible work.** Check the selected computer before
opening a tab or controlling an app. Carry this choice into handoffs and schedules.

Use the MacBook Pro when Brando asks. If the Air is unavailable, never switch
silently to visible work on his Pro. Non-disruptive commands on a requested
machine remain in scope. Check authorization and sign-in separately.

## Behavioral Constraints

- **Shared agent access policy:** apply [routine authentication recovery and per-host client verification](../skills/worker-dispatch/references/reliable-agent-dispatch.md#authentication-recovery) to Codex, Claude Code, Cursor Agent and Antigravity on both Macs. Restore authorized sign-ins through the existing browser when possible; verify each remote client independently and keep credentials out of agents-config.

- **Reuse working setup:** follow [verified-host bootstrap](../skills/verified-host-bootstrap/references/verified-host-bootstrap.md) before rebuilding an integration on a laptop. Retrieve approved portable settings from the private hub or a verified replica, compare freshness, and install a native runtime; derive the actual local home and verify global instruction files.

- **Verification codes and SMS:** when an authorized service (like Stanford Duo) prompts for an SMS passcode, inspect the paired Google Messages web tab (`messages.google.com/web/conversations`) in Chrome on this Mac before asking Brando to consult his phone.
- **No CUDA.** Do not attempt vllm, sglang, or bitsandbytes — Linux-only. Run those on cluster.
- **Docker Desktop must be running.** If you see `Cannot connect to the Docker daemon`, open Docker Desktop and wait for it to start.
- **Check arch with** `sysctl -n hw.optional.arm64`. `uname -m` may lie under Rosetta.

## Setup

For a new Mac, use the [setup prompt and interaction checklist](new-mac-setup.md). It combines the maintained installers and shared settings, preserves existing files, and verifies the resulting workspace. Prefer the [README quick start](../README.md#quick-start) when installing instruction entry points into an existing profile.

```bash
# Clone agents-config if not present
git clone git@github.com:brando90/agents-config.git ~/agents-config 2>/dev/null || true

# Keep Claude Code defaults in each account so a repository refresh cannot change them.
mkdir -p ~/.claude
if [ ! -e ~/.claude/settings.json ] && [ ! -L ~/.claude/settings.json ]; then
  cp ~/agents-config/claude-code-settings.json ~/.claude/settings.json
fi
python3 ~/agents-config/scripts/claude_model_policy.py --apply

# Install the canonical Claude and Codex instruction entry points.
ln -sf ~/agents-config/CLAUDE.md ~/CLAUDE.md
mkdir -p ~/.codex
ln -sf ~/agents-config/AGENTS.md ~/.codex/AGENTS.md
ln -sf ~/agents-config/AGENTS.md ~/AGENTS.md       # optional compatibility
ln -sf ~/agents-config/AGENTS.md ~/agents.md       # legacy home-level compatibility
```

### Lid Never Sleeps

If Brando says this Mac should never sleep, especially when the lid closes, load
[`~/agents-config/machine/mac-never-sleep-lid.md`](mac-never-sleep-lid.md)
before acting.
The core setting is `pmset disablesleep 1`; do not rely on Amphetamine or
`caffeinate` assertions alone for lid-close behavior. If the live lid flag stays
enabled, do not claim lid-close behavior is solved until Amphetamine
Closed-Display Mode is enabled and verified explicitly. Never store the Mac
login password in plaintext.

## Trusted AI Agent Setup

For full-trust local AI-agent setup on each Mac, first use [`~/agents-config/machine/macos-ai-apps/ai_agent_automatable_setup_codex_clauded.md`](macos-ai-apps/ai_agent_automatable_setup_codex_clauded.md), then complete [`~/agents-config/machine/macos-ai-apps/manual_macos_permissions_checklist_ai_apps.md`](macos-ai-apps/manual_macos_permissions_checklist_ai_apps.md). These docs deliberately avoid bypassing macOS TCC/SIP or creating permanent passwordless `sudo`.

## Tools

### Coding-agent CLIs (Cursor, Grok, Antigravity)

Install or refresh Cursor Agent (`agent`), Grok Build (`grok`), and Antigravity (`agy`) with the shared playbook — same script on this Mac, Sanmi's Mac, and SNAP:

```bash
bash ~/agents-config/scripts/install_agent_clis.sh
bash ~/agents-config/scripts/install_agent_clis.sh --status
```

Google-model coding-agent work uses `agy` signed into a Google account. Do not install the deprecated `@google/gemini-cli`. Full table, Grok-vs-Cursor `agent` conflict, and login commands: [`~/agents-config/machine/agent-clis.md`](agent-clis.md).

### Toggl Track through Pipedream hosted MCP

The working Mac connection uses Pipedream's hosted project server at
`https://remote.mcp.pipedream.net/v3` in free **development** mode. Codex and
Claude Code use dynamic headers to refresh Pipedream credentials from a private
mode-0600 file; no local server or demo is involved. See the exact configuration,
reconnect steps, Claude reuse command, and other-agent requirements in
[Toggl Track for Brando's agents](toggl.md).

Verified 10-28-2026: one workspace and zero current-day entries in Pacific time;
no entries changed. Claude's user-scoped server reports `Connected`. The separate
consumer URL `https://mcp.pipedream.net/v2` stalled during browser sign-in and is
not the currently configured Mac route. Other agents need independent verified
authentication. The hosted Toggl tool catalog lacks a create-entry action; use
the documented hosted API proxy for authorized fills after checking for duplicates.

### Vibe (Mistral) + Leanstral

Vibe/Leanstral uses Mistral provider keys and a direct Python client. Hard Rule 9 in
[`~/agents-config/INDEX_RULES.md`](../INDEX_RULES.md) allows it: load the key at
runtime, keep it within its owner's scope and budget, and cap and cost-estimate
unattended runs.

### Agent board (which agent is in which tmux window)

Use the same columns for personal Claude Code (`cc`), Vals Claude Code (`ccv`),
Codex (`cxd`) and SNAP, in that order.

```text
tmux | Agent | Id | Where | Model+effort | Task | Expt | Last
```

- **Where.** Show the full working directory, including `/Users/<you>` on a Mac
  or `node:/lfs/…` on SNAP.
- **Expt.** For each local transcript, count the last 200 experiment mentions
  in working paths, user and assistant messages and tool inputs. Exclude tool
  output. Show the most frequent `experiments/<NN_name>`, then the runner-up if
  it has at least half the mentions. Use `-` for none. Cache in
  `~/.agent-board/expts.json`. Use the job’s directory on SNAP.
- **Order.** Match terminal tabs using the oldest process start time on each
  attached terminal. Recompute when tabs change. Terminal numbers get reused.
  Sort stably by tab order alone. Keep unattached rows in order at the bottom.

- Install / re-install on any Mac (idempotent; SNAP nodes need nothing, the Mac polls them over ssh):
  `bash ~/agents-config/scripts/agent_board_install.sh` — writes the two launchd jobs (`com.brando.agentboard` renders `~/.agent-board/board.html` every 20 s with `--snap`; `com.brando.agentboard.summarize` tops up one-line session summaries every 5 min via `claude -p --model claude-sonnet-5-5`), adds the `board` / `board-open` zsh aliases, and registers `scripts/agent_session_register.sh` as a Claude Code `SessionStart` hook in `~/.claude` and `~/.claude-vals`.
- View: `board` (terminal, last 24 h) · `board-open` (browser, auto-refreshes) · errors in `~/.agent-board/agentboard.err`.
- Phone: `python3 ~/agents-config/scripts/agent_board_phone.py` installs a dedicated private Tailscale connection after `brew install tailscale`; see [`~/agents-config/machine/mac-agent-board-phone.md`](mac-agent-board-phone.md) for sign-in, Home Screen access, and stopping. Serve only the single board file, never the runtime directory. The page stacks rows on phones and warns when its snapshot is more than 90 seconds old.
- **Check freshness.** Read each field from the newest evidence. Use
  `current_model()` on the transcript tail after `/model` or `/effort` changes.
  If a column goes stale despite the 20-second refresh, fix the lookup.
  Add a column only if it can stay current.

- **Recover a session after a restart.** Claude keeps the transcript in
  `~/.claude*/projects/<cwd-slug>/<id>.jsonl`. Reapply session-only `/effort`
  settings and restart any needed background agents. Old window assignments expire.

  1. List inactive interactive sessions with
     `python3 ~/agents-config/scripts/agent_board.py --resume-dead`. It checks
     one week. The `board` alias defaults to 24 hours, so pass `--hours 168`.
  2. Preview with `--dry-run`. Select `--resume-dead <id> [<id>…]` or
     `--resume-dead all`. Use `--fork` for `--fork-session` and a new ID.
     The command opens a window per session in the current tmux session,
     the first available one or a new detached `recovered` session. Each
     window runs `clauded --resume <id>` (`clauded-vals` for `ccv`) in its
     original directory. The model waits for your input.
  3. Check the exit code. A skipped selection returns 1. Recovery serializes
     attempts per transcript, rechecks processes and refuses live sessions,
     finished one-shots or an unreadable process table. It deduplicates IDs
     and types only full UUIDs. A starting or failed window reserves the
     transcript indefinitely. Use the printed `tmux select-window` command
     to inspect it. Use `tmux kill-window` only on that failed window, then retry.

- **Read the tmux column.** Each live process gets a row. Two resumes can write
  to one transcript. Identify them by window and process ID and keep one.

  | Entry | How to interpret it |
  |---|---|
  | Claude | `~/.claude*/sessions/<pid>.json` gives session, window and pane, e.g. `"tmux":"8:@8.%8"`. |
  | Codex | Match an explicit resume ID first. Match new threads by rollout `session_meta` and process start time. |
  | `? (resume)` | A picker, session name or `--last` leaves thread identity uncertain. |
  | SNAP | Attach on that node with `tmux attach -t <name>`. |
  | `cursor`, `chatgpt`, `vscode` | App terminal outside tmux. |
  | `—` | No live process. Use `board --hours 168 --resume-dead <id>` or resume manually in the original directory. |
  | `one-shot` | Finished `claude -p`. Read its transcript. The `"entrypoint":"sdk-cli"` stamp distinguishes it from `cli` and `claude-desktop`. |
- Source: `~/agents-config/scripts/agent_board.py` (`--hours`, `--all`, `--html`, `--snap`, `--summarize`).

### Remote status receipt contract

Trigger Rule 52 applies to all agent families. `scripts/agent_board_remote_status.py` is sent over the existing secure-shell connection and reads bounded, allowlisted fields from `acknowledgement.json`, `progress.json`, `driver_identity.json` and `watchdog.json` beside the worker's `repo/` directory. The acknowledgement must match the terminal session and checkout. A nonempty identical `run_id` binds the other receipts to that scientific run; without it, counts are labelled an unverified runtime snapshot and driver/watchdog evidence is not attributed to the run. Record process identifiers with start ticks and boot identity to reject reused identifiers. Writes belong to the execution owner, not the board observer.

Remote polling is cached for 120 seconds; normal local rendering remains 20 seconds. This path invokes no language model. The separate optional prose summarizer is a different feature and may consume subscription tokens. On failed polling or evidence older than five minutes, the board marks stale/unverified status; coordinator activity and driver activity remain distinct. The local Mac/app and remote connectivity must be available. Receipt support currently covers this runtime layout; it does not imply every historical worker has adopted it.

## Paper PDFs refresh themselves (paper_watch, 09-16-2026)

`~/agents-config/scripts/paper_watch.py` runs as the launchd user agent `com.brando.paper-watch` (installed with
`bash ~/agents-config/scripts/install_paper_watch.sh ~/veribench`; add more repo paths as arguments; `--uninstall` removes it).
It polls every `paper_latex*/<VENUE>/` in the watched repos every 2 s and recompiles through the repo's
`.claude/hooks/compile_paper_on_edit.sh` whenever any `.tex`, `.bib`, style, or figure file changes, whoever changed it
(Cursor save, agent shell edit, Codex, `git pull`). Every `00_main_*.pdf` beside the sources is therefore always the latest
build; open it in Cursor and it reloads. Log `~/Library/Logs/paper_watch.log`; status `launchctl print gui/$(id -u)/com.brando.paper-watch`.
Dirs with a `.no-autocompile` marker are skipped. Trigger Rule 35 in `INDEX_RULES.md` records the policy.

## Chrome zombie leak / Cursor terminal stall (09-17-2026)

If the Cursor terminal “takes ages” and the chassis is hot, load
[`~/agents-config/machine/macos-chrome-zombie-leak.md`](macos-chrome-zombie-leak.md)
(Trigger Rule 59). Typical cause: Google Chrome stopped `wait()`-ing dead renderer
children (hundreds of zombies, 0% CPU each) while Network/Storage helpers spun.
Install the tripwire once: `bash ~/agents-config/scripts/install_chrome_zombie_watch.sh`.

## Google Workspace Command-Line Interfaces (CLIs) on Brando's MacBook Pro (12-02-2026)

- **Never hijack Brando's personal Chrome (`control-chrome`)** when a silent background command-line interface (CLI: `gdocs`, `gdrive`, `gslides`) or Antigravity's built-in browser can be used (Trigger Rules 62, 63, and 96).
- **Google Docs (`gdocs`, verified `12-02-2026` on Brando's MacBook Pro `/Users/brandomiranda`):** `~/.gemini/antigravity/bin/gdocs` is authenticated as `brandojazz@gmail.com` with an auto-refreshing Open Authorization 2.0 (OAuth 2.0) refresh token (`gdocs auth status` shows `Logged in`, `Auto-refresh: Enabled`, `documents` + `drive` scopes; check `gdocs auth status` on other Macs). Use `gdocs` directly for reading, creating, editing, and importing Markdown (`gdocs mutate import-md <file.md> --title "..." --auto-fit-tables --strict-math --json`, where `--strict-math` fails fast on raw `$...$` LaTeX so convert math to Unicode before importing; note Drive's converter escapes `_` as `\_` inside `<https://...>` autolinks, so repair underscored links post-import via `gdocs mutate sed` + `format-text --url` and verify via `gdocs readonly info --json`) instead of opening the built-in browser pane or the `google-drive` Model Context Protocol (MCP) server (which returned `Unauthorized` on `12-02-2026`).
- **Google Drive & Google Slides (`gdrive`, `gslides`):** `~/.gemini/antigravity/bin/gdrive` and `~/.gemini/antigravity/bin/gslides` use the same official OAuth 2.0 CLI login flow (`gdrive auth login`, `gslides auth login`; both `Not logged in` on Brando's MacBook Pro as of `12-02-2026` — verify `<cli> auth status` per Mac). Once authenticated, prefer `gdrive mutate share <fileID> --type anyone --role reader --notify=false` for Trigger Rule 68 link sharing and `gslides` for live presentation reads/edits.
- **Built-in browser persistence & credential boundary:** Antigravity's built-in browser maintains an isolated, persistent cookie profile separate from Google Chrome (`https://antigravity.google/docs/browser`), so signing in once inside the built-in browser persists across tabs and app restarts. Keep CLI OAuth tokens exclusively in `~/.gemini/antigravity/plugin_data/<plugin>/token.json`; never copy, print, or commit token files, and never extract browser cookies.
