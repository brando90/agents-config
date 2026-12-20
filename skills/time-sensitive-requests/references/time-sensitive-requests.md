# Never drop payments, bills, fines, or time-sensitive requests

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/time-sensitive-requests/references/time-sensitive-requests.md>

**TLDR:** Full rule text for the `time-sensitive-requests` skill. Added 12-20-2026
after a San Francisco Municipal Transportation Agency (SFMTA) citation payment
request sat from 12-02-2026 to 12-20-2026.

## Trigger Rule 99

**Never drop payments, bills, fines, or time-sensitive requests (all agents).**

_Trigger: any prompt, handoff, email or `agent-sync` message mentions a payment,
bill, fine, citation, refund, or time-sensitive personal request, including a
single line at the bottom of a research prompt routed to another agent._

Apply this rule in Codex, Claude Code, Cursor, Grok Bot, `ub9cw` and every
other agent.

1. **Extract it immediately.** Scan the whole message. Never assume a research
   agent receiving the forwarded prompt will handle the payment or personal
   request.
2. **Open any referenced request file immediately.** Open
   `assistants/requests/<file>.md`, `coding/requests/<file>.md` or the shared
   handoff file, even when the file is addressed to another agent.
3. **Verify double-pay safety first.** Check the portal, bank or email history,
   and `agent-sync` logs so nothing is paid twice. If it is already paid or
   resolved, record that and stop.
4. **Act immediately up to the user's payment approval step.** If a CAPTCHA,
   expired checkout or external blocker stops the work, escalate the exact
   blocker immediately instead of letting the request sit idle.
5. **Log the confirmation.** Once paid or resolved, log the confirmation
   number, date and time, amount, and status in `agent-sync` (`coding/log.md`
   and the request file) so no other agent duplicates or retries it. Also
   append the usual one-line entry to your side's `log.md`. Keep card numbers,
   passwords and codes out of every log.

Payment still needs the user's approval. Preparing checkout is authorized;
submitting the payment is not, until that approval is given.
