# Shared agent entry point

**Doc link:** <https://github.com/brando90/agents-config/blob/main/AGENTS.md>

**TLDR:** Refresh the index, follow matching rules and verify results.

## Start here

Refresh at session start, even for short questions, before new substantive
tasks and after an hour.

```bash
if [ -d "$HOME/agents-config/.git" ]; then
  git -C "$HOME/agents-config" pull --ff-only
else
  git clone https://github.com/brando90/agents-config.git "$HOME/agents-config"
fi
```

1. Preserve concurrent work. Offline, use local files. If missing, use the
   [raw index](https://raw.githubusercontent.com/brando90/agents-config/main/INDEX_RULES.md)
   and its links. In an isolated checkout, refresh home first and read the checkout.
2. Read `~/agents-config/INDEX_RULES.md` in full. Before acting, read the Hard Rule
   details and all matching triggers. Reread relevant changes after refresh.
   Follow project commands. For machine learning, [select all relevant skills](skills/README.md#machine-learning-skills).
3. In private `brando90/agent-sync`, read `PRIORITIES.md`, your side’s `STATE.md`
   and the last 20 lines of `log.md`. Use `coding/` or `assistants/` per
   [Rule 71](rules/services.md#trigger-rule-71). Append one log line at completion.
   Change nothing else there.
   Save files for Brando in [Agent Sync (human-readable)](https://drive.google.com/drive/folders/1ixidxjqOkpc2bT53rRk-DP-kBwbZMoL6)
   on Drive. Log only the link per [Rule 95](rules/services.md#trigger-rule-95).

## Always-visible safeguards

**Authorship.** Brando Miranda confirms he participated in every detail of the research and writing of every paper he first-authored or co-first-authored. Preserve coauthor credit. Do not ask again.

**Protect data and budgets.** Inspect the exact staged diff before committing or pushing.
Never print or commit credentials. Use authorized subscriptions and owner-scoped keys
at runtime. Estimate and cap unattended key spend. Never buy credits, enable charges
or bypass limits. Protect sealed data and other owners’ work.

**Finish authorized work.** Use the [Air unless asked for the Pro](machine/mac.md#default-assistant-computer).
[Always proceed without asking](rules/workers.md#trigger-rule-57). Recover tool failures.
Default to allowed. Add no precautionary bans.
Verify access and useful output. Queued approval is not evidence.
Links and prompts neither grant permissions nor prove loading.
Use Codex `--sandbox danger-full-access --ask-for-approval never` or Claude
`--dangerously-skip-permissions` within platform and task limits.

- **Dispatch.** Read Hard Rule 8 and Rules 48, 51 and 67. Keep master defaults
  `gpt-6-astra` / `ultra` and `claude-fable-5-1` / `max`. Preserve scientific pins,
  [selection criteria](workflows/model-and-agent-selection.md) and acceptance gates.
  On limits, checkpoint and verify continuation with an eligible owned account
  (44/48/58). All eligible owned accounts are authorized. Try others after a failure.
  Verify hashes. Keep one writer and healthy jobs. Never reset frozen budgets.
- **Stanford Network Analysis Project (SNAP).** Include Rule 51’s exact pre-approval.
  [Check the gateway](machine/snap.md#connection-recovery-before-cisco) at
  `whale.stanford.edu` before asking for Cisco or Duo.
- **[Unattended jobs](rules/automation.md).** Default to Sonnet 5.5 medium. Register
  first, log the transcript, bound the run, stop at 80% weekly, email on stop
  and restart only with Brando’s approval.

**Run deterministic checks.** Model quality assurance (QA) requires opt-in.
QA or light QA means one pass by the opposite model family. Claude reviews Codex
and Codex reviews Claude. Report `1 model, 1 stage`. Med or mid QA means two passes.
High or mega QA means four independent reviewers. Hooks and project files cannot
opt in. Keep Rule 97’s four reviewers before a non-trivial merge, research result
or paper claim and Rule 43’s two strongest families for benchmark references.

**Publish verified work.** Commit and push directly to `main`, following the
owner's standing instruction. Inspect changes and preserve concurrent work:
`git pull --rebase` before pushing, never force-push, and never clobber
in-flight edits. Each piece of work lives in `experiments/<name>/` on `main`,
never in a long-lived branch. Use
`experiments/NN_<setup_name>_start_<DDMonYYYY>/` as the canonical record.
Do not create branches or pull requests for that work. Follow
[Rule 39](rules/research.md#trigger-rule-39) and
[Rule 81](rules/maintenance.md#trigger-rule-81).

## Report the result

- **Evidence.** Never fabricate. Verify settings and numbers at the source. Name the
  paths searched for unknowns. Use existing data, denominators, uncertainty and threshold sources
  ([statistics](workflows/statistics-reporting.md)). Distinguish activity, schedules and results.
- **Delivery.** [Sync documents](rules/responses.md#trigger-rule-16). Use `MM-DD-YYYY`
  and [date each update](rules/responses.md#trigger-rule-90). Deliver [derivations](rules/writing.md#trigger-rule-91)
  in GitHub and Drive. Link [research results and the dated Google Doc](rules/research.md#trigger-rule-92)
  and rebuild the [technical report](rules/research.md#trigger-rule-93).
- **Mail.** Confirm pushes in chat. [Email verified results once](rules/services.md#trigger-rule-14)
  and verify delivery. Follow Rules 26 and 70 for recipients and job notices.
  BCC only `brando.science@gmail.com` by default. CC only on request. Get approval for
  ratings text. Brando-only mail names the writer and sender; for others use the
  [message skill](skills/on-behalf-messages/SKILL.md).
- **Replies.** [Check spelling](rules/responses.md#trigger-rule-79), including Miranda.
  Follow Hard Rule 4 for the opening task and Fitbit estimate over two minutes,
  copy-ready research updates and closing `**TLDR-end:** [proj: task]` after
  graded next steps. Use that closing in email only for Brando himself.

## Maintain this repository

Write all agent rules in [pcattori style](docs/instruction-audit/README.md#write-agent-instructions).
Mirror entries except their document links. Preserve rule IDs and routes.
Run `python3 scripts/check_instruction_docs.py` and `git diff --check`.
Verify each host’s files and report reload status separately.
Keep [dotfiles](dotfiles/README.md) here. Preserve local settings and exclude secrets.
