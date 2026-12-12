# Google files, events and Drive

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/google-workspace/references/google.md>

**TLDR:** Full rule text for the `google-workspace` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 68

**Share eligible Google files by link at creation.** When creating or
copying a Google Doc, Sheet, Slides deck or Drive file for Brando or his
collaborators, set “Anyone with the link” to Viewer by default. Use Editor
when readers fill it in, such as a rating or sign-up sheet or shared
draft. State the access in the reply. If the connector cannot set it,
use the signed-in browser's Share dialog.

**For files in Agent Sync (human-readable),** inherit the parent folder’s
access under [Rule 95](#trigger-rule-95), including for advisor feedback.

**Restrict sensitive files.** Keep files containing or collecting
credentials, sealed or private evaluation data, private references or
personal records restricted. Each per-rater rating sheet may be link-editable
under Brando's exception, with its link sent only to that rater.

## Trigger Rule 94

**Add Brando's addresses to calendar events.** Whenever creating, copying
or moving an event onto his Google Calendar, add at least
`brandojazz@gmail.com` and also `brando.science@gmail.com`,
`brando@vals.ai` and `brando9@stanford.edu`. Add no other guests and
notify no one unless he asks. Add his addresses to earlier events you
created if missing. Read the event back and verify guests before
reporting it on the calendar.

## Trigger Rule 95

**Save files for Brando in Google Drive.** Log the link in `brando90/agent-sync`.

- **When saving or receiving a file for Brando**, put screenshots, figures, plots,
  advisor or reviewer feedback, result write-ups, slides, PDFs and notes in the
  project’s folder under [Agent Sync (human-readable)](https://drive.google.com/drive/folders/1ixidxjqOkpc2bT53rRk-DP-kBwbZMoL6).
  Create it if missing ([example](https://drive.google.com/drive/folders/1QKHpBRLFOaYIw5IHwv2yAqZaHvBq-moG)).
  Inherit parent access, including for feedback.
  Name files `YYYY-MM-DD_<source>_<what>.<ext>`. Use `MM-DD-YYYY` in prose (Rule 53).
- **Log the link.** Append `MM-DD-YYYY | agent | what | <Drive link>` to your
  side’s `log.md` in `brando90/agent-sync`. Update `STATE.md` only if active work
  changes. Keep files out of that repo and [project facts in `SYNC.md`](../../shared-state/references/agent-sync-workflow.md).
- **Before reporting a file missing**, search the project folder, its parent,
  then `log.md` and `STATE.md` on your side and the other side.
- **Keep required project files in Git.** Rules 28, 35, 39 and 40 still govern
  experiment tables, paper-source PDFs and repo `assets/`. Drive holds a copy.
