---
name: devices
description: Use when handling WhatsApp, phone delivery, opening files in an editor, Mac freezes, Chrome process buildup or a shell picking the wrong Node.
---

# Reach his phone, editor, Mac and shell

**Use existing WhatsApp links only.** Stop pending pairing and send tests.
Do not open a new login, request a code, retry in another profile or unlink a device.
General browser or connector approval does not authorize pairing. If a login screen
appears, stop. [Rule 63](references/devices.md#trigger-rule-63) covers phone delivery.

**In Muse and Mistral Vibe,** use only the linked Mac app
(`net.whatsapp.WhatsApp`) through native computer use. Skip the route list
below. Keep the tools installed. Never open WhatsApp Web or a login link.
If the Mac app cannot perform the requested action, stop and report why.

**When he asks you to text, message or ping him or himself, or a task must reach his
phone,** send it on WhatsApp first, to the "Message yourself" chat (his own contact name
is in your `devices` settings), and verify the sent state. Skip the text if he says email
is enough. Take the first route that works:
1. Already-linked WhatsApp Web in the agent's own browser (the Claude desktop app's pane).
2. The desktop app (`net.whatsapp.WhatsApp`) through background computer-use `app_*` tools
   that keep its window out of the foreground.
3. WhatsApp Web in his real Chrome, only if already linked there and routes 1 and 2 fail.

Bring an app forward or take over the screen while he works only if no background route
exists and he approves. For a requested phone ping, use SMS/RCS through Google
Messages for web or iMessage only if WhatsApp is unreachable. Name the channel used.

**When opening files for him to read, rate or edit,** run
`cursor -n <project root> <file> ...` once with every file needed and verify the window.
Avoid `cursor -r` and a bare `cursor <root> <files>`, which can target the wrong
multi-root workspace. Skip the desktop per-file route that prompts for each file.

**When he asks for Markdown that is edited while it looks formatted,** keep the real
file and path as the source of truth, with Save and Copy Path intact, and follow the
[editing preference and editor findings](references/markdown-editing.md). A read-only
preview, a source-plus-preview pair or an exported copy does not complete the request.

**When a frozen Cursor terminal, overheating, load in the hundreds, Chrome `<defunct>`
processes or an unusable Mac is reported,** read the
[Mac Chrome playbook](../../machine/macos-chrome-zombie-leak.md) and run
`python3 ~/agents-config/scripts/chrome_zombie_watch.py --check` before any repair. Try
Cmd-Q or `SIGTERM` on the responsible Chrome parent, then SIGKILL that parent if it
ignores them. Never `kill -9` a zombie PID, and never schedule kills of healthy Chrome.
For recurrence, install the tripwire with
`bash ~/agents-config/scripts/install_chrome_zombie_watch.sh`.

**When a shell picks the wrong Node,** let nvm choose it in `.bashrc`: source `nvm.sh` so
the active Node bin comes first, and remove hardcoded version prepends such as
`export PATH=".../.nvm/versions/node/v24.14.0/bin:$PATH"`. Then `npm install -g <tool>`
updates the binary the shell runs after `nvm install`. See the "npm globals - update loop
gotcha" section of the [SNAP guide](../../machine/snap.md).

## Rules of engagement

**Authorized:** texting him on WhatsApp, opening files in a new window, and the
Chrome-parent steps above.
**Ask only when:** an app must come forward or the screen must be taken over while he works.
**Ends when:** the sent state or the Cursor window is verified.

**Rule aliases:** [Trigger Rule 63](references/devices.md#trigger-rule-63), [Trigger Rule 65](references/devices.md#trigger-rule-65), [Trigger Rule 59](references/devices.md#trigger-rule-59), [Guideline Rule 22](references/devices.md#guideline-rule-22)
