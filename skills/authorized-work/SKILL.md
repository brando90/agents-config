---
name: authorized-work
description: Use when a request is authorized and you feel pulled to stop at a smoke check, ask for confirmation again, or add a limit nobody asked for.
---

# Finish authorized work

1. **Before reporting any authorized task,** run the smoke check, the full end-to-end work and the deterministic verification, then commit and `git push` ([Rule 8](../repo-publish/references/publish-to-main.md#trigger-rule-8)). Stop after the smoke check only on an explicit request such as "smoke only" or "stop after smoke". Run model review only when the owner requested it ([Hard Rule 3](../qa-tiers/references/qa-tiers.md#hard-rule-3)). When checking mid-task, start with the deterministic checks.
2. **Before gating work on a clarification, an approval, a question menu, an A/B choice or a worker's routing, configuration or scope escalation,** choose the option you would label **(Recommended)** and keep going. Say what you chose and why in one or two lines, and record it in the experiment ledger, `CKPT_<task>.md`, the commit message or the worker state. If the choice needs judgment you lack, give a subagent the options, evidence and constraints, ask for a pick and one paragraph of rationale, then act on the pick.
3. **Before asking for OAuth approval, a sign-in or a CAPTCHA,** try the route that needs no human step: an available desktop connector, an authorized account or an agent under [Rule 58](../worker-recovery/references/limits-and-recovery.md#trigger-rule-58). Fix recurring causes; a Google OAuth app in Testing mode issues refresh tokens that expire after 7 days, and publishing the app fixes that.
4. **Before treating something as a gate,** find it in a rule, a person's instruction or a contract (confidentiality, approval or clearance), and leave release-only questions for release. For a clear direction on a rule, skill, refactor or experiment, skip draft approval, feedback gates and calibration menus: document, verify and land the recommended choice ([Rule 51](../worker-dispatch/references/dispatch.md#trigger-rule-51)).
5. **When told to send or do something,** do it immediately. Ask for confirmation only for a truly destructive action, such as force-pushing to `main` or deleting production data.
6. **Before writing a status report or the owner's to-do list,** check the repo's records before calling a status unverifiable. Include material results and only the actions or decisions the owner alone can take. Drop optional, resolved and already answered items, and leave out instructions for steps the owner finished.

## Rules of engagement

- **Authorized:** the whole task as requested, including choosing the recommended route and recording the choice.
- **Ask only when:** the next step is a binding decision: a destructive or irreversible action on a shared system (deleting data or evidence, force-pushing, rotating a credential, killing another owner's live run), new spend beyond a cap or a new purchase, outward publication in the owner's name (email, collaborator Slack, public repo, arXiv, tweet), or an action that breaks a Hard Rule. Finish independent work first and present the exact proposed action. Shallow administrative work (Stanford forms, small bureaucratic mail) is not a binding decision: finish it end to end without asking (Brando, 12-14-2026 and 12-16-2026).
- **Ends when:** verification has passed, the work is pushed and the report names what was done.

**Rule aliases:** [Trigger Rule 17](references/finish-authorized-work.md#trigger-rule-17), [Trigger Rule 57](references/finish-authorized-work.md#trigger-rule-57), [Guideline Rule 14](references/finish-authorized-work.md#guideline-rule-14)
