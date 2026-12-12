# Pins and Projects

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/claude-app-session-sync/references/pins-and-projects.md>

**TLDR:** Full rule text for the `claude-app-session-sync` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 73

**Pin sessions only while they run work Brando cares about or need his input.**

_Trigger: pinning, unpinning, renaming, finishing, handing off or resuming a pinnable
session, or a coordinator check-in._

- **Title each pin with the last-active date and one status.** Use `MM-DD-YYYY`
  (Rule 53), `[RUNNING]`, `[NEEDS YOU]` or `[DONE]`, then the project and deliverable.
  Example: `10-20-2026 [RUNNING] free-CC: private authoring plan`. Update the date
  when useful work resumes on a new day. Keep `[RUNNING]` for live remote work and
  `[NEEDS YOU]` for a required decision, even while chat is idle.
- **Set final status and unpin in the same turn** when the session finishes, hands
  off or stops with nothing running on its behalf. Coordinators also unpin sessions
  idle for more than a day with nothing running for them. Keep Projects pinned
  under Rule 86.
- **Use supported client controls.** In Claude desktop use `ccd_sidebar`
  `set_pinned` false. `mark_completed` clears a needs-input or failed dot without
  archiving. Use Codex's own controls in Codex and report unavailable tools.
  Name scheduled-task runs for Brando because routine runs cannot be pinned.
  For out-of-reach Remote Control rows on other machines or cloud sessions, list exact
  titles on Brando's to-do so he can unpin them.
- **Explain markers when needed.** Blue dot means unread, yellow dot means input
  needed, and a triangle means the last turn failed.

## Trigger Rule 86

**Keep every Project in every Claude account pinned.**

_Trigger: starting a Claude desktop or claude.ai session, creating, renaming, moving
or looking up a Project, Brando switching to another Claude account, or a report of
missing Projects or sessions in the left sidebar._

1. **Compare the Projects list and Pinned in each account.** Use the app's own
   pin control the same turn. The desktop app blocks computer use, so use Claude in
   Chrome on https://claude.ai/projects where available. Scroll until every row loads.
   Open each row's `...` menu and choose `Pin`. An already pinned row starts
   with `Unpin`. Ignore the hidden `Unpin project` button on every row, which can
   bump the timestamp of an unpinned Project without pinning it.
2. **Verify what renders.** The sidebar displays 20 pinned Projects before
   `Show N more`. Expand it and compare the rendered names with the full list. If a
   pinned Project is missing, select `Unpin`, then `Pin` and verify it appears
   without dropping another. Skip the two starter `How to use Claude` Projects.
   Rule 73 unpins finished sessions only.
3. **Check the correct profile.** The verified mappings (11-04-2026) are Chrome
   `Default` for `brandojazz@gmail.com`, `Profile 4` for `brando9@stanford.edu`
   and `Profile 7` for `brando@vals.ai`. Only `Default` had Claude in Chrome
   connected. Pinning in another profile requires that profile's connected extension.
   Leave Chrome's `Allow JavaScript from Apple Events` disabled. Claude.ai has no
   account-menu organization switcher. The personal account's `Stanford`
   organization is a prepaid Console organization without Projects.
4. **Sync terminal sessions for all profiles.** Dry run first:
   `python3 ~/agents-config/skills/claude-app-session-sync/sync_claude_app_sessions.py --all-accounts`.
   Then run with `--apply`, quit with Cmd+Q and reopen.
5. **Report "pinned N of M" per account.** If a control is unavailable, give Brando the
   exact unpinned Projects. Do this on the trigger without waiting for a separate request.
