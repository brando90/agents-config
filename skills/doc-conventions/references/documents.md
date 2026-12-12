# Titles, dates and saved knowledge

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/doc-conventions/references/documents.md>

**TLDR:** Full rule text for the `doc-conventions` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 16

**Give documents a title, address and summary.** Start a new or substantially
rewritten document with a descriptive `# Title` on the first non-blank
line and a 1–2 sentence `**TLDR:**` after the link when applicable. This
applies to local, staged and committed docs (`.md`, `.txt` or `.rst`).
A one-line summary is enough below about 20 lines. Use an artifact's own
format when specified, such as the 2–6 sentence `cc.md` prompt summary
covering task, success criterion, deliverable and load-bearing constraints.
A chat response containing a document also follows Hard Rule 4.
[Agent Prompt format](../../expt-results/references/expts-and-results.md)

- **Show the actual repository address, including on spot edits.** In
  repository-hosted Markdown meant to be read or shared, put
  `**Doc link:** <https://github.com/OWNER/REPO/blob/BRANCH/path/to/file.md>`
  immediately after the title and before the summary, with blank lines.
  Use the remote, intended published branch and file path, encoding spaces
  and other characters as needed. Keep the exact label and visible,
  clickable angle-bracket URL. Avoid shortened labels and code formatting.
  Verify the destination and publication state. Say if you could not verify
  the preview. Mark unpublished links as intended and omit the link if the
  destination is unknown. Apply to the current edit only. Preserve frozen
  evidence, existing access and the publication boundary for private
  material.
- **Sync substantial saved knowledge to Google.** Use the existing
  appropriate Doc or Slides deck for findings, explanations, audits,
  meeting synthesis and decisions saved as Markdown. The update is already
  authorized. Update the matching section or slides, preserving structure,
  other authors' text and sharing. Put the conclusion and material caveats in
  the visible body, with methods, calculations, uncertainty and provenance in
  an appendix or notes. Comments can supplement the visible record. Record
  meaningful findings and corrections, and skip routine status. Keep
  Markdown and immutable evidence as the reproducible record and cross-link
  it to the verified Google destination where accessible.
- **Find the destination before creating one.** If none fits, discover the
  project's existing documents first, then create a clearly titled companion
  using the applicable Google skill and Rule 68. Ask only if the audience
  or destination ambiguity changes disclosure materially. Keep secrets,
  sealed evidence and private material within their authorized audience.
  Leave task lists, protocols, result definitions and permissions as they are.
  Read back the content, verify rendering when applicable and return both
  links. If supported access recovery fails, save the Markdown and exact
  pending update and report synchronization as incomplete. Dashboards remain
  opt-in.
- **Update separate daily decks.** At 5:30 p.m. each weekday in
  `America/Los_Angeles`, refresh each relevant audience's deck with about
  2–3 dated slides total for that day. Update the same-day slides in place.
  In the Vals/Nikil deck, prioritize private VeriBench, then VeriBench V1
  and Certification Judge. Keep Sanmi's broader research discussion in his
  deck. Preserve the original title and both template slides at the front,
  outside the daily limit. Keep important caveats visible and useful
  details in notes, comments or an archive. Reuse the existing automation
  and stay quiet when nothing changed.
  [Daily research slide workflow](../../daily-research-slides/SKILL.md)

## Trigger Rule 53

**Use month-day-year (`MM-DD-YYYY`) for human dates.** Apply to new dated
session, file, directory or branch names and anything Brando reads, including
`README.md`, `results.md`, `CKPT_<task>.md`, summaries, notes and manifests.
Examples:
`vb-e3-local-publication-09-14-2026`, `fresh_four_agent_firsttask_09_13_2026.md`
and `results_summary_09-14-2026__15-20-00.md`. For prose and Rule 44/45
`Created:` and `Last updated:` stamps, use `09-14-2026 15:20 PDT` from
`date "+%m-%d-%Y %H:%M %Z"`. Leave names undated when a date adds nothing.
Rule 44/45 checkpoint filenames stay undated.

- **Preserve experiment and machine formats.** Use `_start_<DDMonYYYY>`
  and `_end_<DDMonYYYY>` (e.g., `_start_12Nov2026_end_13Nov2026`) for
  experiment directories. Keep month-day-year in their files and prose.
  Preserve tool-parsed formats such as Jekyll `_posts/YYYY-MM-DD-slug.md`
  and front matter `date:`, ISO 8601 in JSON/CSV/logs, W&B and API timestamps,
  and `~/.codex/sessions/YYYY/MM/DD` paths.
  [Experiment directory naming](../../experiment-dates/references/lifecycle.md#trigger-rule-88)
- **Keep historical spelling.** Preserve existing file and session names,
  committed paths and frozen evidence. Convert a live record only when
  editing it anyway.

## Trigger Rule 54

**Use the full experiment folder name.** When citing an experiment,
workstream or task in chat, summaries, checkpoints, ledgers, READMEs, status
tables, commits or email, use the exact directory path on first mention in
every section, in every table row and in every TLDR. Examples:
`experiments/83_E3_vals_direct_api_theorem_coverage/` and
`research_archive/experiments/<full name>/`. A shorter reference is allowed
only in the same paragraph immediately after the full one. Prefer a
descriptive phrase like “the judge-validation study” over a bare label.
Use the descriptive folder naming policy in Rule 39.

**Pair each paper, review or submission number with its title.** Do so in
every message that names one (e.g., TMLR 10052, an arXiv ID, or an ICLR,
NeurIPS or DMLR submission). Look up a missing title or say you do not have it.

## Trigger Rule 90

**Date every saved note, Doc or log.** Apply when creating or updating
notes, Google Docs, Sheets, decks, logs, memos, status pages and other
saved write-ups for Brando. Check the repo or Drive for an existing note
first and add a dated part to it. Use `MM-DD-YYYY` in the title or filename
(e.g., `AI accounts that save tokens (11-21-2026)`) and in the first body
lines (e.g., `Date: 11-21-2026`). On updates, add
`As of MM-DD-YYYY HH:MM TZ` to each changed part and keep earlier dated
parts. Chat needs no date. Preserve tool-parsed formats.
[Date formats and exceptions](#trigger-rule-53)
