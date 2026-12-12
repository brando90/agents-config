# Email Signature & Defaults

## Default send address
- **From:** whichever of Brando's accounts the agent already has signed in: the client's mail connector if it has one, otherwise SMTP from `brandojazz@gmail.com` (or a configured alias such as `brando.science@gmail.com`). Never hold an email for a particular sender address.
- **Every outgoing email:** default BCC is only `brando.science@gmail.com`. Do not add Brando's other inboxes unless he asks (Brando, 11-13-2026).
- **Primary recipients:** preserve intended addressees and collaborators' requested copies. Internal notifications use `To: brando.science@gmail.com`; existing notification triggers remain unchanged.
- **Visible copies:** CC requires an explicit request for that message and does not replace the default BCC unless Brando explicitly says so. Omit the former CC reply note; BCC does not automatically include recipients on later replies. Do not resend old emails merely to apply this policy. See Trigger Rule 26.
- **Alias:** `brando9@cs.stanford.edu` is a Brando alias, but automation should follow `~/agents-config/INDEX_RULES.md` Trigger Rule 26 for routing.

## Assistant attribution

**Only to Brando.** Include `Assistant: <actual assistant name>` in the body,
even on signature-free notices. Name the writer and sender if different.

**To anyone else.** Follow the [message skill](../skills/on-behalf-messages/SKILL.md).
Leave out `Assistant:` and `TLDR-end:`.

## Voice rules for emails sent as Brando

- Write in first person as Brando. Never narrate about Brando in third person from Brando's own email account, e.g. never write "Brando approved this" or "Brando would like" when the message is from Brando.
- Be concise, friendly, and direct. Prefer plain sentences a human would actually send over assistant-y scaffolding.
- Avoid chatbot tells: "I hope this email finds you well", "as an AI", "approved this straightforward request", over-explaining why the email is being sent, or describing the approval workflow.
- If approval context is needed, translate it into first-person intent: "Could you please...", "I'm good with this plan", "Thanks, that works for me."
- Before sending, do a quick self-read: if the sentence would be weird for Brando to say himself, rewrite it.

## Closing summary

**Only to Brando**, close every email or draft with `TLDR-end: [proj: task]`
and 1–2 sentences on the outcome and any real decision or deadline. Include
results and `[RUN START]` / `[RUN DONE]` mail. Follow
[Hard Rule 4](../skills/reply-format/references/reply-format.md#hard-rule-4). Place it after evidence and
before any signature. Rule 70 notices end there.

Check the summary against the final body even if the email opens with a status.
Keep existing send triggers. Never resend old email to change its format.

## Research-result emails

_Trigger: an agent emails collaborators about experiment or research results._ Collaborators asked for these to be interpretable, with less jargon and a slide (Varun, relayed by Brando, 10-16-2026).

- **Takeaway first, in plain words.** The first 2-3 sentences say what was tested, what was found and why it matters for the project. A collaborator who missed the last few meetings should get the point from them alone.
- **No internal labels in the body.** Do not put experiment slugs, run IDs, branch or folder names (e.g. `the-difficulty-confound`) in the collaborator-facing body; describe the idea in words. Expand every acronym and define every term of art on first use (Hard Rule 10). The full experiment folder name that [Trigger Rule 54](../skills/doc-conventions/references/documents.md#trigger-rule-54) requires goes in the linked doc or report.
- **Short.** After the takeaway: at most 5 bullets of key numbers, each against its baseline and with its uncertainty (Hard Rule 11), then one line on the next step. Methods and extra tables go in the linked doc, not the body.
- **One summary slide when there are results.** Make a one-slide Google Slides deck: a title that states the finding, the key plot or table, a one-line caption. Share it by link ([Trigger Rule 68](../skills/google-workspace/references/google.md#trigger-rule-68)) and put the link right after the takeaway. No results, no slide.

<a id="drafted-with-sign-off"></a>

## On-behalf close

Use the [message skill](../skills/on-behalf-messages/SKILL.md) when writing
as Brando. It owns the greeting, exact closing and Markdown spacing.

## Signature

**Brando-only closing.** After the summary, add `Brando (drafted with <agent>)`
and the [signature block](../skills/on-behalf-messages/SKILL.md#write-as-brando)
from `-----` onward. Rule 70 notices end at the summary.

For messages to others, copy the full closing from the skill unchanged.
