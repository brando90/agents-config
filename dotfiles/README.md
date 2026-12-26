# Shared dotfiles and pane shortcuts

**Doc link:** <https://github.com/brando90/agents-config/blob/main/dotfiles/README.md>

**TLDR:** `agents-config` is now the canonical repository for shared agent instructions, dotfiles and app shortcuts; do not add new configuration to `brando90/.dotfiles`. Cursor and Ghostty running Herdr share Control+Command+Down/Right for splits, keeping Herdr's machines-and-agents sidebar intact.

## Codex Vals in Correlation Is Not Trust (12-26-2026)

The [launcher](vals-reset/launcher.zsh) gives `codexd-vals` and `codexdvals` the same Vals profile. The [local helper](vals-reset/recover.py) waits for included usage on an ordinary interactive launch from the project root. It never redeems a credit. The existing model and effort stay fixed. Headless jobs, maintenance commands and other projects keep their original behavior.

While that terminal stays open, the helper checks the latest turn header every three minutes for up to eight days. A failed turn must have the explicit usage-limit code and a matching exhausted Vals window. After the scheduled reset it checks the account, spending controls, 80 percent reserve, thread owner and failed turn again. It asks the original thread to continue once. The queue command can succeed before delivery, so the helper records whether a new turn appeared. It never repeats an uncertain delivery. A closed terminal, a different turn, a cancellation or an unverified account prevents recovery.

On the original Mac, install the helper at `~/.local/share/vals-codex-reset/recover.py` with owner-only permissions. Replace only the old `codexd-vals` function in `~/.zshrc` with the launcher definitions. Open a fresh terminal. Check the account without starting a task with `/usr/local/bin/python3 -I ~/.local/share/vals-codex-reset/recover.py --check`. Run the offline tests with `python3 -m unittest discover -s dotfiles/vals-reset`.

To stop monitoring and disable future waits, run `touch ~/Library/Logs/vals-codex-reset/STOP`. The [manifest](../automation/manifest.md) lists the log and scope. The native transcript keeps the original thread history.

## One shortcut vocabulary

| Action | Cursor editor groups | Ghostty running Herdr |
|---|---|---|
| Split below | Control+Command+Down | Control+Command+Down |
| Split right | Control+Command+Right | Control+Command+Right |
| Focus left/down/up/right | Control+Option+Command+arrow | Control+Option+Command+arrow |

Cursor's existing Control+Command+Down shortcut is the anchor. Ghostty translates these chords to Herdr's existing Control+B prefix commands (`-`, `v`, `h`, `j`, `k`, `l`); this avoids depending on Command-key encoding inside a terminal. No Herdr restart or key changes are needed. Mouse capture and copy-on-select remain unchanged.

**Scope:** Cursor commands split editor groups, not its integrated terminals or agent chat panels. Ghostty translation is intended for Herdr: outside Herdr it sends Control+B and a character to the foreground program, not a native Ghostty split. The shared split keys replace Ghostty's default split-resize bindings on those two chords. Native Command+D / Command+Shift+D remain unchanged and split Ghostty itself; they do not preserve a single Herdr sidebar.

## Install and reload

```bash
python3 ~/agents-config/scripts/install_dotfiles.py --diff   # preview exact changes
python3 ~/agents-config/scripts/install_dotfiles.py --apply  # install
```

The installer preserves unrelated settings and comments, appends a marked Cursor override block, and adds a Ghostty `config-file` reference to the tracked fragment. Re-running is idempotent. Existing files are backed up privately under `~/.local/state/agents-config/dotfiles/backups/`. Credentials and unrelated live settings are not imported into Git.

Cursor watches its keybindings file. In Ghostty press **Command+Shift+comma** to reload configuration, then test the split keys inside Herdr. Configuration validation is not proof of live key delivery; confirm that only the right pane area splits and the sidebar stays singular. Reloading does not restart agents. Control+B followed by minus remains a fallback.

To undo, remove the marked blocks from the live Cursor and Ghostty files, or restore the private backups (taking care not to overwrite newer edits). No shell startup files are installed by this command.

## Assistant message shortcuts — 12-01-2026

Codex Desktop sends with Enter when idle, queues with Enter while working, and steers with Cmd+Enter or Ctrl+Enter. Shift+Enter adds a line. In Antigravity, enable **Queue until after the current turn** and **Press Enter to send**. In T3 Code, choose Enter to send and Queue for follow-ups. In Cursor, choose Queue as the default and Steer for immediate delivery. Zed's agent panel uses its own immediate-send action, which interrupts generation.

The [Mac helper](assistant-shortcuts/main.swift) translates Return in Antigravity Desktop and Claude Desktop Chat. It also holds plain-text follow-ups when you press Enter during a reply in a private Grok Bot conversation or in Gemini. A menu-bar count shows held messages. Delivery waits until the original chat is selected, its turn finishes and its composer is empty. Formatted Grok drafts and attachments stay in the composer. After a helper restart, use its menu-bar item to copy a recovered draft. Held drafts are stored under `~/Library/Application Support/Assistant Shortcuts/` with owner-only permissions.

