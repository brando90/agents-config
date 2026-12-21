# Reply format

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/reply-format/references/reply-format.md>

**TLDR:** Full rule text for the `reply-format` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Hard Rule 4

**Use one pair per user prompt.** Count all visible messages for the request together,
including progress before the final answer. Use the same short project and task tag
on both lines. Use `[proj]` if there is no distinct task.

1. **First line.** Before tools or a preamble, write `**TLDR-start:** [proj: task]`
   and restate what Brando asked for. Keep the goal, requested format and essential
   constraints. Resolve short follow-ups from context. Leave plans and outcomes out.
2. **No intermediate recaps.** Give useful progress directly. Tool calls, waits,
   retries and context changes never restart the pair. If the opener appeared in
   a progress message, start the final message directly with the answer.
3. **Last line.** End the final message with `**TLDR-end:** [proj: task]` and say
   what was verified, what changed and any real blocker. Put links and next steps
   before it. Write nothing after it.

Keep each summary to 1–2 short sentences unless a key detail needs more room.
For a one-message reply, put both around the answer. For a new user prompt,
start a fresh pair. Keep chat labels outside documents, code and messages to others.

- **For work over two minutes,** use the opener as the task description and put
  the estimate immediately below it, once.

  ```text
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
- **Skip unsolicited suggestions.** Only list requested next steps or actions needed
  to finish. Rank them per Rule 41 and act on authorized 9s and 10s per Rule 74.
- **Lead the body of substantial research updates with a copy-ready status sentence.**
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
  [Exact format](../../verdict-evidence/references/statistics-reporting.md#compact-results-entry)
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
  before any sign-off and signature, otherwise at
  the end of the body. An opening status sentence is additional. Preserve
  notification and recipient rules. Do not resend old mail for this.
  Example:

  > TLDR-end: [ac: email summaries] Email instructions and templates now require a closing summary. The published change passed the instruction checks.
- **For mail to others**, follow the
  [on-behalf messaging skill](../../on-behalf-messages/SKILL.md).
  Omit `TLDR-end:` and `Assistant:`.

## Retired Snapshot section

**Leave out the retired `Snapshot` section (11-30-2026).** Omit placeholders
too. Put useful evidence in the reply under Hard Rules 2 and 11, and before
the closing summary in email under Hard Rule 4.

## Trigger Rule 27

**Answer directly after the request reminder.** Check the whole exchange since
the user prompt for one opener first and one closer last (Hard Rule 4).
Keep progress updates free of recaps even when the task spans many tool calls.

### Short answer example

> **TLDR-start:** [docs: sample count] You asked how many samples are in the file.
>
> The first row is a header. I counted the rows below it.
>
> **TLDR-end:** [docs: sample count] The file contains 12 samples.

### Example with tool calls

For a request to fix a Markdown example without changing the wording, the user
sees the following across three messages. Tools run between messages.

> **TLDR-start:** [docs: example] You asked me to put each line of the example
> on its own row and keep the wording unchanged.

> The preview still merges two lines. I’ll fix the remaining line break.

> The preview now shows all four rows. I compared the words with the original.
>
> **TLDR-end:** [docs: example] All four lines render separately and the wording is unchanged.

### Explainer documents

**Format each substantive answer inside an explainer doc.** In a
`concepts.md`, FAQ or design-decision write-up, start the answer with
`**A (TLDR):** <one sentence direct answer>`, then `**Detail.**` or
equivalent. Fit the direct answer on one line without hedging or restating
the question. Keep these labels inside the document. In chat, follow Hard Rule 4.
[Format example](../../../archive/experiments/01_self_hosted_openclaw/concepts.md)

## Trigger Rule 15

**Answer substantive questions in chat.** Use email only if Brando explicitly
requests it. Send one email to `brando.science@gmail.com`. Follow
[Rule 26](../../mail/references/mail.md#trigger-rule-26) for copies and attribution.
Use subject `Q -> A: <brief question> -> <brief answer>`. Answer directly
in conversational prose and end with Hard Rule 4's `TLDR-end:` before any
sign-off and signature. Keep ordinary clarification and diagnosis in chat.

## Trigger Rule 41

**Grade and order every proposed next step.** Apply when presenting Brando
with tasks, options, follow-ups, open items or quality assurance findings
you are handing back. Assess what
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

**Include only requested or necessary next steps.** When the task is complete,
report the result and stop. For remaining work, surface real blockers and decisions
Brando must make. Put the priority tag before Rule 36's model and effort
recommendation. Example:
`[p 8/10] experiment 76 judge selection, because the paper's headline metric depends on it -- Claude Code Fable 5.1 max`.

## Trigger Rule 74

**Grade next steps out of 10 and complete the 9s and 10s in the same turn.**

_Trigger: presenting requested or necessary next steps to Brando._

Grade how clearly each action is right and worth doing now. Act without asking on
every 9/10 or higher and report what you completed. List remaining items in descending
order with a grade and one-line reason. Keep grades honest. Preserve spending,
outward-facing, destructive and other approval requirements at every grade.
