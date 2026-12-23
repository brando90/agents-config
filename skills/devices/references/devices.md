# Phone, editor, Mac and shell

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/devices/references/devices.md>

**TLDR:** Full rule text for the `devices` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 63

**Preserve existing WhatsApp links.** As of 12-23-2026, cancel outstanding
pairing and send tests. Use only a device or browser already known to be linked.
Never start a login, ask for a scan or code, retry pairing, switch profiles to
sign in or disconnect a device. Stop at a login prompt. Only a new, explicit
request from Brando to link a specific device changes this rule.

**Text Brando on WhatsApp first.** Apply when he asks you to text,
message or ping him or himself, or when the task needs to reach his phone. If he
says email is enough, skip the text. Use WhatsApp's “Message yourself”
chat (his own phone contact is “Brando Yo”) and verify the sent state.

**In Muse and Mistral Vibe, use only WhatsApp.app** (`net.whatsapp.WhatsApp`)
on the linked Mac through native computer use. Keep the tools installed.
Never open WhatsApp Web, a sign-in link or a browser to check access. If the
app needs login, native controls are missing or the requested action exceeds
app permissions, stop and report the limitation. Do not send a test or switch
channels. For an authorized send, verify the chat and message first. Check the
sent state once and report uncertainty rather than resending.

**In other clients,** try these routes in order.

1. Try already-linked WhatsApp Web in the agent's own browser, the Claude
   desktop app's built-in pane.
2. Try the desktop app (`net.whatsapp.WhatsApp`) with background
   computer-use `app_*` tools that keep its window out of the foreground.
3. Use WhatsApp Web in Brando's real Chrome only if already linked there
   and the first two routes fail.

Bring an app forward or take over the screen while he works only if no
background route exists and he approves. For a requested phone ping, use
SMS/RCS through Google Messages for web or iMessage only if WhatsApp is
unreachable. Name the channel used.

## Trigger Rule 65

**Open files in one new project window.** When opening files for Brando to
read, rate or edit, run `cursor -n <project root> <file> …` once with every
file needed and verify the window. Avoid `cursor -r` and a bare
`cursor <root> <files>`, which can target the wrong multi-root workspace.
Skip the desktop per-file route that prompts for each file.

## Trigger Rule 59

**Diagnose Mac stalls and Chrome zombies before repair.** When a frozen
Cursor terminal, overheating, load in the hundreds, Chrome `<defunct>`
processes or an unusable Mac is reported, read the
[Mac Chrome playbook](../../../machine/macos-chrome-zombie-leak.md) and run
`python3 ~/agents-config/scripts/chrome_zombie_watch.py --check`.
Try Cmd-Q or `SIGTERM` on the responsible Chrome parent, then SIGKILL
that parent if it ignores them. Skip `kill -9` on a zombie PID. For
recurrence, use `bash ~/agents-config/scripts/install_chrome_zombie_watch.sh`
as a tripwire. Do not schedule kills of healthy Chrome.

## Guideline Rule 22

**Let nvm select Node in `.bashrc`.** Source `nvm.sh` to put the active Node bin
first. Remove hardcoded version prepends such as
`export PATH=".../.nvm/versions/node/v24.14.0/bin:$PATH"` so
`npm install -g <tool>` updates the binary the shell runs after `nvm install`.
See the "npm globals — update loop gotcha" section. [SNAP guide](../../../machine/snap.md)
