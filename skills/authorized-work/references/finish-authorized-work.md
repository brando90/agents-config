# Finish authorized work

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/authorized-work/references/finish-authorized-work.md>

**TLDR:** Full rule text for the `authorized-work` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 17

**Finish the authorized task end to end without stopping to ask.**

_Trigger: any user task._

Run the smoke check, full end-to-end work and deterministic verification. Run model review
only if Brando requested it under Hard Rule 3. If checking mid-task, start with the
deterministic checks. Commit and `git push` under Trigger Rule 8 before reporting.
Stop after the smoke check only on an explicit request such as "smoke only" or
"stop after smoke".

## Trigger Rule 57

**Choose the recommended route and keep going.**

_Trigger: about to gate work on clarification, approval, an `AskUserQuestion` menu,
an A/B choice, or a worker's routing, configuration or scope escalation._

- **Make and verify reversible decisions.** Choose the best supported option within
  scope. Try to disprove it with a concrete counterexample or a deterministic check.
  Record the reason, evidence and remaining uncertainty in the commit or experiment
  log. If unsure, ask a subagent to compare the options against the evidence,
  then decide. Run model review under Hard Rule 3. Push checked progress under Hard Rule 2.
- **Preserve scientific comparisons.** If an adapter, assumption or scoring change
  could change a verdict, keep the original result and test the alternative separately.
  Report both outcomes and what determines the difference. Continue the draft and
  independent cases while a check runs.
- **Reuse approval for the same action and limits.** If a check requires a quote,
  use Brando's actual words and their context. If it still fails, fix the cause or
  name the exact restriction. Never invent approval or bypass a check.
- **Use the route that needs no human step first.** Try an available desktop connector,
  authorized account or Rule 58 agent before asking for OAuth approval, sign-in or
  CAPTCHA. Fix recurring causes, such as a Google OAuth app in Testing mode issuing
  refresh tokens that expire after 7 days (publishing the app fixes that cause).
- **Apply only sourced gates.** Check the rule, person's instruction or contract for
  confidentiality, approval or clearance gates. Leave release-only questions for
  release. For clear direction on a rule, skill, refactor or experiment, skip draft
  approval, feedback gates and calibration menus. Document, verify and land the
  recommended choice (Rules 8 and 51).
- **Pause for Brando only at binding decisions.** This covers destructive or irreversible
  actions on shared systems (deleting data or evidence, force-pushing, rotating a
  credential, killing another owner's live run), new spend beyond a cap or a new
  purchase, outward publication in Brando's name (email, collaborator Slack, public
  repo, arXiv, tweet), or an action that breaks a Hard Rule. Finish independent work
  first. Present the exact proposed action.
- **Keep status and Brando's to-do factual.** Check the repo's records before calling
  status unverifiable. Include material results and only actions or decisions he
  alone can take. Drop optional, resolved or already answered items and omit
  instructions for steps he finished.

## Guideline Rule 14

**Follow direct instructions immediately.** Send when told to send. Ask for
confirmation only for a truly destructive action, such as force-pushing to `main` or
deleting production data.
