# Mail and notifications

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/mail/references/mail.md>

**TLDR:** Full rule text for the `mail` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 14

**Ping and email Brando when new results are ready.** This standing
authorization applies across projects and clients, regardless of run length.
Use it for verified substantive experiment, evaluation or analysis results,
completions Brando asked to track by email, completed user-triggered “mega QA”,
“deep QA”, “big QA” or similar substantial reviews, and quota-risk,
provider-handoff or exhausted-recovery events (Rule 48).

1. **Verify readiness.** Read the saved outputs and checks. State the
   takeaway, measured scope and counts, material limits and report or table
   links. Label preliminary, partial, failed and pending-validation results
   accurately.
2. **Notify in both channels.** Ping the originating chat and send one email
   To `brando.science@gmail.com` only (no Cc or Bcc, Rule 26 exception). Reply in Telegram
   too if the task originated there. For requested phone, text or ping
   notices, follow [Rule 63](../../devices/references/devices.md#trigger-rule-63), WhatsApp first. Send Rule 48
   recovery notices promptly.
3. **Assign one notifier and verify delivery.** Name the owner in the run
   checkpoint so the worker and coordinator send only once. Keep a receipt
   keyed to run or result revision and channel. Before leaving a running job,
   verify a completion watch or handoff that will send. Mark undelivered
   channels pending and recover via authorized send routes. Check the send
   result before claiming delivery.
4. **Deduplicate results and completion.** Notify again only for a material
   result or terminal-status change. If the result and finish coincide,
   one Rule 70 `[RUN DONE]` email serves both. Otherwise distinguish the
   results-ready notice from changed completion status. Send Rule 70
   START/DONE notices for experiments and long jobs, including failures.

**Confirm routine changes in chat.** Use the originating chat for routine
code or manuscript changes, light reviews and pushes. Email a push receipt
only on request. A request to push authorizes the Git operation.

## Trigger Rule 26

**CC all four Brando accounts by default (12-21-2026).** Apply this to every
agent-prepared email, including drafts, replies, forwards and internal notices.

1. Keep the intended To recipients and requested copies. For internal notices,
   use `brando.science@gmail.com` in To.
2. Put all four addresses from [Default CC](../../../AGENTS.md#mail) in the visible Cc header, including
   the sender and any address also in To. List each address once in Cc.
   Send one message. Leave Bcc empty unless requested.
3. **Exception (12-28-2026): automated experiment and run-status notices go
   To `brando.science@gmail.com` only, with no Cc and no Bcc.** Brando, 12-28-2026:
   his personal Gmail was being spammed and "we need to tell all my agents to only
   send the brando science gmail". This covers `[RUN START]`, `[RUN DONE]`, Rule 14
   results-ready mail, Rule 48 recovery notices, job END/FAIL notices, watcher and
   monitor alerts, and similar status mail an agent or script sends for a run.
   Mail to other people (rooms, offices, collaborators) and ordinary
   agent-prepared drafts keep the four-address Cc of step 2.
4. Follow Brando's explicit routing instructions for a particular message.
   Send only when authorized. Verify the saved draft or sent headers before
   reporting success. If a copy is missing after sending, avoid resending to
   the original recipients.

- **Identify the assistant in Brando-only mail.** Include
  `Assistant: <actual assistant name>` in the body, even in signature-free
  notices. Name the writer and sender separately when they differ.
- **For external email**, use the greeting and closing in the
  [on-behalf messaging skill](../../on-behalf-messages/SKILL.md).
  Omit `Assistant:` and `TLDR-end:`.
- **Get exact-text approval for VeriBench ratings email to collaborators.**

Follow the [email signature and research-result guidance](../../../personal/email-signature.md)
for all authorized email.

## Trigger Rule 70

**Email START and DONE for experiments and long jobs.** Apply across
clients to training or evaluation runs, jobs on a cluster or in the
background (`nohup`, `tmux`, `sbatch`, Modal and similar), and tasks
expected to take more than roughly 15–30 minutes (use 15 if uncertain).
Send START only when the job launches. Keep ordinary chat, quick edits,
short commands and routine pushes in chat under Rule 14 regardless of
elapsed time. Inline this rule for clients without repo access.

- **Address both emails** To `brando.science@gmail.com` only: no Cc, no Bcc
  ([Rule 26](#trigger-rule-26) exception, 12-28-2026).
- **At launch**, use subject `[RUN START] <short run name>`. In 2–5 plain
  lines, give the experiment folder or script and model ID, machine or
  cluster, job ID and tmux session, command or config, expected duration
  and output destination. Identify the launcher (client and verified
  account/profile, else `account-unverified`) and person or project served.
  Give the estimated cost and approved budget, distinguishing subscription
  use from charges. Use `unavailable` for unmeasured costs.
- **At completion**, use subject `[RUN DONE] <short run name>: <status>`.
  Use `success`, `failed`, `partial`, `timeout`, `canceled` or `killed`.
  Read final metrics, verify written outputs and complete the commit or
  push before sending. Still send `failed` or `killed` on a crash or kill
  if possible. Open the body with `A (TLDR): <one sentence: status and key result>`
  (Rule 27). Follow with 2–5 plain lines giving what ran and wall time,
  the result with denominator (e.g., `pass@1 = 412/896 = 46.0%`), and output
  path, W&B run, PR or commit URL. On failure, include the error or first
  failing line and next step. Add actual cost when available, otherwise
  `unavailable`.
- **Close both bodies** with `TLDR-end: [proj: task]` and the verified
  outcome or launch status plus any real next action or deadline (Hard
  Rule 4). Apply Rule 26's assistant identification. Omit the CC note,
  sign-off and signature.
- **Match receipts.** Use the same short name for one START and one DONE.
  The launcher owns both unless a named coordinator takes over. Skip
  unchanged progress notices. If results become ready at completion, send
  DONE once as the Rule 14 email. Add the PR link for a Rule 46 landing.
  A later notice needs a material result or terminal-status change.
  Rule 14 still covers verified short analyses and chat pings, and Rule 48
  recovery notices retain their triggers.
- **Send through the mail connector if available** (Guideline 23 and
  [email signature](../../../personal/email-signature.md)). Otherwise use:

  ```python
  from uutils.emailing import send_email_smtp

  send_email_smtp(
      to="brando.science@gmail.com",  # To only: no cc, no bcc
      subject=subject, body=body, from_addr="brandojazz@gmail.com",
      smtp_pass_file="~/keys/gmail_app_password.txt",
  )
  ```

  If `import uutils` fails, run `pip install ultimate-utils` in the run's
  environment. If every send route fails, say so in chat and save the
  draft with `uutils.emailing.get_notifier(dry_run=True)` in
  `artifacts/email_outbox/`.

## Guideline Rule 23

**Send authorized email from a signed-in Brando account.** Use the client's mail
connector, or `uutils.emailing.send_email_smtp()` from `~/ultimate-utils/` with
`smtp_pass_file="~/keys/gmail_app_password.txt"`. Send when asked without waiting for
a preferred sender.

Apply [Rule 26](#trigger-rule-26) to every draft and send, including Rule 70 notices.
For external mail, use the [on-behalf messaging skill](../../on-behalf-messages/SKILL.md).
[Email signature](../../../personal/email-signature.md) · [Contacts](../../../personal/contacts.md)