Cmd+Enter and Ctrl+Enter steer the active turn in Grok Bot and Gemini Task. Grok can interrupt and resume its current tool as it takes new instructions. In regular Gemini Chat on the tested Mac, both modifiers leave the draft in the composer while a response is running. Gemini Task accepts both shortcuts during an active tool call.

Install with `bash ~/agents-config/dotfiles/assistant-shortcuts/install.sh`, then enable **Assistant Shortcuts** in macOS Privacy & Security → Device Control and Data Access (Accessibility on earlier macOS versions). The helper starts at login. Updates use the same Mac-local signing certificate and non-exportable private key in the login keychain, so macOS can recognize the updated helper. Keep that identity when updating or migrating the installation.

To stop the helper, run `launchctl bootout "gui/$(id -u)/com.brando.assistant-shortcuts"`. To remove it from future logins, remove `~/Library/LaunchAgents/com.brando.assistant-shortcuts.plist` and move `~/Applications/Assistant Shortcuts.app` to Trash.

## Legacy migration — 10-23-2026

All 14 files tracked at `.dotfiles` revision `86f080658c572fcaa09b15fe1930c084332b93cf` were copied byte-for-byte to `legacy/`, including hidden shell files, editor configuration, setup scripts, original README and MIT license. `legacy-manifest.json` records the source revision and SHA-256 checksums; the installer verifies every checksum. The old GitHub repository retains its complete commit history as a read-only archive after the migration notice is published.

**Legacy does not mean active:** these older scripts include machine-specific paths and historical package choices. Preserve them as references; do not source or install them wholesale over the current Mac or remote hosts. New maintained configuration belongs under `~/agents-config/dotfiles/` (or an existing app-specific `config/` directory), with an explicit installer and host verification. Secrets stay outside Git.

The initial migration installed only this Mac's Cursor/Ghostty configuration. Zed and automatic agent updates have separate installers below. Remote hosts and other Macs are not implicitly changed, and running agents do not reload their instruction files merely because this repository is updated.

## Automatic agent updates — 11-11-2026

[Agent-update configuration](agent-updates/README.md) maintains installed Mac command-line tools through one locked LaunchAgent and enables supported desktop automatic-update preferences. Run `python3 ~/agents-config/scripts/install_agent_updates.py --apply` once to enroll a Mac; routine updates then run without manual commands. This is separate from Pi settings synchronization and does not change accounts or model defaults.

## Zed — 10-26-2026

`dotfiles/zed/` holds the shared Cursor preset (`base_keymap: "Cursor"`), keyboard bindings, panel layout and look: theme mode Light with Gruvbox Light (dark stays One Dark), as set in Zed > Settings > Appearance > Theme on 10-27-2026. The second look he uses, Gruvbox Dark Soft, is a profile with the same layout and keybindings. Cmd+B toggles the left file sidebar immediately, regardless of whether the editor or tree has focus. Cmd+Shift+E focuses the project tree. Cmd+Alt+B toggles the right agent dock; Cmd+E toggles Zed's separate Threads sidebar (Cursor's Toggle Agent layout), and Cmd+Alt+S is Save All, as in Cursor. The rest of Cursor's shortcuts are mapped too: see [`zed/README.md`](zed/README.md) for the table and the few Cursor shortcuts Zed cannot do.

**Install the bindings and layout together.** Cmd+B uses `workspace::ToggleLeftDock`, with `project_panel.dock` set to `left` and `agent.dock` set to `right`. `agent.threads_sidebar.auto_open` is `false` so opening another project does not automatically expose the extra Threads column. If that column is already visible, hide it once with Cmd+E; it is separate from the left dock. Keep Vim mode and unrelated host preferences when merging these settings.

`install_dotfiles.py` installs both files into `~/.config/zed/`, with a private backup under `~/.local/state/agents-config/dotfiles/backups/` before any change. It is merge-safe and idempotent. `keymap.json` goes in as one marked `agents-config pane shortcuts` block that keeps your own bindings and comments. From `settings.json` it sets only `base_keymap`, `theme` (mode `light`, light `Gruvbox Light`, dark `One Dark`), `icon_theme` (system mode, Zed (Default)), one settings profile named `Gruvbox Dark Soft` (the same look with Gruvbox Dark Soft as the light-mode theme; pick it in Zed's settings-profile selector, and your other profiles stay as they are), `agent.dock`, `agent.threads_sidebar`, `project_panel.dock`, `git_panel.dock` and `outline_panel.dock`. Vim mode, fonts, agent servers and every other preference stay as they are, and a second run reports `Unchanged`. Comments inside a rewritten top-level value (for example inside `agent`) are not kept, so use the backup if you need them. Secrets stay outside Git.

Test without touching your real files: `python3 scripts/install_dotfiles.py --home "$(mktemp -d)" --diff`.

Verify with a real folder and a file open: focus the editor, press Cmd+B once to hide the tree and once to restore it; then repeat while the tree has focus. Every press must change sidebar visibility, with no intermediate focus-only step. `project_panel::Toggle` and `project_panel::ToggleFocus` do not reproduce this behavior. An empty workspace has no directory tree to display.
