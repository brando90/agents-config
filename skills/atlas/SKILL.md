---
name: atlas
description: Use when the user explicitly asks to control tabs, find bookmarks, or search history in the installed ChatGPT Atlas app on macOS.
---

# Control ChatGPT Atlas

Find the right window and tab before acting. Two tabs can share a title.

## Identify the target

Use the [Atlas tool](scripts/atlas_cli.py) to check the installed app and
list open tabs. Match the URL as well as the title. Use the window ID
and one-based tab index from the current listing.

```bash
tool="$HOME/agents-config/skills/atlas/scripts/atlas_cli.py"
uv run --python 3.12 python "$tool" tabs --json
```

## Act and verify

Follow the [command examples](references/procedure.md) for opening,
focusing, reloading or closing a tab. List tabs again to verify the change.

For bookmarks and history, select the [active local profile](references/atlas-data.md).
A history match tells you a page was visited. Check the tab list to see
whether it is still open.
