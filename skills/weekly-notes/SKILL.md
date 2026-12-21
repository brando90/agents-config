---
name: weekly-notes
description: Use when a new day starts, Brando pastes tasks or asks for a plan, or asks for his weekly update.
---

# Read the weekly notes, then file the update

**At the start of a new day of work, or when Brando pastes a task list, asks what to do
next or names T1/T2/T3-style tasks,** read his weekly notes before planning. The newest
dated `## <Month> <day> <year>` section is today's list.
1. Pick the document: the pasted "Self ref" link wins, else the one your `weekly-notes`
   settings assign to the project. Find the links in the links file in your settings or
   the machine's agent memory. Keep the anyone-with-the-link-can-comment Stanford link
   out of this public repo.
2. Fetch it with the Drive connector's `read_file_content` and the document ID. Compare
   the current section with the pasted list and older sections. Flag renamed,
   reprioritized (e.g. `(priority 9.5/10)`), superseded and already-completed tasks;
   check the repo for completion. Cite each task label and complete experiment folder
   ([Rule 54](../doc-conventions/references/documents.md#trigger-rule-54)). If the
   connector is unavailable, use the pasted text and say the Doc was not read.
3. Edit only on request, by inserting or appending task-list entries. Never delete,
   rewrite or duplicate his lines. Otherwise report in chat and in the repo's dated
   status file ([Rule 16](../doc-conventions/references/documents.md#trigger-rule-16)).

**When Brando explicitly asks for a weekly update** ("give me my weekly update", "draft
the Monday update", "fill in my update to the team"), file it; ordinary status replies
keep their usual format:
1. Make one newest-first folder, `experiments/weekly_update/<key>_<MM-DD-YYYY>_<slug>/`
   with `key = 99999999 - YYYYMMDD`, holding the post and every image, table render and
   script it uses. Run `python3 experiments/weekly_update/new_update.py --date MM-DD-YYYY`
   and verify keys with `--check`. Copy the script into other projects that start weekly
   updates. Keep existing folder names stable
   ([VeriBench locations](references/weekly.md#trigger-rule-64)).
2. Part 1 is the copy-ready Slack post: start `Update <Mon D, YYYY>:`; one numbered item
   per project (the defaults in your settings unless he names another audience), each with
   the hypothesis being de-risked, result and decisive numbers in plain sub-bullets, no
   tables, in the [compact-results format](../verdict-evidence/references/statistics-reporting.md). End
   with `TLDR:` (one clause per project), then `full update: <GitHub URL of the file>` as
   the last line. Repeat the first update's "Hi team" and three-project recap only if the
   audience changes.
3. Part 2 is his appendix: the long version of each item, answers to his questions, the
   provenance sheet and statistical details. Trace every number to its full experiment
   folder, judge and scope ([Hard Rule 11](../verdict-evidence/references/verdicts.md#hard-rule-11)).
   Keep sealed values sealed and expand acronyms
   ([Hard Rule 10](../reader-clarity/references/reader-clarity.md#hard-rule-10)).
4. Commit and push the folder ([Rule 8](../repo-publish/references/publish-to-main.md#trigger-rule-8)),
   mirror knowledge into the relevant Google document or deck, and keep his task-list text.
   The repo folder is canonical. Lead the answer body with the copy-ready weekly status sentence
   ([Hard Rule 4](../reply-format/references/reply-format.md#hard-rule-4)), the clickable
   folder path and all of Part 1.

## Rules of engagement

**Authorized:** reading his notes; filing, pushing and mirroring a requested update.
**Ask only when:** the rules name no case; his Doc changes only on his request.
**Ends when:** the folder is pushed and the reply carries its path and all of Part 1.

**Rule aliases:** [Trigger Rule 56](references/weekly.md#trigger-rule-56), [Trigger Rule 64](references/weekly.md#trigger-rule-64)
