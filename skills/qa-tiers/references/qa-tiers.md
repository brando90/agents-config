# QA tiers and gates

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/qa-tiers/references/qa-tiers.md>

**TLDR:** Full rule text for the `qa-tiers` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Hard Rule 3

**Run model quality assurance (QA) only at Brando's authorized tier.** Use his explicit
request, runbook, commit tag, or opt-in flag. Default to light QA when asked for QA,
including papers, research results, shared rules and merges. Only an explicit higher tier
adds passes. If Brando narrows a review, count a matching pass on the current work,
stop unneeded review reminders and finish without waiting for extra reviewers.

- **QA or light QA means one pass.** `QA`, `do QA`, `do the QA`, `QA it`, `light QA`,
  `[qa]` and `[light-qa]` all request one independent review by the opposite model
  family. Claude reviews Codex’s work and Codex reviews Claude’s. Honor a reviewer
  Brando names. Apply verified fixes, check them deterministically and stop. Report
  `1 model, 1 stage`. Do not add an automatic second review.
- **Med or mid QA means two passes.** `med QA`, `medium QA`, `mid QA`, `[med-qa]`
  and `[mid-qa]` request the first pass above, then a stronger model or higher effort
  after fixes. At maximum model and effort, use a fresh second context and ask it to
  think very, very critically.
- **High or mega QA means four independent reviewers.** Follow [Rule 97](../../mega-qa/references/four-reviewer-gate.md#trigger-rule-97)
  for `high QA`, `mega QA`, `[high-qa]`, `[mega-qa]` and its other aliases.
  Use [Rule 10](#trigger-rule-10) for its explicit three-stage phrases.

Match the full tier phrase before bare `QA`. A model or effort setting alone does
not change the pass count. For example, `QA with Opus at max effort` is one pass.

**Keep default verification deterministic.** Review the diff, run `git diff --check`,
and use relevant tests, compiles, renders or targeted searches. Leave model QA out
of replies, checkpoints and commit messages when unrequested. Project files, older
rules, code, claims, pushes to `main`, end-of-day and perceived stakes never start
or escalate model review.

**Keep push and merge gates opt-in.** Gates for `git push` or `gh pr merge` in
`.claude/settings.json`, `.claude/hooks/*`, `.git/hooks/*` or CI stay silent without
a Brando-set opt-in, such as
`<PROJ>_LIGHT_QA=1`, `<PROJ>_MID_QA=1`, `<PROJ>_MEGA_QA=1`, or an above commit tag.
Fix hooks that block pushes by default. Follow Rule 43 for benchmark references
independently of QA. Scientific pins and required reviewer families still bind.

**Use verified subscription clients.** Dispatch through approved, locally logged-in
command-line interfaces such as `codex` and `clauded`, with cached subscription or
OAuth credentials. Prefer Claude and Codex. Rule 48 permits other verified subscription
clients where the canonical review procedure allows them. Never use
`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`, or the deprecated Gemini CLI
to run a review. Follow the [QA tier procedure](qa-correctness.md) and
[structural checks](qa-structural.md).

## Trigger Rule 10

**Run three sequential reviews when Brando types an explicit trigger.** The phrases are
`super QA`, `extra careful QA`, `deep QA`, `final QA`, `pre-arXiv QA`, and
`pre-submission QA`. A `git push`, merge to `main`, file-path heuristic, hook or
agent judgment never starts this chain. High and mega QA route to [Rule 97](../../mega-qa/references/four-reviewer-gate.md#trigger-rule-97).
Follow [Hard Rule 3](#hard-rule-3) for plain, light and med QA.

1. **Put the builder in the middle.** If Claude Code built it, use Codex → Claude Code →
   Codex. If Codex built it, reverse the order. Start the non-builder passes in fresh
   contexts. The default chain has three stages. Cycle in fresh contexts only if Brando
   requests more rounds.
2. **Hand off improved code at each stage.** Each reviewer checks correctness and
   structure with authority to fix, then passes its work to the next reviewer. Follow
   the Rule 10 chain in the [QA workflow](qa-correctness.md).
3. **Apply fallback per stage.** Follow Hard Rule 8, Rule 48 and the canonical
   [review fallback procedure](qa-correctness.md#review-fallback-and-acceptance).
   Keep required strongest-model stages and cross-company checks, including Rule 43.
   Advisory passes cannot fill strongest-model stages. If no eligible reviewer can
   run, stop and report the incomplete stage. Verify acceptance from the actual review.

## Trigger Rule 43

**Verify each benchmark reference edit with top-tier Claude and Codex.** Apply this
when creating, repairing, relabeling, re-proving or reviewing reference data for any
benchmark, including gold solutions, specifications, theorem statements, labels and
oracle outputs. Use the strongest current models named in Hard Rule 8. Before landing,
have the second family review the edit or independently reproduce it. Record both
actual model identifiers and who produced and checked each edit (Guideline 19).

**Continue work when one family is quota-blocked.** Use Hard Rule 8's CLI
(command-line interface) fallback to propose edits or compile. Keep acceptance
pending until the missing family checks the edit, and record the wait in
`results.md`. Agents under test, evaluation judges and bulk generation still follow
Hard Rule 8 and Guideline 19 for experiment workloads.

**Use the VeriBench repair driver as a starting point.** See
`~/veribench/experiments/75_gold_sorry_closure/scripts/repair_gold_reference.sh`.
If it has yet to land on `main`, use `expt75-repair-driver` in a worktree you own.
The driver alternates provers (`PROVERS=codex,claude`) behind a mechanical guard.
The other model actively checks for errors, and the ledger attributes each edit.
See the adjacent `scripts/prompts/repair_prover.md` and `repair_reviewer.md`.
Any design that records both top-tier sign-offs for each landed edit qualifies.
Start new reference sets with a two-family design.
