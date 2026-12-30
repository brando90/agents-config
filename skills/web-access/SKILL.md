---
name: web-access
description: Use when opening a website, signing in, filling a form, verifying a venue requirement, or a connector or tool fails.
---

# Reach a site by the first route that finishes

**For WhatsApp,** follow [Rule 63](../devices/references/devices.md#trigger-rule-63)
before opening a browser. Muse and Mistral Vibe use the linked Mac app only.
Skip all browser routes for them. Stop at a login prompt.

**Before reading, signing in, filling in or posting on a site** while Brando may be
using his Mac, take the first route that can finish:
1. A suitable connector, API or command-line tool.
2. The agent's own background browser and session: Claude's desktop pane
   (`mcp__Claude_Browser__*`, or `mcp__remote-devices__Claude_Browser__*` on a cloud
   session linked to his Mac) or Codex's in-app browser. Check the site before assuming
   sign-in is missing.
3. His real Chrome (Claude in Chrome) only if step 2 cannot finish: a refused site such
   as WhatsApp Web (Rule 63, `devices` skill), an account only in Chrome, or his request.
   Say why in one line. It stays the fallback even where another rule names it (e.g.
   Rule 86, `claude-app-session-sync` skill).
4. Computer use last, in the background where possible; say why first and keep active
   input and required confirmations. Close tabs you opened in his Chrome.

**When a tool, service or command is unfamiliar, failing or uncertain, or Brando gives
documentation,** investigate before declaring a blocker with the
[broad-investigation workflow](../broad-investigation/references/broad-investigation.md): open every link
given, resolve discoverable facts yourself, never fabricate missing content. For Vals use
the [Valkyrie workflow](../valkyrie/references/valkyrie.md); on another authorized host,
[verified-host bootstrap](../verified-host-bootstrap/references/verified-host-bootstrap.md). Keep private data
out of searches and published evidence; honor spending, access, experiment-setting and
ownership limits.

**When driving a form, submission or booking** (Cowork, Claude in Chrome, computer use):
1. Do every mechanical step: navigate, fill, attach files (drive the picker or set the
   file input), prepare the preview; check sign-in silently. Rebuild a built file, or
   verify it postdates the latest source commit, before uploading it.
2. Finish the form and review screen, then batch every open question into one final
   checkpoint. A click, or a clear reply about the pending action, approves that
   agreement and action.
3. After approval, never require another click, special wording, a separate submit
   command or a second confirmation; respect tool and platform requirements. Name an
   unautomatable step (an undriveable native dialog) as the blocker.
4. Inline this rule verbatim in prompts and runbooks for such flows and state that no
   external rules file exists: those sessions generally lack `~/agents-config`.

**When a site challenges for sign-in on a user-authorized account task,** finish it with
authorized tools and no permission question:
- Use the saved login from the password manager by autofill or clipboard, only the
  needed item; never export a vault.
- Answer only the current challenge, from connected email, Google Messages or an
  authenticator; verify source, service, recipient and freshness. Email access gives no
  Google Messages access. After login verify the account and page.
- Never print, quote, forward or persist passwords, codes or sign-in links.
- Escalate only a real dependency (vault unlock, Touch ID, security key). Never bypass
  verification or change credentials; avoid repeated code requests.
- Sign-in authorizes no new purchase, payment, message, submission or legally binding
  attestation; apply the form steps above to the final action.
- Stanford Duo codes, the Duo portal's no-SMS exception and Google Messages on the Mac:
  [sign-in steps](references/web.md#authorized-sign-in-and-verification-codes); sender
  numbers and the Messages page are in your `web-access` settings.

**For a venue requirement,** follow the [venue-status check](references/web.md#venue-requirement-verification)
before editing and through the final readback. Quote the reloaded status with its link
and time; a saved profile field does not prove the requirement passed.

## Rules of engagement

**Authorized:** routine sign-in, form filling and reversible fixes.
**Ask only when:** the final checkpoint needs approval or a step is human-only.
**Ends when:** the submission is verified.

**Rule aliases:** [Trigger Rule 34](references/web.md#trigger-rule-34), [Trigger Rule 62](references/web.md#trigger-rule-62), [Trigger Rule 96](references/web.md#trigger-rule-96)
