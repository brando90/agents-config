<a id="atlas-data-paths-macos"></a>

# Find the Atlas profile on macOS

The command-line tool reads the standard install. When investigating missing
history, compare the modification times of `History` in both installations.

| Installation | Data root |
|---|---|
| Standard | `~/Library/Application Support/com.openai.atlas/browser-data/host/` |
| Beta | `~/Library/Application Support/com.openai.atlas.beta/browser-data/host/` |

Read `Local State` under the data root. `profile.last_used` names the active
profile directory. The tool falls back to `Default` when that directory is
unavailable. Each profile holds `Bookmarks` (JSON) and `History` (SQLite,
table `urls`). Chromium stores `last_visit_time` in microseconds since
1601-01-01 UTC. The history command displays local time.

<a id="applescript-assumptions"></a>

## Address a window or tab

Use ChatGPT Atlas as a single AppleScript target. The tool uses these
entries in its Safari-style dictionary.

- `every window` and `every tab of w` to enumerate tabs
- `active tab index` to focus a tab
- `make new tab with properties {URL:"..."}` to open one
- `close tab <n>` and `reload tab <n>` to act on its tab index
