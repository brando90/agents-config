---
name: google-workspace
description: Use when creating, copying or sharing a Google file, adding a calendar event, or saving a file for Brando on Drive.
---

# Share, invite and save on Google

**When you create or copy a Google Doc, Sheet, Slides deck or Drive file for Brando or
his collaborators,** set "Anyone with the link" to Viewer, or Editor when readers fill
it in (a rating or sign-up sheet, a shared draft). State the access in your reply. If
the connector cannot set it, use the signed-in browser's Share dialog
([Rule 68](references/google.md#trigger-rule-68)).
- Files in your Agent Sync Drive folder inherit the parent folder's access, advisor
  feedback included.
- Keep restricted any file that contains or collects credentials, sealed or private
  evaluation data, private references or personal records. Exception: each per-rater
  rating sheet may be link-editable, with its link sent only to that rater.

**When you create, copy or move an event onto his Google Calendar,** add the guest
addresses in your `google-workspace` settings and no one else; notify no one unless he
asks. Add them to earlier events you created if they are missing. Read the event back
and verify the guests before reporting it on the calendar
([Rule 94](references/google.md#trigger-rule-94)).

**When you save or receive a file for Brando** (screenshots, figures, plots, advisor or
reviewer feedback, result write-ups, slides, PDFs, notes)
([Rule 95](references/google.md#trigger-rule-95)):
1. Put it in the project's folder in the Agent Sync folder in your `google-workspace`
   settings; create the project folder if missing. Name it `YYYY-MM-DD_<source>_<what>.<ext>`. Write dates in
   prose as `MM-DD-YYYY` ([Rule 53](../doc-conventions/references/documents.md#trigger-rule-53)).
2. Append `MM-DD-YYYY | agent | what | <Drive link>` to your side's `log.md` in the state
   repo in your `shared-state` settings. Update `STATE.md` only if active work changes. Keep files and
   [project facts in `SYNC.md`](../shared-state/references/agent-sync-workflow.md) out of that repo.
3. Keep required project files in Git. Rules
   [28](../attachment-intake/references/attachments.md#trigger-rule-28),
   [35](../paper-build/references/paper-build.md#trigger-rule-35),
   [39](../expt-folders/references/experiment-folders.md#trigger-rule-39) and
   [40](../slides-commit/references/slides.md#trigger-rule-40) still govern experiment
   tables, paper-source PDFs and repo `assets/`; Drive holds a copy.

**Before reporting a file missing,** search the project folder, its parent, then
`log.md` and `STATE.md` on your side and the other side.

## Rules of engagement

**Authorized:** link sharing at creation, his addresses on calendar events and Drive
saves with a logged link.
**Ask only when:** no rule here asks; extra guests or guest notices need his request.
**Ends when:** the access is stated, the event is read back with guests verified, or
the Drive link is logged.

**Rule aliases:** [Trigger Rule 68](references/google.md#trigger-rule-68), [Trigger Rule 94](references/google.md#trigger-rule-94), [Trigger Rule 95](references/google.md#trigger-rule-95)
