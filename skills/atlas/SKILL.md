---
name: atlas
description: Use when someone explicitly asks to control tabs, find bookmarks, or search history in the installed ChatGPT Atlas app on macOS.
---

<a id="atlas-control-macos"></a>

# Control ChatGPT Atlas on a Mac

Use the bundled [Atlas command-line tool](scripts/atlas_cli.py) for the requested
Atlas task. Tab commands talk to the running app through AppleScript. Bookmarks
and history come from its local browser profile.

<a id="quick-start"></a>

## Find the installed app

The tool looks for `ChatGPT Atlas.app` in `/Applications` or `~/Applications`.
Use the shared source path so the same commands work from any linked client.
The bundled tool carries its [Apache 2.0 license](LICENSE.txt).

```bash
export ATLAS_CLI="$HOME/agents-config/skills/atlas/scripts/atlas_cli.py"
uv run --python 3.12 python "$ATLAS_CLI" app-name
```

If macOS denies AppleScript access, allow the terminal to control ChatGPT Atlas
in System Settings → Privacy & Security → Automation.

<a id="tabs-workflow"></a>

## Find the tab before acting on it

List the tabs. Use `tabs --json` for structured output or `tabs` for a table.

```bash
uv run --python 3.12 python "$ATLAS_CLI" tabs --json
```

Append one of these commands to `uv run --python 3.12 python "$ATLAS_CLI"`.
For an existing tab, substitute its listed window ID and one-based tab index.

| Request | Command |
|---|---|
| Focus a tab | `focus-tab <window_id> <tab_index>` |
| Open a new tab | `open-tab "https://chatgpt.com/"` |
| Reload a tab | `reload-tab <window_id> <tab_index>` |
| Close a tab | `close-tab <window_id> <tab_index>` |

<a id="bookmarks-and-history"></a>

## Find a bookmark or history entry

Use the same command prefix with the arguments below. The tool queries a
temporary copy of the history database to avoid locks.

| Request | Command |
|---|---|
| List up to 100 bookmarks | `bookmarks --limit 100` |
| Find bookmarks matching “docs” | `bookmarks --search "docs"` |
| Find up to 50 history entries for “openai docs” | `history --search "openai docs" --limit 50` |
| List today's history in local time | `history --today --limit 200 --json` |

<a id="references"></a>

If history looks stale or empty, ask which Atlas installation the user uses.
Check the standard and beta data roots and inspect the profile with the newest
`History` file. See [Atlas profile paths, timestamps and AppleScript commands](references/atlas-data.md).
