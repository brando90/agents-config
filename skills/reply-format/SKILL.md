---
name: reply-format
description: Use when starting, updating or finishing an answer to a user prompt.
---

# Open and close once per user prompt

1. **Start before the first tool call.** Make `**TLDR-start:** [proj: task]` the first line
   Brando sees. Restate his request in 1–2 short sentences. Include the requested output,
   format and key constraints. Use more space only when essential.
   **No intermediate recaps.** Tool calls, progress updates and retries stay inside this
   pair. If you already opened in a progress message, go straight to the answer in the
   final message ([Rule 27](references/reply-format.md#trigger-rule-27)).
2. **For work over two minutes,** put the timer once below the opener. The opener
   replaces the separate task heading ([Hard Rule 4](references/reply-format.md#hard-rule-4)).

   ```text
   **PREDICTED TIME [proj: task]:** <one-clause rationale naming the slowest steps> **Set Fitbit timer: N mins (± E mins)**
   ```

   Predict wall-clock agent time with no human-effort multiplier: add up the steps, count parallel steps once, name the slowest steps and the dependency that could break the estimate, and use about ±30-50% for known steps and more for queues or unfamiliar work. Bold exactly one number. Run `date` at the start and end of long runs. If the run exceeds N + E, say so in the next message with a revised estimate, and record predicted versus actual time in the final message or `results.md`.
3. **For a substantial research update,** lead the answer body with one copy-ready status sentence and no heading: the experiment, essential setup and latest verified result or pending status, in one rendered line (two at most). Use the same sentence for the agent, chat or task title, leading with the project or experiment identifier ([approved examples and title rules](references/reply-format.md#hard-rule-4)).
4. **When reporting research results,** give each result entry as 1-2 sentences plus links: the finding, the decisive numbers and scope, then the main limitation, then `Table:` and verified links labeled `.md` and `gdoc` (report any missing requested link). Add one copy-ready collaborator message of 1-2 sentences in the owner's voice, labeled `Copy-ready message` outside the draft, for the collaborator the conversation implies (default in your `reply-format` settings). It carries the finding, the numbers needed to read it and any caveat, separates measurements from hypotheses and claims no causes. Drafting grants no authority to send.
5. **Skip unsolicited suggestions.** Include next steps only when requested or needed to finish the task. Grade those steps with `[p N/10]` first, highest first and cheaper first on ties, each with a one-sentence reason ([Rule 41](references/reply-format.md#trigger-rule-41)). Reserve 9-10 for hard deadlines or live issues such as a wrong result, and do every one in this turn without asking and report it ([Rule 74](references/reply-format.md#trigger-rule-74)); wait on 6-8 (this week), keep 3-5 as worth doing and close or drop 1-2. Spending, outward-facing and destructive steps keep their approval requirements at every grade; never buy credits, raise a limit or open an unapproved large job. Put the tag before the model and effort recommendation of [Rule 36](../worker-prompt/references/prompts-and-limits.md#trigger-rule-36). When the task is complete, report the result and stop.
6. **End the final message once.** On its last line write `**TLDR-end:** [proj: task]`
   with the same tag and 1–2 short sentences on the verified outcome and any real blocker.
   For a single-message answer, put both lines around the answer.
7. **When writing to the owner by email or written status report** (results emails, signature-free `[RUN START]` and `[RUN DONE]` notices), put decisions and verification evidence first and close with plain-text `TLDR-end: [proj: task]` and 1-2 sentences on the outcome and any real decision or deadline, just before any sign-off and signature ([details](references/reply-format.md#hard-rule-4)). For mail to anyone else, load the `on-behalf-messages` skill and omit `TLDR-end:` and `Assistant:`.
8. **When answering a substantive question,** answer in chat unless the owner explicitly requests email; then send one email to the notification address in your `mail` settings, with subject `Q -> A: <brief question> -> <brief answer>`, in conversational prose ending with `TLDR-end:` ([Rule 15](references/reply-format.md#trigger-rule-15)). In an explainer doc (`concepts.md`, FAQ), start each answer with `**A (TLDR):** <one-sentence direct answer>` and then `**Detail.**` ([Rule 27](references/reply-format.md#trigger-rule-27)).
9. **Never include the retired `Snapshot` section or a placeholder for it;** put useful evidence in the reply instead ([details](references/reply-format.md#retired-snapshot-section)).

**Rule aliases:** [Hard Rule 4](references/reply-format.md#hard-rule-4), [Trigger Rule 27](references/reply-format.md#trigger-rule-27), [Trigger Rule 15](references/reply-format.md#trigger-rule-15), [Trigger Rule 41](references/reply-format.md#trigger-rule-41), [Trigger Rule 74](references/reply-format.md#trigger-rule-74)
