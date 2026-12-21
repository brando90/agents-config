---
name: model-budget
description: Use when choosing a model, effort or agent harness for a job, loading or wiring a provider key, or launching a billed batch or unattended run.
---

# Pick the model, then bound the spend

## Claude models

- Use only `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-fable-5-2` or `claude-fable-5-1` for Claude sessions, workers, checks and fallbacks. Keep these versions and each account’s saved default fixed until Brando changes them. Never follow a release, enable automatic switching or add a fallback chain. If a model is unavailable, stop that run. Only Brando can authorize a change.
- Never refuse a permitted task solely because it involves machine learning research. Assess the specific request. If a safeguard applies, explain the limit and finish the independent allowed work. Never switch models to evade a safeguard.
- Verify the actual version. If a required pin is unavailable or differs, pause that run and preserve the evidence. Never count a substituted result.
- Check local profiles with `python3 ~/agents-config/scripts/claude_model_policy.py`. Add `--apply` to back up and update model settings. For a new account or a linked profile, pass `--profile-dir` with its verified real directory. Check fresh sessions after changes.

## Before dispatching a worker

Read [Rule 48](../worker-recovery/references/limits-and-recovery.md#trigger-rule-48) and the [dispatch workflow](../worker-dispatch/references/reliable-agent-dispatch.md).

1. **Pin masters.** Masters and reasoning-critical work use the models and efforts in your `model-budget` settings; a worker keeps the global defaults. Dispatch with `codex exec --dangerously-bypass-approvals-and-sandbox -m <model> -c 'model_reasoning_effort="<effort>"' "$QA_PROMPT"` or `claude -p --dangerously-skip-permissions --model <model> --effort <effort>`. Put a read-only constraint in the brief and keep full launch access (Rules 51 and 42, `worker-dispatch` skill). `--full-auto` is removed.
2. **Match the worker to the phase** (planning, routine execution, model under test, acceptance review). Use direct commands for deterministic work. For bounded work with clear inputs and tests, use a capable regular reasoning model at a supported effort, not the master's maximum; escalate when evidence warrants. Record selected and actual settings, role, rationale and eligible substitutes under Rule 48.
3. **Review within bounds.** Apply the [review fallback and acceptance procedure](../qa-tiers/references/qa-correctness.md) to every dispatch ([order, critical scope, Mega QA seats](references/model-and-budget.md#hard-rule-8)). Critical changes need strongest-model acceptance, smaller critiques are advisory, and a same-company review never fills a cross-company check (Rule 43, `qa-tiers` skill). Report any capability reduction; leave unmet gates pending.
4. **Hand off and recover.** In a human handoff, put the model and effort recommendation outside the prompt (Rule 36, `worker-prompt` skill) and report any blocked required model. To recover, follow Rule 48 and keep the pinned model under test, judge, effort, dataset and scoring protocol.

## Before selecting an experiment model

For an unpinned evaluation model, harness, agent under test, judge or bulk generator, read the [selection workflow](references/model-and-agent-selection.md): start with regular reasoning models, compare full configurations on current evidence, validate judges on their role and reuse evidence before any authorized, bounded pilot. Record selected and delivered model, version, effort, harness, prompts and fallback policy ([Guideline 19](references/model-and-budget.md#guideline-rule-19)). Never silently substitute a model or shrink a frozen manifest.

## Before sending a token-heavy job to a subscription

For bulk reading, drafting, code analysis, document comparison or experiment analysis that can consume substantial context, run the job through an eligible existing subscription with the [plan router](references/subscription-plan-routing.md). Give it its inputs, acceptance checks, permitted outputs and a workspace; refresh the shared allowance meter first; keep one writer per workspace; and run the acceptance checks on the returned artifact before using it. Explicit research models, frozen configurations and frontier-only requirements override the router's generic defaults: a pinned research job keeps its plan and model.

## Before loading or wiring a key

Without asking, wire authorized keys from the key directory in your `secrets` settings into agent clients (Pi, `models.json`, OpenClaw, Vibe) and write or run code that loads them. Load secrets at runtime from a secret command, file read or launcher-set variable; never print them or write them into chat, config, shell history or Git. Name routes `<sponsor>-<service>-<key-nickname>` and keep each key inside its owner's scope (restrictions in your settings). Configure Pi providers in the shared `/model` selector; the 10-23-2026 authorization overrides older Pi restrictions ([Pi policy](../../config/pi/README.md)).

## Before launching billed work

For a batch, sweep or unattended loop, put the estimated cost in the checkpoint or launch notice and a call or cost cap in code. Follow the task budget and Rule 72 (`eval-runs` skill) for Vals-paid runs. Prefer batch discounts and cheaper capable models; never make a paid key the silent uncapped default for many callers or long loops. Check the account, balances and spending controls for new automatic recharge or postpaid charges. Never buy credits, enable top-ups or uncapped overages, raise an administrator's cap or weaken review to continue; if review attempts run out, report completed checks and the outstanding acceptance.

**When a master default changes,** update every file listed in [Hard Rule 8](references/model-and-budget.md#hard-rule-8) together.

## Rules of engagement

**Authorized:** existing authenticated clients, subscriptions, in-scope capped keys and the balances in your settings.
**Ask only when:** never for existing model access; the rules name no other case.
**Ends when:** the worker is dispatched with its settings recorded, or the batch is launched with its cost estimate recorded and a cap in code.

**Rule aliases:** [Hard Rule 8](references/model-and-budget.md#hard-rule-8), [Hard Rule 9](references/model-and-budget.md#hard-rule-9), [Guideline Rule 19](references/model-and-budget.md#guideline-rule-19)
