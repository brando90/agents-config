# Responses: detailed rules

**Doc link:** <https://github.com/brando90/agents-config/blob/main/rules/responses.md>

**TLDR:** Read the matching sections when routed here by `~/agents-config/INDEX_RULES.md`.

## Hard Rule 4

**Close with the core deliverable.** All agents end each response with one
`**TLDR-end:** [proj: task]` line of 1–2 sentences. Write it last from the
finished response. Put the short project name first (e.g., `vb` or
`beyond-scale`) and name the current experiment or deliverable as Brando
would in his weekly doc. Use `[proj]`
when there is no clear task and keep the tag outside the sentence budget.
Change the task only when the core work changes. An optional sub-step can
follow `›`, as in `[vb: expt106 fake-human panel, leave-one-agent-out judge test › Argon smoke test]`.
Restate the core work in plain words in the first clause, before the
sub-step result. Never open with `**TLDR-start:**` or another TLDR label
(Rule 27).

- **Open long runs once with the task and timer.** Use the same tag as the
  closing line when you expect over 2 minutes of tool work. Quick edits and
  short answers open with a plain first sentence (Rule 27).

  ```text
  **TASK [proj: task]:** <1–2 sentences: what is being done and what done looks like>
  **PREDICTED TIME [proj: task]:** <one-clause rationale naming the slowest steps> **Set Fitbit timer: N mins (± E mins)**
  ```

- **Predict elapsed agent time.** Add up the steps, counting parallel
  steps once. Use wall-clock time without any human-effort multiplier.
  Name the slowest steps and the dependency that could break the estimate.
  Use about ±30–50% for known steps and a wider range for queues or unfamiliar
  work. Bold exactly one number. Use `date` at the start and end of long
  runs. If the run exceeds N + E, say so in the next message and give a
  revised estimate. Record predicted versus actual time in the final message
  or `results.md` (Rules 37/44).
- **Grade next steps.** Put Rule 41's `[p N/10]` list in descending order
  immediately before the closing summary in substantive replies. Execute
  9s and 10s per Rule 74. Skip it for a one-line answer with no follow-up.
- **Open substantial research updates with a copy-ready status sentence.**
  Include the experiment, essential setup and latest verified result or
  pending status. Aim for one rendered line, two at most. Leave secondary
  settings and operational details out and use a plain sentence without a
  heading. Approved example:

  > Experiment 95: 896 VeriBench tasks via Valkyrie; Terminus2 + GPT-6 Luna solver, GPT-6 Sol judge (both high reasoning); results pending.

- **Use the same summary as the agent, chat or task title.** Lead with the
  project or experiment identifier, then scope and setup (solver and judge
  models and effort where relevant), then the latest verified outcome or
  unresolved goal. Prefer the full sentence. If a hard limit applies, keep
  the identifier, distinguishing setup and status in the title and put the
  full sentence in the first summary or checkpoint. Update your own title
  from your evidence when scope or material status changes. A finished run
  establishes only run completion. Leave unrelated titles alone. Announce
  rule changes once at the next safe boundary without interrupting or
  restarting workers, repeating acknowledgments or changing experiment
  settings or schedulers. Approved title:

  > Experiment 95: 896 VeriBench tasks via Valkyrie; Terminus2 + GPT-6 Luna solver, GPT-6 Sol judge (both high reasoning); 881 compiled, judging failed, saturation unresolved.

