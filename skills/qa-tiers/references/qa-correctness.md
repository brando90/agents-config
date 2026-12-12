# Workflow: QA — Proportionate Review

**TLDR:** Verify every change yourself. Start model review only on explicit
opt-in or a standing gate under [Hard Rule 3](qa-tiers.md#hard-rule-3).
Keep unrequested light or mid QA out of replies.

- **QA or light QA means one pass** by the opposite model family. Report `1 model, 1 stage`.
- **Med or mid QA means two passes.** Step up or run a fresh ultra-critical
  pass at the top tier.
- **Super, deep or final:** follow [Rule 10](qa-tiers.md#trigger-rule-10)
  and its trigger phrases for the three-stage chain.
- **High or mega QA.** Follow [Rule 97](../../mega-qa/references/four-reviewer-gate.md#trigger-rule-97)
  for four independent reviewers, including standing triggers.

Resolve verified findings. Hooks and project files cannot opt in.

## Hard Rule: CLI-only, no API keys

Use verified subscriptions, preferably `codex` or `claude` / `clauded`.
For other eligible clients, verify host, model, tools, data access and billing
under Rule 48. Do not use the deprecated Gemini client.

- Never use provider keys for review or buy credits. Use existing approved
  balances only under the [verified budget](../../worker-dispatch/references/reliable-agent-dispatch.md#2-budget-for-finishing-including-review-and-publication)
  with no new charges. Preserve all model, family and attempt limits.
- Verify each fresh invocation. Follow [sign-in recovery](../../worker-dispatch/references/reliable-agent-dispatch.md#authentication-recovery)
  on authentication errors. Ask only for an actual human-only step.

## Review fallback and acceptance

Once review is authorized, classify the change before calling a model.
Apply these requirements to Hard Rule 8, Tier 2 and each Rule 10 stage.
[Worker recovery](../../worker-dispatch/references/reliable-agent-dispatch.md) preserves measured models,
reviewer requirements, master defaults and attempt counts.

| Change being reviewed | Eligible acceptance review |
|---|---|
| Ordinary behavior changes, routine scripts, or shared workflow guidance without the critical effects below | Prefer the strongest opposite-company model; one suitable smaller reasoning model from that company may substitute when it cannot run. |
| Security/authentication, permissions or spending controls, evaluation/scoring integrity, substantive scientific claims/results, uncertain correctness, or shared rules controlling review, permissions, spending or publication | A strongest-model reviewer is required. A smaller critic may inform the work but cannot approve it or fill a required stage. |
| Benchmark reference data (gold answers, labels, theorem statements, oracle outputs) | Trigger Rule 43: **both Claude and Codex at their strongest tier** must check each accepted change. A same-company fallback cannot waive this requirement. |

Every explicitly requested Rule 10 acceptance stage retains its strongest-model floor; use the critical fallback path even for an otherwise ordinary change. Trigger Rule 97 does not use this fallback to drop a provider: a missing seat stays missing and is not a pass.

Classify by consequences, not file extension: editing a security rule in Markdown is critical. If the boundary is uncertain, use the critical requirements. Mixed ordinary and critical changes inherit the critical requirements unless their review and acceptance can actually be separated. An explicit user-required reviewer/model/effort or other stricter project gate remains required; do not silently replace it. Reassess the classification when findings or fixes change the risk. A smaller review becomes advisory for newly critical scope; obtain the required acceptance review within the remaining original attempt budget, or leave acceptance pending.

**Keep plain and light QA independent.** Unless Brando names a reviewer, use the
opposite model family even during recovery. If no eligible opposite-family reviewer
can run, report the missing pass. A same-family review cannot fill it.

**Limit each required stage to three invocations.** Stop at the first eligible review.

1. **Primary.** Use the requested reviewer. Otherwise start opposite the
   builder with `gpt-6-astra` / `ultra` or `claude-fable-5-1` / `max`.
   Use the builder’s strongest model for an explicit self-review stage.
   Verify the response and its coverage.
2. **One additional attempt at that company.** Save partial edits and findings.
   Record the error and its scope. Fix a recoverable command, context or tool
   error and retry once. For ordinary changes only, an eligible smaller model
   on the same subscription may use this slot instead. Verify its exact identity,
   reasoning effort, tools and context. Use an actual review attempt for ambiguous
   quota errors. Skip this slot on confirmed account exhaustion, missing login
   or provider outage.
3. **One strongest eligible substitute.** Use a fresh context on another verified
   subscription, preferably opposite the builder. For critical work, go here
   directly after an unrecoverable failure if the required model and provider
   permit it. Third providers need verified capability and funding. An advisory
   critic counts against this budget and cannot satisfy critical acceptance.

**Stop on unmet requirements.** Without eligible acceptance, keep verification
and independent edits moving, hold publication and report the missing gate.
Resume attempts only on a relevant change such as a reset or repaired login,
or on explicit request. A defect report completes a review. Resolve it within
the requested stages. Never search for a passing verdict.

**Record evidence.** Report builder and reviewer identities, actual efforts,
acceptance or advisory roles, risk class, exact revision, fallback reasons,
failure scope, tests, coverage and pending gates. Check actual settings against
requirements. Unverified settings cannot meet a mandatory gate. A fresh review
at one company does not establish cross-company independence.

**Reconcile findings.** Give the reviewer the requirements, source, exact base
and diff, and test evidence before revealing the builder’s defense or earlier
reviews. Request counterexamples. Preserve the original revision. Mark each
finding fixed, rejected with evidence or unresolved. Verify fixes deterministically.
Allow brief clarification within the round. Never add an unrequested round or
let a later pass erase an unresolved issue.

## QA Tiers

**Tier 0/1 are ordinary verification and apply to every change. Plain or light QA (Tier 2a) and med or mid QA (Tier 2b) run only when Brando explicitly requests them.** Mega QA (Trigger Rule 97) also runs on the standing occasions in that rule. The lists below say what each tier does. They are never a license to start light or mid QA unrequested, and never a prompt to mention those tiers when he has not asked (Brando, 09-16-2026).

### Tier 0 — trivial

Use for typo fixes, comment-only edits, one-line formatting fixes, or no-op file moves. Review the diff and stop.

### Tier 1 — lightweight deterministic QA

Use for routine prose polish, paper wording edits, README/doc edits, markdown-only logs, and small config-doc updates that do not change behavior or shared policy.

Required checks:
- Self-review the diff against the user's request.
- Run `git diff --check`.
- Run the relevant deterministic check: LaTeX compile/render for `.tex`, link/path grep for docs, targeted grep for banned/risky phrases, or formatting/lint checks if available.

Do not dispatch a fallback model reviewer for Tier 1 just because another reviewer stalled. If a previous model QA stalls during routine writing polish, kill it, record that it was skipped, and finish with deterministic checks.

### Tier 2 — Default QA or light QA (one pass) and med or mid QA (two passes)

Use when changes affect code behavior, scripts, infra/auth, packaging/deployment, data/results, experiments, generated artifacts, nontrivial shared workflows/rules, or paper claims/numbers/tables/citations/experimental conclusions. Also use Tier 2 when the agent is uncertain about scientific or behavioral correctness.

- **QA or light QA means one pass.** For `qa`, `do QA`, `do the QA`, `QA it`, `light QA`,
  `[qa]` or `[light-qa]`, use the opposite model family unless Brando names a reviewer.
  Claude reviews Codex’s work and Codex reviews Claude’s. Apply verified fixes, run
  deterministic checks and stop. Report `1 model, 1 stage` and the actual reviewer.
- **Med or mid QA means two passes.** Use this tier for `med QA`, `medium QA`, `mid QA`,
  `[med-qa]` or `[mid-qa]`.
  - Run **Stage 1** with the requested reviewer/model (or default opposite-company reviewer), apply/reconcile fixes cleanly, then run **Stage 2** by stepping up **one tier smarter** — either a stronger model or higher thinking effort (for example, `mid qa` or `mid qa with agy carbon high orchestrator orch` steps Stage 2 up to a higher-tier model/effort). When invoking `agy -p` for QA or batch evals, **omit `--new-project`** — `agy -p` already creates a fresh conversation under `default-cli-project`, whereas `--new-project` leaks permanent empty duplicate entries into the Antigravity Desktop GUI project sidebar.
  - **Already at the highest model AND highest thinking effort:** still run **2 stages** (a fresh-context second pass at that top tier) and explicitly instruct Stage 2 in `$QA_PROMPT` to **think very, very critically** and try to break every claim, invariant, number, edge case, and citation.
  - Apply Stage 2's verified findings cleanly and verify deterministically before reporting done.

On repos with substantial source code, Tier 2 reviewers also run the structural checks defined in [`~/agents-config/skills/qa-tiers/references/qa-structural.md`](qa-structural.md). On markdown-only or config-only repos, structural checks are skipped, but correctness and consistency review still apply.

**Stay within the requested tier.** A model or effort choice does not add passes.
Apply fixes and verify them deterministically within that budget. Use the
[full trigger list](qa-tiers.md#hard-rule-3) for routing.

### Tier 3 — High or mega QA

**High or mega QA means four independent reviewers.** Follow
[Rule 97](../../mega-qa/references/four-reviewer-gate.md#trigger-rule-97) and the
[Mega QA skill](../../mega-qa/SKILL.md) for `high QA`, `mega QA`, `[high-qa]`,
`[mega-qa]`, other Rule 97 aliases and its standing gates. Use clean worktrees of
one commit. A hook cannot request review.

The **3-stage chain** in the next section runs only when Brando says "super QA", "extra careful QA", "deep QA", "final QA", "pre-arXiv QA", or "pre-submission QA". It is not what "mega QA" means, and it does not run on merge, from a file-path heuristic, from a project hook, or because the moment feels high-stakes.

### Paper-writing rule of thumb

Routine wording/style edits are Tier 1. Escalate to Tier 2 only if the edit changes a factual claim, headline framing, theorem/proof status, dataset/result number, citation support, table/figure content, or final/pre-submission readiness. Uncertainty about taste stays Tier 1; uncertainty about truth goes Tier 2.

## How to Dispatch

Use this section only for Tier 2 or Tier 3. Tier 1 uses deterministic checks, not model dispatch.

### Step 1: Define the review prompt

Set `QA_BASE` to the task's original base commit and `QA_PATHS` to its explicitly owned paths before constructing the prompt. Keep that base fixed across attempts and stages, including reviews after publication; current `HEAD` or `main` may already contain the implementation.

```bash
QA_PROMPT="Review the complete change from original base $QA_BASE to the current
working tree within these owned paths: $QA_PATHS. Include committed and
uncommitted changes, plus new files in scope; do not review only the latest
commit or the diff against HEAD.

CORRECTNESS: Flag and fix critical and major issues — logic errors, missing
edge cases, incorrect behavior, inconsistencies with project agent docs
(for example ~/your-project/docs/agent-docs/, if present).

STRUCTURAL (skip for markdown-only repos): Check for god functions (CC > 10
or >60 lines), structural duplication, verbose anti-patterns (single-use vars,
identity wrappers, defensive checks for impossible states, 3+ nesting,
if/elif ladders, dead code). Fix what you find. Preserve public interfaces.
Run tests after each change — revert and skip if tests break.

You are empowered to fix issues directly. Apply minimal fixes only.

End with exactly:
VERDICT: PASS | FAIL | FIXED
CRITICAL_ISSUES: [count]
MAJOR_ISSUES: [count]
FIXES_APPLIED: [count]
STRUCTURAL: PASS | IMPROVED | SKIP
SUMMARY: [1-2 sentences]
If everything looks correct, use PASS with all counts 0.

TL;DR: Review correctness and structure, apply minimal necessary fixes,
verify them deterministically, and return the verdict block above."
```

### Step 2: Dispatch the reviewer

Choose the next eligible invocation with [Review fallback and acceptance](#review-fallback-and-acceptance); these are primary commands, **not an automatic shell fallback chain**. Inspect model errors and review findings separately.

```bash
# If Claude Code built the change, start with Codex:
codex exec --approve-for-me -m gpt-6-astra -c 'model_reasoning_effort="ultra"' "$QA_PROMPT"

# If Codex built the change, start with Claude Code:
clauded --model claude-fable-5-1 --effort max -p "$QA_PROMPT"
```

Pass any selected smaller model and its supported effort explicitly using the same client flags; record the actual model and why it is eligible. Do not change global configuration for a one-stage fallback.

For unattended review runs in a trusted isolated environment:
- Codex reviewer: `codex exec --approve-for-me -m gpt-6-astra -c 'model_reasoning_effort="ultra"'`
- Claude Code reviewer: `clauded --model claude-fable-5-1 --effort max -p` (alias for `claude --dangerously-skip-permissions`)

If skip-permissions mode is not appropriate for your environment, do not treat
Claude Code as an unattended reviewer; run the same prompt in interactive
`claude` instead.

**Close stdin and confirm progress.** `codex exec` appends standard input to the prompt whenever stdin is not a terminal. A reviewer launched from a background or automation shell therefore waits forever at "Reading additional input from stdin…". Redirect it: `codex exec … "$QA_PROMPT" < /dev/null`. Within a few minutes of launch, confirm that the run is actually progressing (its log shows the model banner and growing output), not merely started.

**A gating review is not a stopping point.** When the QA round gates a step the user already authorized (landing, merge, dispatch or publication), keep an armed completion watch while it runs. When it closes, apply the fixes, rerun the deterministic checks and continue straight into that step in the same flow, without asking again (Trigger Rule 57). Brando, 10-07-2026: "go dispatch it to snap once qa is done (this should be the default...no?)".

### Only one company is available

A fresh strongest-model review from that company is allowed when the acceptance requirements permit it. Report the missing company diversity. This does not satisfy Trigger Rule 43 or an explicit required cross-company/model gate. Follow the same attempt budget; do not restart the budget by relabeling a failed run as self-review.

Do not turn Tier 1 writing polish into model QA; it already includes self-review and deterministic checks.

---

## Reviewer Rules

The reviewer MUST follow these principles:

1. **Fix, don't rewrite.** If the code works but could be "better", leave it alone. Only fix things that are wrong.
2. **Minimal changes only.** A 2-line fix is better than a 50-line refactor that happens to also fix the bug.
3. **Don't overcomplicate what was already committed.** Even if the original approach was suboptimal, if it's correct and simple, keep it.
4. **Correctness over elegance.** Always.
5. **If unsure, leave it and flag it** rather than making a speculative change.
6. **You are empowered to fix issues within your assigned ownership.** Record each finding and its evidence before making a minimal fix; when assigned a read-only review, report it for the builder to fix. The builder checks the resulting diff and verifies the fix.

---

## Verdict Format

The reviewer produces one verdict covering both correctness and structural quality:

```
VERDICT: PASS | FAIL | FIXED
CRITICAL_ISSUES: [count]
MAJOR_ISSUES: [count]
FIXES_APPLIED: [count]
STRUCTURAL: PASS | IMPROVED | SKIP
SUMMARY: [1-2 sentences]
```

- **PASS** — no issues found. Code is correct and structurally healthy.
- **FIXED** — found issues, applied minimal fixes. All fixes described in summary.
- **FAIL** — found unresolved issues. The builder may fix and verify them within the existing round; escalate when they cannot be resolved or an acceptance gate remains unmet.

Do not omit this block, even on PASS. The caller should relay it in the final
QA summary.

---

## Rule 10 chain — Sequential Multi-Model Chain

> **Trigger:** Brando himself says "super QA", "extra careful QA", "deep QA",
> "final QA", "pre-arXiv QA", or "pre-submission QA". The words "high QA", "mega QA" and
> "mega^2 QA" are Trigger Rule 97, not this chain. This chain is **manual-only**
> — it never runs automatically and an agent never selects it: not on
> `git push`/merge to `main`, not from file-path heuristics, not from a project
> QA-gate hook, and not from an agent's own judgment that the moment is
> high-stakes. A push-gate hook must not start it (Hard Rule 3).

When Brando invokes it, run all available models **sequentially**. Each model
does full QA (correctness + structural, with authority to fix), then the next
model reviews the improved code. No parallel writes, no aggregation — just a
chain.

### Chain order

The builder reviews in the **middle** (it knows the code intent best and can
verify the first reviewer's changes). Default is 3 stages, **Claude + Codex**. September 11 provider recovery permits only substitutes eligible under the canonical procedure, preserving explicitly required families and capability floors. The default has one independent reviewer, then the builder/self
review, then the non-builder CLI again **in a fresh context** as the final
clean-eyes pass. If a CLI is unavailable, the per-stage fallback applies
(use the canonical selection procedure and preserve required acceptance gates). If
the user requests more rounds, cycle the chain in fresh contexts.

| Builder | Chain (default 3 stages) |
|---|---|
| CC built | Codex → **CC** → Codex (fresh context) |
| Codex built | CC → **Codex** → CC (fresh context) |

### How to run

```bash
# Example: CC built the code

# Stage 1: dispatch Codex as first independent reviewer
codex exec --approve-for-me -m gpt-6-astra -c 'model_reasoning_effort="ultra"' "$QA_PROMPT"

# Stage 2: CC (the builder) reviews Codex's changes — knows the intent best
# Run the QA prompt inline (self-review with best model)
```

Each reviewer uses the same `$QA_PROMPT` from Step 1 above. Each one sees the
code as improved by the previous reviewer.

### Configuring rounds

Default is **3 stages** with Codex and Claude Code (see Chain order above).
The user can request more rounds ("super QA xN"); cycle the chain, using a
fresh context each time.

- If CC built: "super QA" → Codex → CC → Codex (3 stages)
- If CC built: "super QA x2" → the chain twice (6 stages)
- If Codex built: swap CC and Codex positions in the examples above.

Each stage uses the same QA prompt and verdict format. The final report includes
the last reviewer's verdict, resolution of earlier material findings, and the
state of all required acceptance gates.

### Per-stage fallback

Apply [Review fallback and acceptance](#review-fallback-and-acceptance) separately to each requested stage. A successful eligible substitute completes that stage; a failed invocation or advisory critique does not. Complete the requested number of stages only while eligible subscription reviewers can run, and report missing diversity or incomplete stages explicitly. Repeated strongest-model self-review is permitted only where the task's acceptance rules permit it; it cannot satisfy a mandatory other-company check. Do not add stages merely because a fallback occurred.

### When Brando typically invokes it

These are moments **Brando** may choose to type one of this chain's phrases.
They are context for him, never justification for an agent to start the chain
itself. Before a non-trivial merge, research result, or paper claim, run
Mega QA (Trigger Rule 97), not this chain:

- End of work day / before sleep — let it run overnight
- After a long stack of commits on `main`
- Reviewing the overall state of a repo (not just the latest changes)

### Verdict

The last reviewer returns the standard verdict. The builder reports acceptance
only after all material findings are resolved, required checks pass, and the
company/model requirements are met. A later PASS cannot overwrite an earlier
unresolved issue or a missing mandatory review.

---

## When to Skip Review

- By default: light QA, mid QA, and the Rule 10 chain do not run unless Brando requests them (Hard Rule 3). Mega QA runs when Trigger Rule 97 says so. Deterministic checks still apply to every change.
- Even when QA was requested for a batch of work, typo fixes, comment-only edits and strictly nonbehavioral configuration edits may stay at Tier 0/1.
- Benchmark reference (gold) data keeps its separate both-family acceptance (Trigger Rule 43) regardless.
- User explicitly says "skip review" or "no QA."
- The task was itself a review task (don't recurse — reviewers don't dispatch reviewers).

---

## When Human Review is Still Needed

- Reviewer returns FAIL with **critical** findings the builder cannot fix (a FAIL whose findings
  the builder CAN fix is closed by fixing them + deterministic verification — see Round budget;
  it does not by itself demand a human or another review round).
- Changes touch security-critical code (auth, secrets, permissions).
- Changes modify evaluation metrics or scoring logic.
- Merging to main or a shared branch requires existing user authorization;
  Trigger Rule 46 supplies standing authorization for remote-worker landings
  once its review and merge requirements pass. Follow an explicit instruction
  to leave work unmerged or unpushed.
