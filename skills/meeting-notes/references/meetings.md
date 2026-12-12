# Meeting notes

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/meeting-notes/references/meetings.md>

**TLDR:** Full rule text for the `meeting-notes` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 66

**Save verbatim AI meeting notes, transcript first.** Apply to Fathom links,
call IDs and requests to retrieve or file AI-notetaker notes.

1. **Pull the source records in order.** Use `get_recording_by_url` or
   `get_recording_by_call_id` for a bare ID. Pull the full transcript with
   `get_meeting_transcript` and the URL for timestamp links. Then get the
   summary with `get_meeting_summary` and action items from
   `list_meetings` with `include_action_items`.
2. **File in the requested folder.** Otherwise use the project's existing
   meeting-notes home. Write `transcription.md`, `summary.md`,
   `action_items.md` and a `<folder>.md` page with the share link,
   recording ID, Fathom title and date, retrieval date, model and tools.
   Use the rl-4-code-verification template `experiments/meetings/oct_7_2026/`.
3. **Copy tool outputs byte-for-byte using a script.** A client session log
   can be the source (Claude Code: `~/.claude/projects/<project>/<session>.jsonl`).
   Add only a title, doc link, TLDR and provenance above the
   `BEGIN`/`END VERBATIM FATHOM OUTPUT` markers. Record each body's SHA-256
   and compare the block against the source before committing. Keep Fathom's
   speaker labels, speech-recognition spelling and date as returned. Note
   issues such as an unlabeled speaker or a date mismatch outside the
   verbatim block. Report missing or failed pieces and never reconstruct,
   retype, tidy or summarize the outputs. Commit transcripts only to
   private repositories.
4. **Name the folder by the verified local date.** Bracket `list_meetings`
   with `created_after` and `created_before` to confirm it. Fathom may
   list a UTC date, as when a 5:23 PM PDT call on 10-05 appears as 2026-10-06.
5. **Describe meeting images in sibling Markdown.** For a whiteboard or
   slide photo, write the literal reading first, then the meaning supported
   by the transcript (Rule 28).