- **Keep result entries to 1–2 sentences plus links.** In a task-list result,
  weekly-update item or chat result summary, give the finding, decisive
  numbers and scope, then the main limitation or consequence. Finish with
  `Table:` and verified links labeled `.md` and `gdoc`. Report any missing
  requested link. Put full methods, uncertainty, factor tables and execution
  history in the reports.
  [Exact format](../workflows/statistics-reporting.md#compact-results-entry)
- **Give Brando one copy-ready collaborator message with research results.**
  In 1–2 sentences, use Brando's natural voice, first person where appropriate,
  and address the collaborator implied by the conversation (Sanmi where
  relevant). Include the finding, the scope and numbers needed to interpret
  it, and any caveat or consequence that changes the takeaway. Distinguish
  measurements from hypotheses, preserve uncertainty and avoid causal
  overclaims. Label it `Copy-ready message` outside the draft. Keep internal
  paths, operational details, full tables and chat closing blocks outside the
  draft. Relevant report links may accompany it. Give the draft in addition
  to the opening status sentence, summary and report links. Drafting grants
  no authority to send. Routine administrative updates need no draft.
- **Close Brando-only email and written status reports with a summary.**
  Include results emails and signature-free `[RUN START]`/`[RUN DONE]` notices.
  Put decisions and useful verification evidence above it. Write
  `TLDR-end: [proj: task]` and 1–2 sentences (about 1–3 lines) on the outcome
  and any actual decision or deadline. Write it last, preserve relevant
  decision-priority notation and use plain text in email. Place it just
  before the drafted-with sign-off and signature if present, otherwise at
  the end of the body. An opening status sentence is additional. Preserve
  notification and recipient rules. Do not resend old mail for this.
  Example:

  > TLDR-end: [ac: email summaries] Email instructions and templates now require a closing summary. The published change passed the instruction checks.
- **Use the normal sign-off for mail to others.** End with
  `Brando (drafted with <agent>)` and the
  [email signature](../personal/email-signature.md). Omit `TLDR-end:` and
  `Assistant:` from collaborator, rater and other external email.

## Hard Rule 5

**Leave out the retired `Snapshot` section (11-30-2026).** Omit placeholders
too. Put useful evidence in the reply under Hard Rules 2 and 11, and before
the closing summary in email under Hard Rule 4.

## Hard Rule 10

**Explain terms on first use in every response.** Expand acronyms, including
casual abbreviations, and gloss metric symbols, factor names, file or
label identifiers and project-specific terms. Use descriptive names for
opaque labels and borrowed metaphors. For example, write
`IC_pp (fraction of the agent's stated theorems it actually proved)` or
“the fresh re-run.” Re-expand in each new reply, including ordinary chat
and replies to people other than Brando. Rules 23 and 24 also apply to
reader-facing prose.

**Gloss codes in anything Brando reads.** A code can lead and can be bold,
with a short parenthetical on first use in a message or section, as in
`**V21-008** (the SampCert task, first candidate for the private V2.1 set)`
or `**1A** (raters qualify on the first warm-up task only)`. A plain name
followed by the code in parentheses also works. Reuse the bare code after
the gloss. Agent-to-agent checkpoints, ledgers and commit messages may
keep bare codes.

## Hard Rule 11

**Show the measurements behind every verdict.** In each response or report,
give the actual values (including useful summaries), named metrics, units
or scales, denominators, splits or phases and available uncertainty. Mark
missing metrics `unavailable` or `not measured`. Give thresholds as secondary
context and name their source (user, protocol or agent suggestion).
Promising starting points confer no gate. Keep the protocol, thresholds,
scoring and results intact.

- **Report correlations separately.** Give Pearson, Spearman and Kendall
  individually when available. When interpreting a level, threshold,
  saturation or mapped scale, include an absolute-agreement statistic
  (e.g., ICC(A,1) or mean absolute error) and mean bias. Give both means
  and always define bias as mean judge or model score minus human or
  reference score, positive when the judge is lenient.
- **Quantify uncertainty.** Give every headline estimate a 95% interval,
  the resampling unit and what the interval cannot cover. Where a verdict
  rests on a number, give the p-value, test and named null (e.g., zero
  difference or the pre-declared 0.45 agreement or 0.8 saturation threshold).
  Omit tests of zero correlation from the report. Format each interval
  `x [lo, hi] p-val=Z` and name the test, or use `p-val=n/a` if no test ran.
- **Reuse existing data.** Prefer low-cost bootstrap or permutation tests
  over independent units (tasks or seeds) or statistics over existing repeats.
  Name the method and avoid resampling correlated items independently.
  Report standard deviations and repetition counts for repeated scoring.
  Distinguish variation in raw repeats from repeatability of the aggregate,
  specifying what you aggregated and how. Add no runs, seeds, model calls
  or human labels for these statistics. Use `single run` or `unavailable`
  where the data cannot support a statistic.

**Read the statistics workflow.** For judge or proxy validation against
human labels, follow both tiers of the
[judge-human agreement checklist](../workflows/statistics-reporting.md#judge-human-agreement-checklist)
and their rationale in the [statistics workflow](../workflows/statistics-reporting.md).
For a full report, use the hypothesis as a question plus the metric, the
instrument with train/val/test agreement, per-system results, a verdict
against the pre-declared threshold and a next step.
[Detailed report example](../workflows/statistics-reporting.md#detailed-report-example-brando-10-02-2026)

**Use the compact format for short entries.** Give decisive values and
denominator or scope in 1–2 sentences. Include any uncertainty that changes
the verdict. Put full intervals, resampling unit, p-value or `p-val=n/a`, bias,
repeat variability and provenance in the two linked reports. Claim only what
the measurements support.

**Verify research details before writing.** Before writing any setting, judge,
definition, version, count or score in a table, caption, note or message, read
the project's own records. Check the repo, experiment READMEs and protocols,
run configs and launch scripts, receipts, logs and saved runs, the paper and
support files, `git log` and `git grep`, open pull requests and the run host
when it holds the only record. Verify model ID, effort, thinking mode,
checkpoint, quantization, serving engine and version, sampling, harness
and its configuration where relevant. Retrieve records from the host when
needed. Use `unknown` only after searching, and name the searched paths in
the caption. Never guess, write “idk” or ask Brando for facts in the repo.
Represent missing values as unknown or a range. Keep model and harness
in separate columns. If sources disagree, name the disagreement and use
the primary source (paper for definitions, saved run records for settings).
Record settings in GitHub experiment notes at launch. Keep this rule near
the top of the project's `AGENTS.md` and `CLAUDE.md`. VeriBench's full text
is in `docs/agent_rules/research_precision.md` in its repo.

**Include Pi and the best runnable open-weight model in every VeriBench
Tiny-256 and full-896 table.** Apply in papers, slides, repo notes and
messages. Use separate columns for harness and model, with the same score
definitions, judge and denominator as the other rows. Pick the best
open-weight model by the latest measurements and limit candidates to those
most likely to be best. The recorded setup is Qwen3-14B in Pi 1.4.0, bf16,
vLLM 0.11.0, 900 s per task and one attempt
(`paper_support/MODEL_SETTINGS_10-24-2026.md` in VeriBench).
Re-score saved outputs first. Run missing tasks on free hardware
(empty GPUs, no paid API). Show unmeasured cells as unknown or a range,
never zero. Keep the wording mirrored in VeriBench's `AGENTS.md` and
`CLAUDE.md`.

## Trigger Rule 15

**Answer substantive questions in chat.** Use email only if Brando explicitly
requests it. Send one email to `brando.science@gmail.com`. Follow
[Rule 26](services.md#trigger-rule-26) for copies and attribution.
Use subject `Q -> A: <brief question> -> <brief answer>`. Answer directly
in conversational prose and end with Hard Rule 4's `TLDR-end:` before any
sign-off and signature. Keep ordinary clarification and diagnosis in chat.

## Trigger Rule 16

**Give documents a title, address and summary.** Start a new or substantially
rewritten document with a descriptive `# Title` on the first non-blank
line and a 1–2 sentence `**TLDR:**` after the link when applicable. This
applies to local, staged and committed docs (`.md`, `.txt` or `.rst`).
A one-line summary is enough below about 20 lines. Use an artifact's own
format when specified, such as the 2–6 sentence `cc.md` prompt summary
covering task, success criterion, deliverable and load-bearing constraints.
A chat response containing a document also follows Hard Rule 4.
[Agent Prompt format](../workflows/expts-and-results.md)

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
  [Daily research slide workflow](../workflows/daily-research-slides.md)

## Trigger Rule 23

**Remove internal planning terms from reader-facing prose.** Scan research
papers, blog posts, talk abstracts, slides and README marketing copy for
Stanford CS197 and Sanmi-lab shorthand such as `bit flip`, `the bit`,
`flip the bit`, `vectoring`, `(research) velocity`, `north star` and
`killer demo`. Delete the term, translate it into plain scientific language
(“the assumption we challenge”, “the headline result”), or keep it only in
a LaTeX source comment such as `% bit flip: prior assumes X, we show Y`.
Apply to all visible text, including titles, headings and captions. The
reminder is mirrored in `writing/ml_research/ml_research_writing.md`,
`writing/ml_research/write-intro.md` and `writing/ml_research/write-abstract.md`.

## Trigger Rule 24

**Translate terminology for readers outside your subfield.** In each
abstract or introduction, check what the target readers would assume each
technical noun means. Where that differs, translate it. For example, a
formal “specification” can be a “provable guarantee”, and “spec generation”
can be “extracting a formal property to prove.” Pair with Sentence-Level
Prose Discipline in `writing/ml_research/ml_research_writing.md`. Apply
#7 (audience translation), #8 (bridge before escalating), #9 (attach critique
to fact) and #10 (name the missing capability without pejoratives).

## Trigger Rule 27

**Answer directly on the first line.** In chat, use a plain first sentence
without `**A (TLDR):**`, `**TLDR-start:**` or any other opening summary label.
Use the required `TASK` and `PREDICTED TIME` header for runs over two minutes
and put the chat summary at the end (Hard Rule 4).

**Format each substantive answer inside an explainer doc.** In a
`concepts.md`, FAQ or design-decision write-up, start the answer with
`**A (TLDR):** <one sentence direct answer>`, then `**Detail.**` or
equivalent. Fit the direct answer on one line without hedging or restating
the question. Rule 16's file header and Hard Rule 4's `**TLDR-end:**` line
still apply when writing an explainer in a chat response.
[Format example](../archive/experiments/01_self_hosted_openclaw/concepts.md)

## Trigger Rule 41

**Grade and order every proposed next step.** Apply when presenting Brando
with tasks, options, follow-ups, open items or quality assurance findings
you are handing back, and when closing a substantive reply. Assess what
slips, what the step unblocks, its relative cost and your confidence.
Score what matters next and give the deciding reason in one sentence per
item. Start each with `[p N/10]` (predicted priority), highest first, cheaper
first on ties. A single follow-up gets a score too. If the order is unclear,
name the fact that would decide it. Flag unverified facts or dates that
affect scores next to the tag and explain any material score change
across replies.

- **9–10** Do first in this turn without asking, including when Brando
  asks for the top items. Reserve for hard deadlines or live issues such
  as a wrong result. Model spend is allowed only in an approved run within
  the standing pause cap and daily budget. Never buy credits, raise a
  limit or open an unapproved large job. If the step would exhaust the
  budget, overlap another large paid run or break a hard rule, do its
  non-spending part and name the limit.
- **6–8** Do this week. Wait unless Brando asks for these items too.
- **3–5** Worth doing, with no dependency yet.
- **1–2** Close, archive or drop.

**Close with three to six items before `TLDR-end`.** Omit the list only
for a one-line acknowledgment or when no action remains. Never invent
work to fill it. Put the priority tag before Rule 36's model and effort
recommendation. Example:
`[p 8/10] experiment 76 judge selection, because the paper's headline metric depends on it -- Claude Code Fable 5.1 max`.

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
  [Experiment directory naming](research.md#trigger-rule-88)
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

## Trigger Rule 79

**Spell-check everything a person will read.** Before sending, posting,
saving or handing it over, reread the final text word by word. Check the
exact text with `aspell list`, `codespell` or your editor when available.
If the text cannot go through a checker, reread it a second time. Fix spelling,
doubled words, missing and swapped letters, homophones and names.

**Verify names from a source.** Spell Brando Miranda exactly. Check other
people, labs, venues, models and tools against a contact card, signature,
earlier thread, `personal/contacts.md` or the official site. Preserve
technical terms, exact quotes, identifiers, filenames, model IDs, code
and commands. Use `[sic]` only if another person's typo matters to the quote.
When checking mail someone already sent Brando, report a short
`quote -> fix` list and keep the original intact.

## Trigger Rule 87

**Load `assistant` before working in Brando's name.** Read it before
reporting research, handing off a task or prompt, drafting or sending mail
or chat for him, or changing a repo for him. Report whether proofs were
Lean-checked or read, whether differential testing ran, and which harness
and model ran. Require non-vacuous proofs and avoid questionable axioms.
Suggest model, effort and harness with each handoff. Prefer “task” to “data
point”, use one short table per solver, log each job and lead with results
before a closing TLDR. Use no branches.
[Assistant skill](../skills/assistant/SKILL.md)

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

## Guideline Rule 17

**Anchor paths in prose and commands.** Use `~/agents-config/INDEX_RULES.md`
or `~/veribench/docs/agent-docs/INDEX.md` so the repository is clear. Avoid
bare paths like `docs/agent-docs/`.

## Guideline Rule 20

**Write in Brando's voice in every channel.** In email, chat, texts, social
messages and GitHub or document comments, use his first-person, concise,
friendly register (casual in chat, plain in mail). Reread as Brando before
sending and remove third-person narration about him and chatbot phrasing.
Apply to paste-ready drafts too, including weekly updates (Rule 64) and
tweet threads (Rule 32). For email use Rule 26 routing and the signature.
The signature's voice guidance applies across channels.
[Email signature](../personal/email-signature.md)

**Send once per recipient per request.** On each revision, update the draft
in place or replace older drafts of that message. Keep only the latest sendable.
Before retrying, check the sent folder or channel. Retry only after confirming
the first attempt failed. Drafting alone never authorizes a send.
