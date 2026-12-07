---
name: on-behalf-messages
description: Use when drafting or sending an email, Slack message, text, or any other message on Brando's behalf.
---

# Write a message on Brando's behalf

Use this format for every email or message an agent drafts or sends as
Brando: email, Slack, Discord, X, GitHub or doc comments, texts, and drafts
he will paste. SOTA means state of the art. Routing stays in
[Trigger Rule 26](../../rules/services.md#trigger-rule-26). Voice stays in
[Guideline 20](../../rules/responses.md#guideline-rule-20). Messages only to
Brando, including [Rule 70](../../rules/services.md#trigger-rule-70) run
notifications, keep their own format.

## Greet, then close with his signature

Casual, for a colleague or friend: `Hi <Name>!`

Professional, when the recipient is a doctor or a professor:
`Hi <Dr X / Professor Y>,`

Write the content in Brando's first person. Leave out `TLDR-end:` and
`Assistant:` on messages to other people. Then append this closing block.
The words and the Stanford lines are the block from his sent mail, also
stored in [personal/email-signature.md](../../personal/email-signature.md).

```
Hi <Name>!

<CONTENT>

Sincerely, Brando Miranda (crafted with love with SOTA AI)

-----

Brando Miranda
Ph.D. Student
Computer Science, Stanford University
EDGE Scholar, Stanford University
brando9@stanford.edu
website: https://brando90.github.io/brandomiranda/
```

Use `Hi <Dr X / Professor Y>,` in place of `Hi <Name>!` for the professional
greeting. Copy the closing block unchanged, including the blank lines around
`-----`.

In a Markdown-rendered channel (Slack and similar), a line of dashes directly
under `Sincerely, Brando Miranda (crafted with love with SOTA AI)` turns that
line into a bold heading. Leave a blank line before and after `-----`.
Plain-text email can keep the separator on the next line, as in his sent mail.

## Send one message per recipient

Send exactly one message to each recipient for each ask. When a draft is
revised, discard or supersede every older draft before anything goes out, so
only the latest text can be sent. On 12-07-2026 two near-identical direct
messages went to the same person.
