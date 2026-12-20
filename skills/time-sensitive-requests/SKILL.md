---
name: time-sensitive-requests
description: Use when a prompt, handoff, email or agent-sync message mentions a payment, bill, fine, citation, refund, or other time-sensitive personal request.
---

# Never drop a payment or time-sensitive personal request

This applies to every agent, including Codex, Claude Code, Cursor, Grok Bot
and `ub9cw`. A research prompt, a one-line aside and a request addressed to
another agent still count.

1. **Scan the whole message.** Read every prompt, handoff, email and
   `agent-sync` message to the end. Extract any payment, bill, fine,
   citation, refund or time-sensitive personal request immediately, even
   when it is a single line at the bottom of a research prompt routed to
   another agent. Never assume the receiving research agent will handle it.
2. **Open the request file at once.** Open any referenced
   `assistants/requests/<file>.md`, `coding/requests/<file>.md` or shared
   handoff file immediately, including a file addressed to another agent.
3. **Check double-pay safety first.** Before any payment, check the portal,
   bank or email history, and `agent-sync` logs and the request file. If it
   is already paid or resolved, record that and stop. Never pay twice.
4. **Act up to the payment approval step.** Prepare the authorized work
   immediately. Stop at the user's payment approval. Do not submit a
   payment without that approval.
5. **Escalate a blocker at once.** If a CAPTCHA, expired checkout or other
   external blocker stops the work, report the exact blocker immediately.
   Do not leave the request idle.
6. **Log the resolution.** Once paid or resolved, write the confirmation
   number, date and time, amount and status in the request file, in
   `coding/log.md`, and in your side's `log.md`. Keep card numbers,
   passwords and codes out of every log.

Done when the request is paid or resolved and logged, or the exact blocker
is escalated and logged.

**Rule aliases:** [Trigger Rule 99](references/time-sensitive-requests.md#trigger-rule-99)
