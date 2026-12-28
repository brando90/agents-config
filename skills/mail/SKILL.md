---
name: mail
description: Use when sending or drafting email, notifying Brando of a result or a job launch, or choosing recipients.
---

# Email once, to the right people

**Before sending,** use the client's mail connector, signed in as Brando. With none,
call `uutils.emailing.send_email_smtp` with the sender and password file in your
`mail` settings ([exact call](references/mail.md#trigger-rule-70); run
`pip install ultimate-utils` if `import uutils` fails). If every route fails, say so
in chat and save the draft with `uutils.emailing.get_notifier(dry_run=True)` in
`artifacts/email_outbox/`.

**Before addressing,** resolve names with the `collaborators` skill. Keep the intended
primary recipients and requested copies. On drafts, replies, forwards and notifications,
visibly CC all four addresses in the `mail` settings by default, including the sender.
Exception: automated experiment and run-status mail (`[RUN START]`, `[RUN DONE]`,
results-ready, recovery, job END/FAIL) goes To `brando.science@gmail.com` only, no Cc or Bcc.
Follow [Rule 26](references/mail.md#trigger-rule-26) for overrides and verification.

**Before writing,**
- **To Brando only:** put `Assistant: <actual assistant name>` in the body, even in a
  notice without a signature. Name writer and sender separately when they differ.
- **To anyone else:** use the greeting and closing of the `on-behalf-messages` skill;
  omit `Assistant:` and `TLDR-end:`.
- **VeriBench ratings to collaborators:** get Brando's approval of the exact text.
- Follow the [signature and research-result guidance](../../personal/email-signature.md).

**When a result is verified (any run length), a completion he asked to track
finishes, a user-triggered mega, deep or big QA ends, or a
[Rule 48](../worker-recovery/references/limits-and-recovery.md#trigger-rule-48)
quota, handoff or recovery event occurs (send promptly),** notify
([Rule 14](references/mail.md#trigger-rule-14)):
1. Read the saved outputs. State the takeaway, scope and counts, limits and links.
   Label preliminary, partial, failed and pending-validation results.
2. Ping the originating chat (Telegram too if it started there) and email once To
   the notification address in your `mail` settings. For a phone ping, load the `devices` skill.
3. Name one notifier in the run checkpoint; keep a receipt per run or result revision
   and channel. Before leaving a running job, verify a watch or handoff that sends.
4. Notify again only for a material result or terminal-status change. If result and
   finish coincide, one `[RUN DONE]` email serves both.

Keep routine changes, quick edits, short commands, light reviews and pushes in chat,
whatever their duration; email a push receipt only on request.

**When launching a training or evaluation run, a `nohup`, `tmux`, `sbatch` or Modal
job, or a task expected to take more than roughly 15–30 minutes (use 15 if uncertain),**
send to the notification address with the Rule 26 copies. Fill in every field
[Rule 70](references/mail.md#trigger-rule-70) lists; inline it in prompts for clients
without repo access:
- **At launch:** subject `[RUN START] <short run name>`; 2-5 plain lines;
  `account-unverified` for an unverified launcher, `unavailable` for unmeasured cost.
- **At completion:** after reading final metrics, verifying outputs and pushing, send
  `[RUN DONE] <short run name>: <status>` (`success`, `failed`, `partial`, `timeout`,
  `canceled`, `killed`; send failures too). Open `A (TLDR): <status and key result>`,
  then results with denominators, output URL, cost and any error with the next step.
- **Close both** with `TLDR-end: [proj: task]` (verified outcome or launch status, any
  real next action or deadline) and the `Assistant:` line; no CC note, sign-off or
  signature. One short name per START and DONE; the launcher owns both unless a named
  coordinator takes over.

## Rules of engagement

**Authorized:** the notices above, sent without waiting for a preferred sender.
**Ask only when:** the text is VeriBench ratings for collaborators.
**Ends when:** each send result is checked and undelivered channels are retried.

**Rule aliases:** [Trigger Rule 14](references/mail.md#trigger-rule-14), [Trigger Rule 26](references/mail.md#trigger-rule-26), [Trigger Rule 70](references/mail.md#trigger-rule-70), [Guideline Rule 23](references/mail.md#guideline-rule-23)
