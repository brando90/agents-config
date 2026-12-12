---
name: doc-conventions
description: Use when writing a note, document, deck or log, giving a date, or naming an experiment or paper in prose.
---

# Title, date and name every document

1. **When you start or substantially rewrite a document** (`.md`, `.txt` or
   `.rst`, local, staged or committed), put a descriptive `# Title` on the first
   non-blank line and a 1-2 sentence `**TLDR:**` after the link when there is
   one (one line below about 20 lines). An artifact's own format wins, such as
   the `cc.md` prompt summary. A chat response containing a document also
   follows [Hard Rule 4](../reply-format/references/reply-format.md#hard-rule-4).
2. **When you create or edit repository-hosted Markdown meant to be read or
   shared,** even for a spot edit, put
   `**Doc link:** <https://github.com/OWNER/REPO/blob/BRANCH/path/to/file.md>`
   right after the title and before the summary, with blank lines: the remote,
   the intended published branch and the real file path, the exact label and a
   visible, clickable angle-bracket URL, not code-formatted. Verify the
   destination and publication state, say if you could not verify the preview,
   mark unpublished links as intended and omit the link if the destination is
   unknown. Apply it to the current edit only, leaving frozen evidence, existing
   access and the publication boundary for private material alone.
3. **When you create or update a saved note, Doc, Sheet, deck, log, memo or
   status page for Brando,** check the repo or Drive for an existing note first
   and add a dated part to it. Put `MM-DD-YYYY` in the title or filename
   (e.g., `AI accounts that save tokens (11-21-2026)`) and in the first body
   lines (e.g., `Date: 11-21-2026`); on updates add
   `As of MM-DD-YYYY HH:MM TZ` to each changed part and keep earlier dated
   parts. Chat needs no date.
4. **When you write a date a person reads,** use `MM-DD-YYYY`, including new
   dated session, file, directory and branch names, `README.md`, `results.md`,
   `CKPT_<task>.md`, summaries, notes and manifests. In prose and in checkpoint
   (Rule [44](../worker-recovery/references/limits-and-recovery.md#trigger-rule-44)/[45](../worker-board/references/master-checkpoint.md#trigger-rule-45))
   `Created:` and `Last updated:` stamps write `09-14-2026 15:20 PDT` from
   `date "+%m-%d-%Y %H:%M %Z"`. Leave names undated when a date adds nothing;
   checkpoint filenames stay undated. Experiment directories keep
   `_start_<DDMonYYYY>`/`_end_<DDMonYYYY>`
   ([naming](../experiment-dates/references/lifecycle.md#trigger-rule-88)), and
   tool-parsed formats, existing names, committed paths and frozen evidence keep
   their spelling ([the exceptions](references/documents.md#trigger-rule-53)).
5. **When you cite an experiment, workstream or task** in chat, summaries,
   checkpoints, ledgers, READMEs, status tables, commits or email, write its
   exact directory path (e.g., `experiments/83_E3_vals_direct_api_theorem_coverage/`)
   on first mention in every section, table row and TLDR; a shorter label may
   follow only in the same paragraph. Prefer a descriptive phrase like "the
   judge-validation study" to a bare label, and name folders per
   [Rule 39](../expt-folders/references/experiment-folders.md#trigger-rule-39).
6. **When a message names a paper, review or submission number** (TMLR, arXiv,
   ICLR, NeurIPS or DMLR), pair it with its title; look up a missing title or
   say you do not have it.
7. **When you save findings, explanations, audits, meeting synthesis or
   decisions as Markdown,** also update the matching section of the existing
   Google Doc or Slides deck (structure, other authors' text and sharing
   intact): conclusion and material caveats in the visible body, methods,
   calculations, uncertainty and provenance in an appendix or notes. Skip
   routine status. The Markdown and immutable evidence stay the record,
   cross-linked to the verified Google destination. If no document fits, find
   the project's existing ones first, then create a titled companion with the
   Google skill and [Rule 68](../google-workspace/references/google.md#trigger-rule-68).
8. **At the daily-deck time in your `doc-conventions` settings,** load the
   `daily-research-slides` skill.

## Rules of engagement

**Authorized:** the Google updates in steps 7 and 8.
**Ask only when:** audience or destination ambiguity changes disclosure
materially. Keep secrets, sealed evidence and private material within their
authorized audience; leave task lists, protocols, result definitions and
permissions as they are.
**Ends when:** you have read back the Google content, verified rendering when
applicable and returned both links. If supported access recovery fails, save
the Markdown and the exact pending update and report synchronization as
incomplete.

**Rule aliases:** [Trigger Rule 16](references/documents.md#trigger-rule-16), [Trigger Rule 53](references/documents.md#trigger-rule-53), [Trigger Rule 54](references/documents.md#trigger-rule-54), [Trigger Rule 90](references/documents.md#trigger-rule-90)
