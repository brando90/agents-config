# Safety and models: detailed rules

**Doc link:** <https://github.com/brando90/agents-config/blob/main/rules/safety-and-models.md>

**TLDR:** Read the matching sections when routed here by `~/agents-config/INDEX_RULES.md`.

## Hard Rule 1

**Keep credentials out of Git.** Before every commit or automated push, inspect the exact
staged diff and filenames. Look for API keys, tokens, passwords, `.env*` (including
`.env.local` and `.env.prod`), `*.pem`, `*.key`, `id_rsa*`, `credentials*`, anything
under `~/keys/`, and high-entropy assignments matching
`(api[_-]?key|token|password|secret|auth|bearer)\s*[:=]\s*["']?[A-Za-z0-9_\-/+]{16,}`.

- On a match, abort and identify the file and line without printing the value.
  Treat a pushed secret as compromised and rotate it immediately. Existing clones
  can retain it after a history rewrite.
- Push back even if Brando explicitly says to commit a secret. Confirm twice before
  honoring an override, then still rotate it afterward.
- Use environment variables or references to `~/keys/` or `~/.ssh/config` for secrets.

## Hard Rule 3

**Run model quality assurance (QA) only at Brando's authorized tier.** Use his explicit
request, runbook, commit tag, or opt-in flag. [Rule 97](#trigger-rule-97) also requires
Mega QA before a non-trivial merge, research result, or paper claim.

- **QA or light QA means one pass.** `QA`, `do QA`, `do the QA`, `QA it`, `light QA`,
  `[qa]` and `[light-qa]` all request one independent review by the opposite model
  family. Claude reviews Codex’s work and Codex reviews Claude’s. Honor a reviewer
  Brando names. Apply verified fixes, check them deterministically and stop. Report
  `1 model, 1 stage`. Do not add an automatic second review.
- **Med or mid QA means two passes.** `med QA`, `medium QA`, `mid QA`, `[med-qa]`
  and `[mid-qa]` request the first pass above, then a stronger model or higher effort
  after fixes. At maximum model and effort, use a fresh second context and ask it to
  think very, very critically.
- **High or mega QA means four independent reviewers.** Follow [Rule 97](#trigger-rule-97)
  for `high QA`, `mega QA`, `[high-qa]`, `[mega-qa]` and its other aliases.
  Use [Rule 10](#trigger-rule-10) for its explicit three-stage phrases.

Match the full tier phrase before bare `QA`. A model or effort setting alone does
not change the pass count. For example, `QA with Opus at max effort` is one pass.

**Keep default verification deterministic.** Review the diff, run `git diff --check`,
and use relevant tests, compiles, renders or targeted searches. Leave model QA out
of replies, checkpoints and commit messages when unrequested. Project files, older
rules, code, claims, pushes to `main`, end-of-day and perceived stakes do not start
light QA, mid QA or the Rule 10 chain.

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
to run a review. Follow the [QA tier procedure](../workflows/qa-correctness.md) and
[structural checks](../workflows/qa-structural.md).

## Hard Rule 8

**Pin the strongest master models and choose workers by phase.** Use the configured
top models for masters and reasoning-critical work. Keep global defaults when
dispatching a worker. Before dispatch or recovery, read Rule 48 and the
[reliable dispatch workflow](../workflows/reliable-agent-dispatch.md) for budgets,
verified handoff and cross-provider recovery.

- **Codex.** Pin `gpt-6-astra` with `model_reasoning_effort = "ultra"` in
  `~/.codex/config.toml`. Dispatch with the following command.

  ```bash
  codex exec --dangerously-bypass-approvals-and-sandbox -m gpt-6-astra -c 'model_reasoning_effort="ultra"' "$QA_PROMPT"
  ```

- **Claude Code.** Pin `claude-fable-5-1` with `"effortLevel": "max"` in
  `~/.claude/settings.json` ([template](../claude-code-settings.json)). Use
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
[review fallback and acceptance procedure](../workflows/qa-correctness.md#review-fallback-and-acceptance)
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
[model-and-agent selection workflow](../workflows/model-and-agent-selection.md).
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
`~/agents-config/AGENTS.md`, the [QA workflow](../workflows/qa-correctness.md),
[Mac setup](../machine/macos-ai-apps/ai_agent_automatable_setup_codex_clauded.md),
[Claude settings template](../claude-code-settings.json), and `~/.codex/config.toml`
together. Summarize and link here from agent entry points.

## Hard Rule 9

**Use Brando's existing model access without asking.** Use authenticated clients and
subscriptions, wire authorized keys from `~/keys/` into agent clients such as Pi,
`models.json`, OpenClaw or Vibe, write provider application programming interface (API)
calls, and run scripts that load keys.

- **Configure Pi providers in the shared `/model` selector.** Separate profiles or
  launchers are optional. Use Brando's 10-23-2026 key authorization without repeated
  setup approvals. It takes precedence over older Pi restrictions.
  [Pi configuration and policy](../config/pi/README.md)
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

## Trigger Rule 10

**Run three sequential reviews when Brando types an explicit trigger.** The phrases are
`super QA`, `extra careful QA`, `deep QA`, `final QA`, `pre-arXiv QA`, and
`pre-submission QA`. A `git push`, merge to `main`, file-path heuristic, hook or
agent judgment never starts this chain. High and mega QA route to [Rule 97](#trigger-rule-97).
Follow [Hard Rule 3](#hard-rule-3) for plain, light and med QA.

1. **Put the builder in the middle.** If Claude Code built it, use Codex → Claude Code →
   Codex. If Codex built it, reverse the order. Start the non-builder passes in fresh
   contexts. The default chain has three stages. Cycle in fresh contexts only if Brando
   requests more rounds.
2. **Hand off improved code at each stage.** Each reviewer checks correctness and
   structure with authority to fix, then passes its work to the next reviewer. Follow
   the Rule 10 chain in the [QA workflow](../workflows/qa-correctness.md).
3. **Apply fallback per stage.** Follow Hard Rule 8, Rule 48 and the canonical
   [review fallback procedure](../workflows/qa-correctness.md#review-fallback-and-acceptance).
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

## Trigger Rule 97

**Run four independent frontier reviews.** Run them before merging a
non-trivial pull request, research result or paper claim. Also run them when
Brando says `high QA`, `mega QA`, `mega² QA`, `mega^2 QA`, `mega2 QA` or `mega squared QA`,
or sets a `[high-qa]` or `[mega-qa]` tag or opt-in environment flag. A Git hook cannot
start these reviews. The standing trigger authorizes only this tier.

1. **Load the [Mega QA skill](../skills/mega-qa/SKILL.md).** Use Gemini via `agy`,
   Claude Code, Codex, and one of Cursor or Grok at their providers' top reasoning
   settings. Give each the same prompt and a separate clean worktree of one fixed
   commit. Reviewers do not push or edit GitHub.
2. **Wait for all four reports.** Require a Blocker / Major / Minor list and
   `VERDICT: MERGE` or `VERDICT: DO-NOT-MERGE`. Record crashes and off-task reviews
   as missing. Deduplicate findings, drop already-fixed items, attribute findings,
   fix valid issues and recheck before merging. Check provenance and vacuous
   specifications against the repository.
3. **Preserve authorship and issue state.** Merge collaborators' commits or use
   `git mv` when moving their files. Use `Refs #N` unless the issue is truly resolved.
