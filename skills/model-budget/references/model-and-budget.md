# Model and budget requirements

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/model-budget/references/model-and-budget.md>

**TLDR:** Full rule text for the `model-budget` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Hard Rule 8

**Pin the strongest master models and choose workers by phase.** Use the configured
top models for masters and reasoning-critical work. Keep global defaults when
dispatching a worker. Before dispatch or recovery, read Rule 48 and the
[reliable dispatch workflow](../../worker-dispatch/references/reliable-agent-dispatch.md) for budgets,
verified handoff and cross-provider recovery.

- **Codex.** Pin `gpt-6-astra` with `model_reasoning_effort = "ultra"` in
  `~/.codex/config.toml`. Dispatch with the following command.

  ```bash
  codex exec --dangerously-bypass-approvals-and-sandbox -m gpt-6-astra -c 'model_reasoning_effort="ultra"' "$QA_PROMPT"
  ```

- **Claude Code.** Follow the [approved versions](../SKILL.md#claude-models).
  For master work, explicitly pin `claude-fable-5-1` at max effort.
  Keep [profile defaults](../../../claude-code-settings.json) separate. Use
  `claude-fable-5-1[1m]` for one-million-token context. Dispatch with the following command.

  ```bash
  claude -p --dangerously-skip-permissions --model claude-fable-5-1 --effort max
  ```

  Put any read-only review constraint in the brief and retain full launch access
  under Rule 51. `--full-auto` has been removed. Follow Rule 42 for unattended
  permissions and isolation.

**Select execution workers explicitly.** Distinguish planning, routine execution,
the model being measured and acceptance review. Use direct commands for deterministic
work. Choose a capable regular reasoning model and supported effort for bounded
implementation or research with clear inputs and tests. Keep the correctness standard
even with a detailed handoff. Escalate difficult decisions when the evidence warrants it.
Reserve subscription allowance for completion, review and publication. Avoid
defaulting every remote worker to the master's maximum effort. Record the
selected and actual settings, role, rationale and eligible substitutes under Rule 48.

**Follow the bounded review order.** Apply the canonical
[review fallback and acceptance procedure](../../qa-tiers/references/qa-correctness.md#review-fallback-and-acceptance)
to every dispatch, including its attempt budget and reporting fields. Prefer the
strongest opposite-company reviewer. For ordinary changes, try one suitable smaller
reasoning model from that company if the strongest model cannot run and the failure
is model-specific or its scope is unclear. Skip smaller models if the provider-wide
failure is established. If needed, use a fresh strongest eligible reviewer from the
builder's company under the canonical procedure. Report any capability reduction and
why the reviewer meets the task's needs. For Mega QA, use each provider's top setting
and keep a missing provider's seat open.

**Preserve acceptance requirements.** Critical changes require strongest-model
acceptance. Smaller critiques are advisory. Critical scope includes benchmark
references, evaluation or scoring integrity, security or authentication, permissions
or spending controls, substantive scientific claims or results, uncertain correctness,
and shared rules governing review, permissions, spending or publication. Explicitly
requested Mega QA acceptance stages retain the strongest-model requirement. Rule 43
requires both Claude and Codex at top tier for each accepted benchmark reference edit.
A same-company review cannot fill a required cross-company check. Leave unmet gates
pending and reconcile reviewer findings with requirements and deterministic checks.

**Select experiments by measured quality and total cost.** For new, unpinned
evaluation models, agents under test, judges and bulk generation, read the
[model-and-agent selection workflow](model-and-agent-selection.md).
Start with regular reasoning models. Use stronger or costlier systems when the role,
evidence or user warrants it. Record selected and actual model, effort, harness and
fallback policy. Validate judges on their role. Reference edits follow Rule 43.

**Recover execution under Rule 48.** Checkpoint, fence the old writer, transfer to
an eligible verified subscription client, verify continuation and notify. Preserve
the pinned model under test, judge, effort, dataset and scoring protocol. If eligible
executors run out, preserve state, notify and arrange a real bounded retry where possible.

**Recommend proportionate settings in human handoffs.** Put the model and effort
suggestion outside the prompt (Rule 36). Use regular models for small mechanical
edits when suitable and retain the strongest tier for critical review. Honor
explicit model requirements and report any blocked required model.

**Use existing authorized balances within the recorded budget.** Hard Rule 9 allows
authenticated command-line interfaces, subscriptions and capped in-scope provider keys.
Brando also authorizes his existing Codex and Cursor credits and approved
Google/Antigravity plan for authorized work. Verify the actual account, applicable
balances and spending controls, including protection from new automatic recharge or
postpaid charges. Check purchased balances separately from exhausted included allowances.
Never buy credits, enable top-ups or uncapped overages, raise an administrator's cap,
or weaken review to continue. If the bounded review attempts run out, report completed
checks and the outstanding acceptance requirement.

**Synchronize changed defaults.** Update this rule, `~/agents-config/CLAUDE.md`,
`~/agents-config/AGENTS.md`, the [QA workflow](../../qa-tiers/references/qa-correctness.md),
[Mac setup](../../../machine/macos-ai-apps/ai_agent_automatable_setup_codex_clauded.md),
[Claude settings template](../../../claude-code-settings.json), and `~/.codex/config.toml`
together. Summarize and link here from agent entry points.

## Hard Rule 9

**Use Brando's existing model access without asking.** Use authenticated clients and
subscriptions, wire authorized keys from `~/keys/` into agent clients such as Pi,
`models.json`, OpenClaw or Vibe, write provider application programming interface (API)
calls, and run scripts that load keys.

- **Configure Pi providers in the shared `/model` selector.** Separate profiles or
  launchers are optional. Use Brando's 10-23-2026 key authorization without repeated
  setup approvals. It takes precedence over older Pi restrictions.
  [Pi configuration and policy](../../../config/pi/README.md)
- **Load secrets at runtime.** Use a secret command, file read or launcher-set
  environment variable. Never print keys or write literal values into chat, config,
  shell history or Git. Apply Hard Rule 1.
- **Honor each owner's scope.** Name routes `<sponsor>-<service>-<key-nickname>`, such as
  `koyejolab-openai-bm` or `allen-google-veribench`, so billing is visible. Allen's Gemini
  key is for VeriBench only. The shared Pi selector can contain differently owned keys.
- **Bound key-billed work.** Follow the task budget, Hard Rule 8 and the Rule 72 gate
  for Vals-paid runs. Never buy credits, enable top-ups or raise account limits.
  Before batch jobs, sweeps or unattended loops, record estimated cost in the checkpoint
  or launch notice and put a call or cost cap in code. Prefer batch discounts and cheaper
  capable models (Guideline 19). Interactive and setup use needs no estimate. Never make
  a paid key the silent uncapped default for many callers or long-running loops.

## Guideline Rule 19

**Choose experiment systems by relevant capability and total cost.** Before selecting an
unpinned model, agent harness or artificial intelligence judge, read the
[model-and-agent selection workflow](model-and-agent-selection.md).

1. Compare full configurations using current primary evidence and task-level
   receipts. Prefer an affordable system that meets the justified quality bar.
   Validate judges on their intended role. Treat judging as an experiment workload.
2. Reuse evidence before an authorized, bounded pilot. Report cost, coverage and
   uncertainty separately.
3. Record exact selected and delivered model and version, effort, harness, prompts
   and fallback policy. Preserve Hard Rule 8's coordinator defaults, scientific
   pins, funding limits and Rule 43's independent reference acceptance. Never
   silently substitute models or shrink a frozen manifest.
