# Weekly notes and updates

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/weekly-notes/references/weekly.md>

**TLDR:** Full rule text for the `weekly-notes` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 56

**Check Brando's weekly notes before planning.** Do this at the start
of a new day of work or when Brando pastes a task list, asks what to do
next or names T1/T2/T3-style tasks. Use the newest dated
`## <Month> <day> <year>` section as today's list.

1. **Pick the source by project.** The pasted “Self ref” link wins. Use
   “Vals AI Brando's Weekly Updates” for VeriBench, Vals and Valkyrie work.
   Use “Brando Weekly Update STAIR lab Sanmi” for Stanford PhD, STAIR-lab,
   thesis and qualification work. Look up both links and sharing in
   `~/keys/brando_task_docs.md` (DFS-shared on SNAP, local on the Macs) or
   the machine's agent memory. Keep the anyone-with-the-link-can-comment
   Stanford link out of this public file.
   [Vals weekly notes](https://docs.google.com/document/d/1xkEn8vW800jBucuJANuXD8ph-sMQMofwNZw_nJzjJls/edit)
2. **Fetch and compare.** Use the Drive connector's `read_file_content`
   with the document ID. Compare the current section with the pasted list
   and older sections. Flag renamed, reprioritized (e.g., `(priority 9.5/10)`),
   superseded and already-completed tasks. Check the repo for completion.
   Cite each task label and complete experiment folder (Rule 54). If the
   connector is unavailable, use the pasted text and say the Doc was not read.
3. **Edit only on request.** Insert or append task-list entries when Brando
   asks. Never delete, rewrite or duplicate his lines. Otherwise report in
   chat and in the repo's dated status file. Knowledge summaries follow
   [Rule 16](../../doc-conventions/references/documents.md#trigger-rule-16).

## Trigger Rule 64

**File and publish explicitly requested weekly updates.** Apply to requests such as
“give me my weekly update”, “draft the Monday update” or “fill in my update to the
team”. Ordinary status replies follow their usual format.

1. **Create one newest-first folder per update.** Put the post and every image, table
   render and script it uses in `experiments/weekly_update/<key>_<MM-DD-YYYY>_<slug>/`,
   with `key = 99999999 - YYYYMMDD` (for example
   `79738998_10-01-2026_vals_team_update/`). Use
   `python3 experiments/weekly_update/new_update.py --date MM-DD-YYYY` and verify keys
   with `--check`. Copy the script into other projects when they start weekly updates.
   Keep existing folder names stable. For VeriBench see the
   [local folder](file:///Users/brandomiranda/veribench/experiments/weekly_update/),
   [GitHub folder](https://github.com/brando90/veribench/tree/main/experiments/weekly_update)
   and [content rules](https://github.com/brando90/veribench/blob/main/experiments/weekly_update/README.md).
2. **Part 1 is the copy-ready Slack post.** Start with `Update <Mon D, YYYY>:`.
   Use one numbered item per project. For the Vals team, default to public VeriBench
   (vbv1), private VeriBench (vbv2) and Scalable-Cert-Judge unless Brando names another
   audience. State the hypothesis being de-risked, result and decisive numbers. Use
   plain sub-bullets, no tables, and the [compact-results format](../../verdict-evidence/references/statistics-reporting.md#compact-results-entry)
   of 1–2 sentences and verified `.md` and `gdoc` links per result. End with
   `TLDR:` (one clause per project), then `full update: <GitHub URL of the file>`
   as the last line. Repeat the first update's “Hi team” and three-project recap only
   if the audience changes.
3. **Part 2 is Brando's appendix.** Give the long version of each item, answers to
   his questions, and the provenance sheet. Put statistical details here and in
   linked reports. Trace every number to the full experiment folder, judge and
   scope (Rule 54, Hard Rule 11). Keep sealed values sealed and expand acronyms for
   the audience (Hard Rule 10).
4. **Publish and return both forms.** Commit and push the folder (Rule 8). Mirror
   knowledge into the relevant Google document or deck under
   [Rule 16](../../doc-conventions/references/documents.md#trigger-rule-16) and preserve Brando's task-list text under
   Rule 56. The repo folder is canonical. Lead the answer body with Hard Rule 4's copy-ready
   weekly status sentence, include the clickable folder path and paste all of Part 1.
