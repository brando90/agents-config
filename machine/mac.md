# Machine: Mac — macOS (Apple Silicon)

**Doc link:** <https://github.com/brando90/agents-config/blob/main/machine/mac.md>

**Shell: zsh** (`~/.zshrc`). Read `~/.zshrc` for paths, envs, aliases, and tool locations.

## Default assistant computer

Brando's standing preference, 11-13-2026: **Sanmi's MacBook Air is the assistant's default machine; the MacBook Pro is his main laptop.** Use the Air for browser tabs, computer use, screen control and other visible app work so the assistant does not interrupt him on the Pro. Verify the selected computer before opening or manipulating an app, and carry the same choice into subagent handoffs and scheduled tasks.

This is a default, not a blanket ban: **if Brando explicitly asks to use the Pro, use the Pro.** Do not silently fall back to the Pro for visible work when the Air is unavailable. Non-disruptive command-line work on an explicitly requested computer remains within the task's scope. A machine preference neither grants unrelated action permission nor bypasses authentication or platform requirements.

## Behavioral Constraints

- **Shared agent access policy:** apply [routine authentication recovery and per-host client verification](../workflows/reliable-agent-dispatch.md#authentication-recovery) to Codex, Claude Code, Cursor Agent and Antigravity on both Macs. Restore authorized sign-ins through the existing browser when possible; verify each remote client independently and keep credentials out of agents-config.

- **Reuse working setup:** follow [verified-host bootstrap](../workflows/verified-host-bootstrap.md) before rebuilding an integration on a laptop. Retrieve approved portable settings from the private hub or a verified replica, compare freshness, and install a native runtime; derive the actual local home and verify global instruction files.

- **Verification codes and SMS:** when an authorized service (like Stanford Duo) prompts for an SMS passcode, inspect the paired Google Messages web tab (`messages.google.com/web/conversations`) in Chrome on this Mac before asking Brando to consult his phone.
- **No CUDA.** Do not attempt vllm, sglang, or bitsandbytes — Linux-only. Run those on cluster.
- **Docker Desktop must be running.** If you see `Cannot connect to the Docker daemon`, open Docker Desktop and wait for it to start.
- **Check arch with** `sysctl -n hw.optional.arm64`. `uname -m` may lie under Rosetta.

## Setup

For a new Mac, use the [setup prompt and interaction checklist](new-mac-setup.md). It combines the maintained installers and shared settings, preserves existing files, and verifies the resulting workspace. Prefer the [README quick start](../README.md#quick-start) when installing instruction entry points into an existing profile.

```bash
# Clone agents-config if not present
git clone git@github.com:brando90/agents-config.git ~/agents-config 2>/dev/null || true

# Symlink Claude Code settings (model=claude-fable-5-1, effortLevel=max)
mkdir -p ~/.claude
ln -sf ~/agents-config/claude-code-settings.json ~/.claude/settings.json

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

One page listing every agent session — local Claude Code (personal `cc` and Vals `ccv` configs), local Codex (`cxd`), and the jobs running in byobu/tmux sessions on the SNAP nodes — with the **same eight columns in every table**: `tmux | Agent | Id | Where | Model+effort | Task | Expt | Last` (personal table first, then Vals, Codex, SNAP). **Where** is the fully expanded working directory — the `/Users/<you>` prefix says which laptop, a DHCP hostname does not; SNAP rows are `node:/lfs/…`. **Expt** is the `experiments/<NN_name>` directory the agent's own recent actions and prose reference most (last 200 mentions in cwd, user/assistant text and tool inputs; tool outputs are ignored so a `cat CLAUDE.md` does not count), a runner-up beneath when it has at least half as many, `-` when the session never referenced one; SNAP rows use the job's experiment dir; cached per transcript in `~/.agent-board/expts.json`. **Every table reads in your terminal's tab order** (Brando 2026-09-04): a tab's position is the birth time of the oldest process on the tty its tmux client is attached to — a terminal app spawns one shell per tab and lists tabs in the order they were opened — so the board reads top-to-bottom like the Cursor integrated terminal and re-derives itself whenever a tab opens or closes. Do **not** use the tty *number*: ptys are recycled, and on 2026-09-04 session 3 held `ttys022` while session 6 held `ttys025` although 6's tab was opened eight minutes earlier, which mis-ordered the Vals table. The sort key is tab position alone and the sort is stable, so rows with no tab of their own (SNAP jobs, exited sessions) keep their table's existing order at the bottom instead of being reshuffled. Code lives in this repo; the runtime is per machine.

- Install / re-install on any Mac (idempotent; SNAP nodes need nothing, the Mac polls them over ssh):
  `bash ~/agents-config/scripts/agent_board_install.sh` — writes the two launchd jobs (`com.brando.agentboard` renders `~/.agent-board/board.html` every 20 s with `--snap`; `com.brando.agentboard.summarize` tops up one-line session summaries every 5 min via `claude -p --model claude-sonnet-5`), adds the `board` / `board-open` zsh aliases, and registers `scripts/agent_session_register.sh` as a Claude Code `SessionStart` hook in `~/.claude` and `~/.claude-vals`.
- View: `board` (terminal, last 24 h) · `board-open` (browser, auto-refreshes) · errors in `~/.agent-board/agentboard.err`.
- Phone: `python3 ~/agents-config/scripts/agent_board_phone.py` installs a dedicated private Tailscale connection after `brew install tailscale`; see [`~/agents-config/machine/mac-agent-board-phone.md`](mac-agent-board-phone.md) for sign-in, Home Screen access, and stopping. Serve only the single board file, never the runtime directory. The page stacks rows on phones and warns when its snapshot is more than 90 seconds old.
- **Freshness contract (Brando 2026-09-04): every column shows the CURRENT state, derived from the newest evidence — never the first occurrence in a transcript.** The render already runs every 20 s, so a stale cell is a bug in how the value is read, not a cadence problem. Concretely: model and effort come from the *tail* of the transcript (`current_model()`), because `/model` and `/effort` mid-session rewrite those fields in later lines and a head-only scan reported `fable5` for a session already switched to `opus`. When adding a column, ask what makes it go stale and read the end, not the beginning; a column that cannot be kept true does not belong on the board.
- **Bringing sessions back after a restart or a dead tmux server (2026-09-08):** a killed `claude` process loses nothing but itself — the conversation is the transcript under `~/.claude*/projects/<cwd-slug>/<id>.jsonl`. `python3 ~/agents-config/scripts/agent_board.py --resume-dead` (a week back by default; the `board` alias pins `--hours 24`, so pass `--hours 168` with it) lists every interactive transcript with no process behind it; `--resume-dead <id> [<id>…]` or `--resume-dead all` opens one tmux window per session in the tmux session you run it from (else the first one, else a new detached `recovered`), `cd`s to the session's own cwd and types `clauded --resume <id>` (`clauded-vals` for `ccv`) into it. Nothing reaches the model until you type in that window; `--dry-run` prints the tmux commands, `--fork` adds `--fork-session` (new id, original transcript untouched). What does not survive the process: the session-only `/effort` override (re-run it), background agents, the old window mapping. Live sessions and finished one-shots are refused by name, an id given twice (a prefix and its full form) opens once, only UUIDs are ever typed into the shell, and when the process table cannot be read (a live session would look dead and get forked) nothing is resumed at all; the exit code is 1 whenever any pick did not open. Recovery attempts are serialized per transcript and refresh live-process evidence before opening a window. A recovery window that is still starting, or whose startup failed, reserves that transcript: inspect it, close only that specific failed window, then retry. The refusal prints exact `tmux select-window` and `tmux kill-window` commands; reservations never expire just because time passed. On 2026-09-06 a restart with the lid closed killed nine idle sessions (five `cc`, four `ccv`); all came back this way.
- Where the tmux column comes from: Claude Code's own per-process registry `~/.claude*/sessions/<pid>.json` (`"tmux":"8:@8.%8"` = session:window.pane) — exact, no inference; Codex threads first match an explicit resume identifier; newly created threads use process start time (rollout `session_meta`). A live resume selected by `--last`, a picker, or a session name has uncertain thread identity and displays `? (resume)` instead of a false stopped/running claim; SNAP rows show the tmux session name on that node (`tmux attach -t <name>` there). `cursor` / `chatgpt` / `vscode` mark an app terminal outside tmux; `—` means no live process (`board --hours 168 --resume-dead <id>` brings it back, see below; by hand `clauded --resume <id>` from its cwd); `one-shot` means a `claude -p` job that has finished — its answer is the transcript, there is nothing to resume, and it was never waiting on you (read from the `"entrypoint":"sdk-cli"` stamp on its records; interactive sessions carry `cli`, the desktop app `claude-desktop`). One row per **live process**, not per session: `claude --resume <id>` run in a second window is a second process appending to the same transcript, so it gets its own row naming the other window and carrying its pid — two forks of one conversation, keep one.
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
