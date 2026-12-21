# Prompts for other agents

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/worker-prompt/references/prompts-and-limits.md>

**TLDR:** Full rule text for the `worker-prompt` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 36

**Recommend model and effort outside the prompt and summarize the prompt at its end.**

_Trigger: creating a prompt for another coding agent, including any copy-paste prompt
for Claude Code, Codex, Cursor or Antigravity, or editing a saved scheduled-task prompt.
Examples include `cc.md`, `agents_v2.md`, `PROMPT_*.md` and `coding_agent_prompt.md`._

**(a) Give Brando a one-line reason first, then the model and effort.** Put both in the
reply outside the prompt block or file. Do this in every channel, including chat,
WhatsApp, Slack and email, even for one-line prompts.

- Match the size and risk under Hard Rule 8. For most work suggest Codex GPT-5.6 Sol at
  `high`, with `xhigh` only for hard reasoning, or the matching Claude Code tier.
  For well-specified bulk experiments use a regular thinking tier such as
  `claude-sonnet-5-5` or GPT-5.6 Terra. For reasoning-critical work use Codex
  `gpt-6-astra` with `model_reasoning_effort="ultra"` or Claude Code
  `claude-fable-5-1` with `"effortLevel": "max"`. Explain which level the task needs.
- For self-dispatched calls such as `codex exec …` or `clauded -p …`, follow Hard Rule 8
  without a recommendation block. Explain any departure from its defaults.
  Scheduled-task prompt formatting also requires no separate recommendation.
- Put selected provider/model/effort, exact launch command, eligible fallback order,
  immutable experiment pins and recovery/notification instructions in the self-contained
  remote runbook or adjacent verified dispatch manifest (Rule 48). These are execution
  instructions for the worker.

**(b) End handoff prompts and prompts saved for reuse with a `TL;DR:`** of 1–2
sentences covering what the prompt does, its models/tools and its output. For prompt
files, also keep Rule 16's opening `# Title` and `**TLDR:**`. The opening summary
for a `cc.md`-style file takes 2–6 sentences on the action, success criterion,
deliverable and any essential constraint. Keep that fuller opening even when the ending
fits in one line. Rule 16's ordinary-document default stays 1–2 sentences.
[Agent Prompt format](../../expt-results/references/expts-and-results.md)

**For saved automation, scheduled-task and heartbeat prompts, use the end-only format.**
Open with a descriptive `# Title`. Put exactly one closing `**TLDR-end:**` inside the
prompt, with Hard Rule 4's project/task tags and the purpose, action, update destination
and existing stopping condition. Say if it is ongoing or if no stop condition is
specified. Use 1–2 sentences by default and preserve any longer specialized summary.
This closing replaces (b)'s ending and overrides Rule 16's opening summary. Omit
`**TLDR-start:**` and `**TLDR:**` at the top. Base the summary on the body, which
governs any conflict. For a readability edit preserve the operational instructions,
target, cadence, model, notifications and enabled or paused state.

## Trigger Rule 67

**Brief only binding limits and default to allowed.**

_Trigger: writing a worker brief, runbook, prompt or handoff, or explaining permissions
to Brando._

Give the worker full access and let it choose methods, including approved model routes,
subagents, scripts and commits from its own checkout. State each actual rule, person
or task limit once with its reason. Check uncertain limits before imposing them.
Preserve secrets, sealed or private data, budgets, approvals, scientific pins and other
owners' work. Omit precautionary limits such as "no model calls", "read-only" or
"no subprocesses" unless required. Skip safeguards as reassurance in the reply.
