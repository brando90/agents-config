---
name: qa-tiers
description: Use when Brando asks for QA at any tier, including super-careful, final or pre-submission review, or when a change touches benchmark reference answers.
---

# Run QA at the tier Brando named

**Default to light QA when asked for QA.** This includes papers, results, shared rules and merges. Increase the tier only on explicit request. If Brando narrows the tier, reuse a matching review of the current work and cancel unneeded review reminders. Keep the separate benchmark reference check below.

**Before any model review,** find the tier in Brando's request, runbook, commit tag or opt-in flag, and match the full phrase before bare `QA`. A model or effort setting never changes the pass count: `QA with Opus at max effort` is one pass.

- **`QA`, `do QA`, `do the QA`, `QA it`, `light QA`, `[qa]`, `[light-qa]`:** one review by the opposite model family (Claude reviews Codex, Codex reviews Claude). Honor a reviewer Brando names. Apply verified fixes, check them deterministically and stop. Report `1 model, 1 stage`. Add no second review.
- **`med QA`, `medium QA`, `mid QA`, `[med-qa]`, `[mid-qa]`:** that pass, then a stronger model or higher effort after fixes. At maximum model and effort, use a fresh second context and ask it to think very, very critically.
- **`high QA`, `mega QA`, `[high-qa]`, `[mega-qa]` and their aliases:** load the `mega-qa` skill for four reviewers ([Rule 97](../mega-qa/references/four-reviewer-gate.md#trigger-rule-97)).
- **`super QA`, `extra careful QA`, `deep QA`, `final QA`, `pre-arXiv QA`, `pre-submission QA`:** three sequential reviews with the builder in the middle: Codex, Claude Code, Codex if Claude Code built it; reverse the order if Codex built it. Start non-builder passes in fresh contexts. Each reviewer checks correctness and structure with authority to fix, then hands its work on. Add rounds only if Brando asks.

## Otherwise verify deterministically

Review the diff and run `git diff --check` and the relevant tests, compiles, renders or searches. Leave model QA out of replies, checkpoints and commit messages. Project files, older rules, code, claims, pushes to `main`, end-of-day and perceived stakes never start or escalate model review. Push or merge gates (`.claude/settings.json`, `.claude/hooks/*`, `.git/hooks/*`, CI) stay silent unless Brando sets `<PROJ>_LIGHT_QA=1`, `<PROJ>_MID_QA=1`, `<PROJ>_MEGA_QA=1` or a tier commit tag. Fix a hook that blocks pushes by default.

## Run the reviewers

Dispatch through approved, locally logged-in command-line clients on cached subscription or OAuth credentials; prefer Claude and Codex. Never use `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY` or the deprecated Gemini CLI for a review. Follow the [QA workflow](references/qa-correctness.md) and its [structural checks](references/qa-structural.md).

**When a stage's reviewer cannot run,** follow [Hard Rule 8](../model-budget/references/model-and-budget.md#hard-rule-8), [Rule 48](../worker-recovery/references/limits-and-recovery.md#trigger-rule-48) (it also allows other verified subscription clients) and the workflow's review fallback. Keep required strongest-model stages and cross-company checks; advisory passes cannot fill them. If no eligible reviewer can run, stop and report the incomplete stage. Verify acceptance from the actual review.

## Benchmark reference edits

**Before landing an edit** to benchmark reference data (creating, repairing, relabeling, re-proving or reviewing gold solutions, specifications, theorem statements, labels or oracle outputs), have the other family review or independently reproduce it, both at the strongest models in your `model-budget` settings. Record both actual model identifiers and who produced and checked each edit ([Guideline 19](../model-budget/references/model-and-budget.md#guideline-rule-19)). This gate holds without any QA tier.

**When one family is quota-blocked,** use Hard Rule 8's CLI fallback to propose edits or compile, keep acceptance pending until the missing family checks, and record the wait in `results.md`. Agents under test, judges and bulk generation follow Hard Rule 8 and Guideline 19.

**For a new reference set,** start with a two-family design; the repair driver in your `qa-tiers` settings is a starting point ([details](references/qa-tiers.md#trigger-rule-43)).

## Rules of engagement

**Authorized:** the named tier's reviewers, their verified fixes and checks on them.
**Ask only when:** the rules name no case.
**Ends when:** the last stage has run with acceptance verified, or a stage is reported incomplete. A reference edit lands only with both top-tier sign-offs recorded.

**Rule aliases:** [Hard Rule 3](references/qa-tiers.md#hard-rule-3), [Trigger Rule 10](references/qa-tiers.md#trigger-rule-10), [Trigger Rule 43](references/qa-tiers.md#trigger-rule-43)
