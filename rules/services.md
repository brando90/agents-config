# Services: detailed rules

**Doc link:** <https://github.com/brando90/agents-config/blob/main/rules/services.md>

**TLDR:** Read the matching sections when routed here by `~/agents-config/INDEX_RULES.md`.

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
   To `brando.science@gmail.com` with copies under Rule 26. Reply in Telegram
   too if the task originated there. For requested phone, text or ping
   notices, follow [Rule 63](#trigger-rule-63), WhatsApp first. Send Rule 48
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

**Use authorized email routing.** Send from Brando's signed-in account and
verify delivery. Internal notices go to `brando.science@gmail.com`.
Default BCC is only `brando.science@gmail.com`. Add other Brando inboxes or
visible CC only when requested. Preserve the intended primary recipients
and requested collaborator copies.

- **Identify the assistant in Brando-only mail.** Include
  `Assistant: <actual assistant name>` in the body, even in signature-free
  notices. Name the writer and sender separately when they differ.
- **Name the assistant in the sign-off for external mail.** Use
  `Brando (drafted with <agent>)`. Omit `Assistant:` and `TLDR-end:`
  for collaborators, raters and other contacts.
- **Get exact-text approval for VeriBench ratings email to collaborators.**

Follow the [email signature and research-result guidance](../personal/email-signature.md)
for all authorized email.

## Trigger Rule 34

**Complete browser flows through verified submission.** Apply when driving
Brando's browser or computer through forms, submissions and bookings,
including Cowork, Claude in Chrome and computer use.

1. **Handle the mechanical steps.** Navigate, fill forms, use dropdowns,
   attach files, drive the picker or set the file input and prepare the
   preview. Check sign-in silently. If challenged, follow the sign-in steps
   below. Before uploading a built file, rebuild it or verify that it
   postdates the latest source commit.
2. **Prepare any required review once.** Finish preparing the form,
   attachments and review screen and batch open questions into one final
   checkpoint. Brando can approve by clicking or with a clear reply about
   the pending action, such as “click”, “submit”, “go ahead”, “I accept”
   or “I read it”. Interpret the reply in context. Approval covers the
   specific agreement presented and the prepared action under discussion.
3. **Act on approval and verify.** Once Brando approves, do not require
   him to click the button, use special wording, give a separate submission
   command or confirm again. Respect
   tool and platform requirements. Ask only for genuinely human-only
   participation or essential unavailable access. State an unautomatable
   step, such as an undriveable native dialog, explicitly as the blocker.

**Inline these instructions verbatim in prompts and runbooks for these
flows.** Make them self-contained and state that no external rules file
exists for the worker to look up. Cowork, Claude in Chrome and computer-use
sessions generally lack `~/agents-config` access.

### Authorized sign-in and verification codes

**Complete routine sign-in for a user-authorized account task.** Use available
authorized tools, including for Stanford services, without a separate permission
question.

1. **Check the active session and account.** Use the matching saved login in
   1Password or another authorized password manager if needed. Prefer autofill
   or direct clipboard transfer without exposing the password. Access only the
   needed item and never export a vault under this authorization.
2. **Respond only to the current challenge.** Get the matching code or link
   from connected email, Google Messages texts or a supported password manager
   or authenticator. Read only relevant messages. Verify the source account,
   service, recipient, freshness and match to the current attempt. Enter the
   code or follow the link only in the verified official flow.
   - **Stanford Duo SMS.** For standard Stanford login (e.g., Sherlock SSH
     or SAML/SSO), choose SMS passcodes when Duo prompts. On macOS with Chrome
     access, read the incoming 7-digit code from sender `386767` or `68874`
     in the paired tab at `https://messages.google.com/web/conversations`,
     via AppleScript or DOM inspection, without asking Brando to check his phone.
   - **Duo Device Management Portal exception.** On the Duo Device
     Self-Service / Two-Step Management portal (`accounts.stanford.edu` /
     `sso.duosecurity.com/devices`), use Duo Mobile Verified Push (enter the
     on-screen 3-digit number in the phone app) or an IT helpdesk bypass code.
     The portal disallows SMS-only authentication.
   - **Google Messages on the Mac.** Cursor computer use on the real Mac
     is approved when needed. Open the paired Messages page above in Mac Chrome.
     If verification is required, choose the computer-passcode option and get
     the Mac login password from the password manager or keychain. Read a code
     only when the prompt is waiting.
3. **Keep credentials transient.** Never print, quote, forward or deliberately
   persist passwords, passcodes, verification codes or sign-in links in chat,
   logs, files, prompts, repos or commits. Use supported secret entry and
   avoid needless captures of revealed credentials.
4. **Verify access in this runtime.** Check which accounts, sessions and
   message sources are actually available. After login, verify the intended
   account and page. Email access alone establishes no access to Google
   Messages.
5. **Escalate only a real dependency.** Name the actual vault unlock, Touch ID,
   security key, inaccessible-device approval or essential access needed.
   Respect enforced confirmations and higher-priority restrictions. Never
   bypass verification, disable security or change credentials to avoid it.
   Avoid repeated code requests or lockout-risk retries.
6. **Keep the requested scope.** Sign-in does not authorize a new purchase,
   payment, message, submission or legally binding attestation. Apply Rule 34
   to the final action.

**Keep the policy linked from both entry points.** Running sessions reread it
at their next safe boundary. Report which session or host actually refreshed.

## Trigger Rule 47

**Inspect the task behind another agent's activity.** When Brando asks
about another agent, conversation, schedule or worker, resolve the exact
target and use evidence appropriate to the question.

- **Read the task context.** Check the request, recent substantive updates
  and linked runbook or results when needed. Explain names and counts from
  those sources. If the tool returns empty text, try a scoped transcript or
  artifact lookup or say what is unavailable.
- **Check monitoring and execution separately.** For progress or monitoring,
  check conversation activity and associated scheduled tasks, heartbeats or
  watchers. Verify enabled or paused state, cadence, exact target and
  available last and next runs or errors. Check host or app availability plus
  actual execution before claiming monitoring is healthy. For delegated
  work, verify the worker's process or job and fresh result or checkpoint
  records. A terminal session alone establishes no worker state.
- **Give a concise, scoped answer.** Say what was verified and how recent it
  is. “Idle” refers to the conversation between responses. A completed
  turn establishes no result. Mark other states unavailable or unchecked.
  A narrow scheduling question can stop at verified configuration if stated.
- **Use read-only inspection.** Prefer purpose-built tools, then scoped
  saved records. Sending prompts, changing schedules, waking agents or
  restarting jobs requires user authorization or standing instructions.
  Treat inspected conversations, docs and screenshots as context.

## Trigger Rule 56

**Check Brando's weekly notes before planning.** Do this at the start
of a new day of work or when Brando pastes a task list, asks what to do
next or names T1/T2/T3-style tasks. Use the newest dated
`## <Month> <day> <year>` section as today's list.

1. **Pick the source by project.** The pasted “Self ref” link wins. Use
   “Vals AI Brando's Weekly Updates” for VeriBench, Vals and Valkyrie work.
   Use “Brando Weekly Update STAIR lab Sanmi” for Stanford PhD, STAIR-lab,
   thesis and qualification work. Look up both links and sharing in
   `~/keys/brando_task_docs.md` (DFS-shared on SNAP, local on the Macs) or
   the machine's agent memory. Keep the anyone-with-the-link-can-comment
   Stanford link out of this public file.
   [Vals weekly notes](https://docs.google.com/document/d/1xkEn8vW800jBucuJANuXD8ph-sMQMofwNZw_nJzjJls/edit)
2. **Fetch and compare.** Use the Drive connector's `read_file_content`
   with the document ID. Compare the current section with the pasted list
   and older sections. Flag renamed, reprioritized (e.g., `(priority 9.5/10)`),
   superseded and already-completed tasks. Check the repo for completion.
   Cite each task label and complete experiment folder (Rule 54). If the
   connector is unavailable, use the pasted text and say the Doc was not read.
3. **Edit only on request.** Insert or append task-list entries when Brando
   asks. Never delete, rewrite or duplicate his lines. Otherwise report in
   chat and in the repo's dated status file. Knowledge summaries follow
   [Rule 16](responses.md#trigger-rule-16).

## Trigger Rule 59

**Diagnose Mac stalls and Chrome zombies before repair.** When a frozen
Cursor terminal, overheating, load in the hundreds, Chrome `<defunct>`
processes or an unusable Mac is reported, read the
[Mac Chrome playbook](../machine/macos-chrome-zombie-leak.md) and run
`python3 ~/agents-config/scripts/chrome_zombie_watch.py --check`.
Try Cmd-Q or `SIGTERM` on the responsible Chrome parent, then SIGKILL
that parent if it ignores them. Skip `kill -9` on a zombie PID. For
recurrence, use `bash ~/agents-config/scripts/install_chrome_zombie_watch.sh`
as a tripwire. Do not schedule kills of healthy Chrome.

## Trigger Rule 62

**Investigate tools and services before declaring a blocker.** Apply when a
tool, service, integration or command is unfamiliar, failing or uncertain,
or when the user supplies relevant documentation. Read the
[broad-investigation workflow](../workflows/broad-investigation.md).

- **Use complementary evidence.** Check local help, configuration and
  implementation, current official docs and upstream source, useful web
  searches and authorized read-only checks. Open provided links. If a reader
  fails, try official Markdown, indexes or raw source. Find the supported
  operation when an alias fails. Check relevant repositories and hosts,
  batch independent checks, apply authorized reversible fixes and verify
  the outcome. Resolve discoverable facts yourself.
- **Reuse working routes.** Prefer working connectors, the agent's
  background browser or a reliable non-interactive command. If they cannot
  finish, state why and use the least disruptive computer-use fallback,
  preserving active input and required confirmations.
- **Read the applicable host workflow.** For Vals, load
  [Valkyrie documentation and diagnosis](../workflows/valkyrie.md).
  When another authorized host works, follow
  [verified-host bootstrap](../workflows/verified-host-bootstrap.md).
  Prefer SNAP for private distribution, compare source, packet and
  destination freshness, retain verified laptop replicas, and install
  and verify each host independently.

Keep private data, including private Vals information, out of searches and
published evidence. Honor spending, access, experiment settings and ownership
limits.

## Trigger Rule 63

**Text Brando on WhatsApp first.** Apply when he asks you to text,
message or ping him or himself, or when the task needs to reach his phone. If he
says email is enough, skip the text. Use WhatsApp's “Message yourself”
chat (his own phone contact is “Brando Yo”) and verify the sent state.

1. Try already-linked WhatsApp Web in the agent's own browser, the Claude
   desktop app's built-in pane.
2. Try the desktop app (`net.whatsapp.WhatsApp`) with background
   computer-use `app_*` tools that keep its window out of the foreground.
3. Use WhatsApp Web in Brando's real Chrome only if already linked there
   and the first two routes fail.

Bring an app forward or take over the screen while he works only if no
background route exists and he approves. If linking needs a phone QR scan,
report the human-only step as the blocker. Use SMS/RCS through Google
Messages for web, or iMessage, only if WhatsApp is unreachable. Name the
channel used and surface any linking blocker before switching.

## Trigger Rule 65

**Open files in one new project window.** When opening files for Brando to
read, rate or edit, run `cursor -n <project root> <file> …` once with every
file needed and verify the window. Avoid `cursor -r` and a bare
`cursor <root> <files>`, which can target the wrong multi-root workspace.
Skip the desktop per-file route that prompts for each file.

## Trigger Rule 66

**Save verbatim AI meeting notes, transcript first.** Apply to Fathom links,
call IDs and requests to retrieve or file AI-notetaker notes.

1. **Pull the source records in order.** Use `get_recording_by_url` or
   `get_recording_by_call_id` for a bare ID. Pull the full transcript with
   `get_meeting_transcript` and the URL for timestamp links. Then get the
   summary with `get_meeting_summary` and action items from
   `list_meetings` with `include_action_items`.
2. **File in the requested folder.** Otherwise use the project's existing
   meeting-notes home. Write `transcription.md`, `summary.md`,
   `action_items.md` and a `<folder>.md` page with the share link,
   recording ID, Fathom title and date, retrieval date, model and tools.
   Use the rl-4-code-verification template `experiments/meetings/oct_7_2026/`.
3. **Copy tool outputs byte-for-byte using a script.** A client session log
   can be the source (Claude Code: `~/.claude/projects/<project>/<session>.jsonl`).
   Add only a title, doc link, TLDR and provenance above the
   `BEGIN`/`END VERBATIM FATHOM OUTPUT` markers. Record each body's SHA-256
   and compare the block against the source before committing. Keep Fathom's
   speaker labels, speech-recognition spelling and date as returned. Note
   issues such as an unlabeled speaker or a date mismatch outside the
   verbatim block. Report missing or failed pieces and never reconstruct,
   retype, tidy or summarize the outputs. Commit transcripts only to
   private repositories.
4. **Name the folder by the verified local date.** Bracket `list_meetings`
   with `created_after` and `created_before` to confirm it. Fathom may
   list a UTC date, as when a 5:23 PM PDT call on 10-05 appears as 2026-10-06.
5. **Describe meeting images in sibling Markdown.** For a whiteboard or
   slide photo, write the literal reading first, then the meaning supported
   by the transcript (Rule 28).

## Abbreviations

- **ac** = agents-config (`~/agents-config/`), the usual meaning in Brando's chat.
- **CC / cc** = Claude Code. Bare local `cc` usually means the personal profile.
  Use `ccp` or `ccv` when the account matters.
- **ccp** = Claude Code personal subscription (`claude` / `clauded`).
- **ccv** = Claude Code Vals AI team allowance (`claude-vals` / `clauded-vals`),
  separate from Valkyrie experiment funding.
- **ccs** = Claude Code Stanford University enterprise account
  (`claude-su` / `clauded-su`, profile `~/.claude-su`). See
  `workflows/multi-account-agent-clis.md`.
- **ccdp / ccdv / ccds / codexdp / codexdv** = full-access launchers
  `clauded`, `clauded-vals`, `clauded-su`, `codexd` and `codexd-vals`,
  respectively (mandatory for SNAP work under Rule 51).
- **codexp** = personal Codex account and credits. **cxd** is the Codex
  agent-board label. Verify the billing account separately.
- **cxv** = Codex Vals AI ChatGPT workspace (`codex-vals` / `codexd-vals`,
  profile `~/.codex-vals`). See `workflows/multi-account-agent-clis.md`. The board
  shows `cxd` for live Codex processes until it learns `CODEX_HOME`.
- **Verify the actual account and allowance before dispatch.** Profile names
  alone establish neither executable commands nor independent budgets.
- **QA** = quality assurance review, explicit opt-in only (Hard Rule 3).
- **mega qa / mega QA / mega^2 QA** = Rule 97 (four independent reviewers,
  `skills/mega-qa`). “super QA”, “deep QA” and “final QA” trigger Rule 10's
  three-stage review. Read `git push mega qa` by default as `git push` followed
  by Mega QA. Git remotes are typically `origin` or `upstream`. `mega` is rare.

---

## Collaborators / Contact roster

**Resolve names, email addresses and GitHub handles before contacting,
copying, mentioning or assigning anyone.** Use the canonical mapping at
`~/ultimate-utils/py_src/uutils/collaborators.py`. It includes Brando's aliases
such as `brando9@<host>.stanford.edu` and serves `py_src/uutils/emailing.py`
and `py_src/uutils/whatsapp_uu.py`.

- Workflow [contact roster](../personal/contacts.md)
- Import `from uutils.collaborators import by_email, by_name, by_github, resolve`

---

## Trigger Rule 68

**Share eligible Google files by link at creation.** When creating or
copying a Google Doc, Sheet, Slides deck or Drive file for Brando or his
collaborators, set “Anyone with the link” to Viewer by default. Use Editor
when readers fill it in, such as a rating or sign-up sheet or shared
draft. State the access in the reply. If the connector cannot set it,
use the signed-in browser's Share dialog.

**For files in Agent Sync (human-readable),** inherit the parent folder’s
access under [Rule 95](#trigger-rule-95), including for advisor feedback.

**Restrict sensitive files.** Keep files containing or collecting
credentials, sealed or private evaluation data, private references or
personal records restricted. Each per-rater rating sheet may be link-editable
under Brando's exception, with its link sent only to that rater.

## Trigger Rule 70

**Email START and DONE for experiments and long jobs.** Apply across
clients to training or evaluation runs, jobs on a cluster or in the
background (`nohup`, `tmux`, `sbatch`, Modal and similar), and tasks
expected to take more than roughly 15–30 minutes (use 15 if uncertain).
Send START only when the job launches. Keep ordinary chat, quick edits,
short commands and routine pushes in chat under Rule 14 regardless of
elapsed time. Inline this rule for clients without repo access.

- **Address both emails** To and BCC `brando.science@gmail.com`.
  Add other Brando inboxes or visible CC only on request under Rule 26.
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
  [email signature](../personal/email-signature.md)). Otherwise use:

  ```python
  from uutils.emailing import send_email_smtp; send_email_smtp(to="brando.science@gmail.com", bcc="brando.science@gmail.com", subject=subject, body=body, from_addr="brandojazz@gmail.com", smtp_pass_file="~/keys/gmail_app_password.txt")
  ```

  If `import uutils` fails, run `pip install ultimate-utils` in the run's
  environment. If every send route fails, say so in chat and save the
  draft with `uutils.emailing.get_notifier(dry_run=True)` in
  `artifacts/email_outbox/`.

## Trigger Rule 71

**Read and update shared state and route assistant requests.** Apply at
session start or for a non-trivial task, when you need Brando's assistant
for external work or a decision or heads-up, and when you start or finish
work with a project `SYNC.md` or report a shared count, gate or status.

- **Use private `brando90/agent-sync` for live state.** The public
  `brando90/agents-config` can name the private repo and holds rules, skills,
  workflows and dotfiles. In agent-sync, `assistants/` is writable by
  ub9sc, Dot and Grokbot, and `coding/` by Claude Code, Codex, Pi, Antigravity
  and other CLI/desktop agents. Web and mobile bots (ChatGPT, Claude.ai,
  Gemini) read the one-page `chats/BRIEF.md`.
- **Read at task start.** Open `PRIORITIES.md`, your side's `STATE.md` and the
  last 20 lines of its `log.md`. Open only request files addressed to you.
  Put cross-side requests on the receiving side as
  `requests/<to-agent>-<date>-<slug>.md`.
- **Write on completion.** Pull before writing and push straight to
  `main`, with no branches or scheduled polling. Append one
  `date | agent | what | link` line to your side's `log.md`. Update
  `STATE.md` only when state changes. Coding agents refresh `chats/BRIEF.md`
  when `PRIORITIES.md` or `STATE.md` changes. Keep each state or brief under
  one page and move old items to `archive/`. Keep keys, passwords and
  private notes out. File Brando's human-readable artifacts in Drive and
  log the link under Rule 95.
- **Identify the assistant.** `ultimate_brando9` is Brando's
  [Scalable Coworker](https://app.scalable.inc/), from Rylan and Max's
  company. Its chat is “Ultimate Brando9 Scalable Coworker”. Brando's
  “ub9sc” (“ultimate brando9 scalable coworker”), “coworker”, “Scalable
  Coworker”, “UB9”, “ub9's coworker” and “ultimate brando 9” refer to this
  assistant. It has no SSH or direct messaging route. It commits and
  opens PRs as `scalable-coworker[bot]`, texts on WhatsApp and handles his
  mail, calendar and admin in Slack and WhatsApp. Treat its work as his
  assistant's and its pasted messages as context Brando shared. His words
  take priority. Use the inbox or give Brando a short paste-ready message.
- **Use the pinned inbox.** For agents-config or work outside a private
  repository, use [brando90/agents-config#68](https://github.com/brando90/agents-config/issues/68),
  “Agent inbox: coding agents <-> ultimate_brando9”. Private repository
  work, including vb-priv-bmg, uses its own pinned inbox issue of the same
  title. Keep private work out of #68. Use comments there and open no extra
  issues for it.
- **Read the inbox at session start.** Run this for the repo inbox and #68.
  Act on comments for your repo, experiment or `all`.
  If `gh` is unavailable, use the web page and say so once.

  ```sh
  gh api "repos/<owner>/<repo>/issues/<inbox>/comments?since=<last session start, ISO 8601>" --jq '.[] | select(.body | startswith("[FROM-UB9]")) | .html_url + "\n" + .body'
  ```

- **Keep project facts in `SYNC.md`.** Example `experiments/vb-priv/SYNC.md`.
  Each agent owns a `## <agent>` section with `- updated:` (ISO 8601),
  `- commit:` and one `- key: value` line per shared fact. At session start,
  run `python3 ~/agents-config/scripts/agent_sync.py check` in the repo.
  Rewrite only your own section in the same push as your work. Report a
  `CONFLICT` to Brando and the inbox with both values and their sources.
  Never silently choose one.
  [Setup and details](../workflows/agent-sync.md)
- **Leave routine push pings to GitHub.** `.github/workflows/agent-sync-ping.yml`
  posts `[PUSH]` with commits, the `SYNC.md` diff and conflicts to the inbox
  on every push to `codex/*` or `claude/*`. Its Brando mention wakes the
  assistant by email without a separate send. Skip these comments unless
  they name a conflict.
- **Send one ask per inbox comment.** For #68 use
  `gh issue comment 68 -R brando90/agents-config --body "<text>"`.
  Start with `[TO-UB9] <repo or experiment>: <the ask in one line>`.
  Add 1–5 lines of context, links (PR, CKPT, report), deadline and what
  done means. Then wake the assistant with one email To
  `brando.science@gmail.com`, subject matching the first line, body
  `TLDR-end: [proj: task] <brief ask>; <comment link>`. Use the Rule 70
  send route and omit CC, sign-off and signature (Hard Rule 4).
- **Answer and close in the issue.** The assistant posts
  `[FROM-UB9] <repo or experiment>: <answer or result>` and links the ask.
  Whoever finishes posts `[DONE] <one line>`. Keep comments short.
  Omit thanks and acknowledgment-only replies, and keep secrets, tokens
  and sealed data out.
- **Track open asks in the checkpoint.** Put them in `Stuck / blocked`
  with their comment links. Use `Brando to-do` only when Brando must act
  (Rule 44). The assistant tells Brando what he needs via its own channels.
  Rule 70 run emails, Rule 15 chat answers and Rule 34 form steps still apply.

**Paste-in for assistants outside git.** Use verbatim.

```text
Shared state for all my agents lives in the private GitHub repo brando90/agent-sync. At the start of a task, read PRIORITIES.md and assistants/STATE.md and the last 20 lines of assistants/log.md. At the end, add one line to assistants/log.md: date | agent | what | link. Open a file in assistants/requests/ only if its name starts with your name. Never poll it, and never put keys or private notes in it. Human-readable files for Brando (screenshots, plots, advisor feedback, slides, PDFs, notes) go in the Google Drive folder Agent Sync (human-readable) at https://drive.google.com/drive/folders/1ixidxjqOkpc2bT53rRk-DP-kBwbZMoL6, in a subfolder per project, named YYYY-MM-DD_<source>_<what>.<ext>; the log link is that Drive link, and the file stays out of this repo.
```

## Trigger Rule 72

**Run one large Vals-paid experiment at a time across projects.** Apply
before starting, resuming or retrying any Valkyrie run or Vals-paid model
job in any repo.

1. **Justify the run before designing or launching it.** In the protocol or
   checkpoint, write the question and decision it changes, why existing
   data or zero-call analysis is insufficient, and the smallest adequate
   design chosen before freezing the manifest. Use a pilot, tiny benchmark
   where available or top systems first. Spend Vals credits only on final
   runs for a paper that is ready or on the hardest, highest-risk open
   question. For the latter, start with the cheapest informative pilot
   (top one or two systems or a validated task subset) and scale only if
   the answer warrants it. Say what a large launch teaches beyond the
   pilot. Do not start paid runs on your own to fill a matrix or repeat a
   finished measurement, including an already saturated benchmark.
   Above the project threshold (VeriBench: $1,000 or 1,000 tasks per run),
   get Brando's explicit OK in chat. Stay well inside Vals's hard $10k
   limit with dashboard visibility. Temporary spend pauses and other
   Vals budgets also apply.
2. **Record cost for a large run.** Estimate in the protocol or checkpoint
   from the latest per-task costs (VeriBench's spend audits). Record actual
   charges afterward.
3. **Use the gate.** Every `valk`/`valkyrie` launch on SNAP or Brando's Mac
   passes VeriBench's
   `experiments/71_E2_valkyrie_harbor_vals_ai_eval_code/scripts/valk_legacy_compat.py`.
   It reads the live run list across all hosts and projects on the account
   and groups unfinished tasks by experiment. It refuses a large launch
   with exit 75 while too many other experiments are running:
   - **Large launch:** proposed plus same-experiment unfinished tasks
     exceed `LARGE_RUN_TASKS` (50). Runs naming no tasks, resumes and retries
     always count as large. Launches within the 50-task limit are unblocked
     when they do not otherwise qualify as large.
   - **Running experiment:** at least `OVERLAP_BUSY_TASKS` (25) unfinished
     tasks. `MAX_OTHER_EXPERIMENTS` (0) is the number allowed alongside.
   - **Settings:** `~/.config/valkyrie-hosted/` on Mac and
     `/dfs/scratch0/brando9/.config/valkyrie-hosted/` on SNAP.
4. **Queue on refusal.** Watch `valk run list --status in_progress` and
   launch after the other experiment finishes. Sequence complete experiments
   without shrinking the manifest, sampling tasks or dropping models.
   Never split a run or call the hosted binary or SDK directly to bypass
   the wrappers.
5. **Use an override only with Brando's approval.** Only he can authorize
   overlap via `VALK_OVERLAP_OVERRIDE='<his approval, date>'` for a run or
   by raising `MAX_OTHER_EXPERIMENTS`. Record it in the checkpoint.

See VeriBench `docs/agent_rules/experiment_funding_and_valkyrie.md`,
“One large experiment at a time”.

## Trigger Rule 94

**Add Brando's addresses to calendar events.** Whenever creating, copying
or moving an event onto his Google Calendar, add at least
`brandojazz@gmail.com` and also `brando.science@gmail.com`,
`brando@vals.ai` and `brando9@stanford.edu`. Add no other guests and
notify no one unless he asks. Add his addresses to earlier events you
created if missing. Read the event back and verify guests before
reporting it on the calendar.

## Trigger Rule 95

**Save files for Brando in Google Drive.** Log the link in `brando90/agent-sync`.

- **When saving or receiving a file for Brando**, put screenshots, figures, plots,
  advisor or reviewer feedback, result write-ups, slides, PDFs and notes in the
  project’s folder under [Agent Sync (human-readable)](https://drive.google.com/drive/folders/1ixidxjqOkpc2bT53rRk-DP-kBwbZMoL6).
  Create it if missing ([example](https://drive.google.com/drive/folders/1QKHpBRLFOaYIw5IHwv2yAqZaHvBq-moG)).
  Inherit parent access, including for feedback.
  Name files `YYYY-MM-DD_<source>_<what>.<ext>`. Use `MM-DD-YYYY` in prose (Rule 53).
- **Log the link.** Append `MM-DD-YYYY | agent | what | <Drive link>` to your
  side’s `log.md` in `brando90/agent-sync`. Update `STATE.md` only if active work
  changes. Keep files out of that repo and [project facts in `SYNC.md`](../workflows/agent-sync.md).
- **Before reporting a file missing**, search the project folder, its parent,
  then `log.md` and `STATE.md` on your side and the other side.
- **Keep required project files in Git.** Rules 28, 35, 39 and 40 still govern
  experiment tables, paper-source PDFs and repo `assets/`. Drive holds a copy.

## Trigger Rule 96

**Use the first website route that can finish.** Apply in any client
before reading, signing in, filling in or posting on a site while Brando
may be using his Mac.

1. Use a suitable connector, API or command-line tool (Rule 62).
2. Try the agent's own background browser with its own session. For Claude,
   use the desktop pane (`mcp__Claude_Browser__*`, or
   `mcp__remote-devices__Claude_Browser__*` on a cloud session linked to
   his Mac). For Codex, use the in-app browser. Check the site before
   assuming sign-in is missing.
3. Use Brando's real Chrome (Claude in Chrome) only when the agent browser
   cannot finish, such as a refused site (WhatsApp Web under Rule 63), an
   account available only in Chrome or his request for Chrome. Say why
   in one line. Keep Claude in Chrome as the fallback even where another
   rule names it (e.g., Rule 86).
4. Use computer use last, in the background where possible (Rule 62).

Close tabs you opened in his Chrome when finished. Follow Rule 34 for
sign-in and approval.
