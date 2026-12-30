# Browser, sign-in and connectors

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/web-access/references/web.md>

**TLDR:** Full rule text for the `web-access` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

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

### Venue requirement verification

**Verify the venue's own status row.** Apply when fixing a profile, identifier,
registration or submission requirement. Keep private requirement text and account
details in the authorized task record, outside this public repository.

1. **Record the requirement before editing.** Copy the venue's exact wording and
   status-page link into the task. Use that status row as the completion criterion.
2. **Reload and quote the result.** After the edit, open the row, reload it and
   record its exact text with the observation time and time zone. Keep a screenshot
   or pasted text as proof. "Saved" alone does not confirm the venue's requirement.
3. **Resolve an incomplete result.** Wait a few minutes and reload. If incomplete,
   reread the venue's field instructions and try another supported route, such as
   its help page or an authorized support request, before handing back. Respect
   rate limits, access controls and approval requirements for messages.
4. **Hand back an inaccessible row once.** If no supported route opens it, give
   Brando the exact link and the single status item he must check. State the access
   error. Never delegate it vaguely as "have someone else recheck" or claim it passed.

For an external identifier, also read the saved profile link's target and compare
the identifier and name on its public record. In the result, give one line per
requirement: link, quoted status and observation time. Distinguish the time you
reloaded the page from the venue's own data-update time. Confirm only the specific
requirement the row proves; unrelated provisional states remain separate.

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

## Trigger Rule 62

**Investigate tools and services before declaring a blocker.** Apply when a
tool, service, integration or command is unfamiliar, failing or uncertain,
or when the user supplies relevant documentation. Read the
[broad-investigation workflow](../../broad-investigation/references/broad-investigation.md).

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
  [Valkyrie documentation and diagnosis](../../valkyrie/references/valkyrie.md).
  When another authorized host works, follow
  [verified-host bootstrap](../../verified-host-bootstrap/references/verified-host-bootstrap.md).
  Prefer SNAP for private distribution, compare source, packet and
  destination freshness, retain verified laptop replicas, and install
  and verify each host independently.

Keep private data, including private Vals information, out of searches and
published evidence. Honor spending, access, experiment settings and ownership
limits.

## Trigger Rule 96

**For WhatsApp,** follow [Rule 63](../../devices/references/devices.md#trigger-rule-63)
before trying any route. Muse and Mistral Vibe must use the linked Mac app
only and skip the website steps below. Do not initiate or retry pairing.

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
