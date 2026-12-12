---
name: meeting-notes
description: Use when Brando shares a meeting transcript or Fathom link, or asks for meeting notes or action items.
---

# Keep the transcript verbatim, then summarize

**When Brando shares a Fathom link or call ID, or asks to retrieve or file AI-notetaker
notes,** pull the records in this order:
1. `get_recording_by_url` (or `get_recording_by_call_id` for a bare ID), the full
   transcript with `get_meeting_transcript` plus the URL for timestamp links, then
   `get_meeting_summary`, then action items from `list_meetings` with `include_action_items`.
2. File them in the requested folder, else the project's existing meeting-notes home:
   `transcription.md`, `summary.md`, `action_items.md` and a `<folder>.md` page with the
   share link, recording ID, Fathom title and date, retrieval date, model and tools. Use
   the template in your `meeting-notes` settings.
3. Copy each tool output byte-for-byte with a script; a client session log may be the
   source (Claude Code: `~/.claude/projects/<project>/<session>.jsonl`). Above the
   `BEGIN`/`END VERBATIM FATHOM OUTPUT` markers add only a title, doc link, TLDR and
   provenance. Record each body's SHA-256 and compare the block with the source before
   committing. Keep Fathom's speaker labels, speech-recognition spelling and date as
   returned. Put issues such as an unlabeled speaker or a date mismatch outside the
   verbatim block. Report missing or failed pieces; never reconstruct, retype, tidy or
   summarize the outputs. Commit transcripts only to private repositories.
4. Name the folder by the verified local date: bracket `list_meetings` with
   `created_after` and `created_before`. Fathom may list a UTC date (a 5:23 PM PDT call
   on 10-05 appears as 2026-10-06).
5. For a whiteboard or slide photo, write sibling Markdown with the literal reading first,
   then the meaning the transcript supports
   ([Rule 28](../attachment-intake/references/attachments.md#trigger-rule-28)).

## Rules of engagement

**Authorized:** retrieving the Fathom records and filing the notes you were asked for.
**Ask only when:** the rules name no case; report missing or failed pieces instead.
**Ends when:** every body's SHA-256 matches its source and the files are committed to a
private repository.

**Rule aliases:** [Trigger Rule 66](references/meetings.md#trigger-rule-66)
