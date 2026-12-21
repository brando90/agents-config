# Shared instruction compaction and maintenance

**Doc link:** <https://github.com/brando90/agents-config/blob/main/docs/instruction-audit/README.md>

**TLDR:** Keep the action and its exceptions together. Verify the routes and
client entry points before publishing.

## Write agent instructions

As of 12-09-2026

When writing or revising any agent instruction, use Pedro Cattori’s Markdown conventions.
They apply to personal and project rules, skills, workflow steps, machine guides and the
instructions that hooks, templates and installers produce.
See Pedro Cattori’s guides to [skills](https://github.com/pcattori/skills/blob/b8d862b7719f998380b486c75f0b68c4b90ff738/skills/skill-write/SKILL.md)
and [readable Markdown](https://github.com/pcattori/skills/blob/b8d862b7719f998380b486c75f0b68c4b90ff738/skills/write-for-humans/SKILL.md).

**Keep the file’s native format.** Use the same writing style wherever the client reads the rule.

| Instruction file | What the client needs |
| --- | --- |
| `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` and other Markdown entries | Keep the discovery filename, scope, existing imports and local overrides. Use ordinary Markdown for the body. |
| Cursor `.cursor/rules/*.mdc` | Keep the YAML header and its activation settings, including any `description`, `globs` and `alwaysApply` fields. Put the instructions below it. |
| `<name>/SKILL.md` | Keep the skill name and other supported metadata. In the description, name the requests or situations that should load it. |
| Templates, hooks and other adapters | Preserve placeholders, native metadata and required literal commands. Check the instructions the client receives after rendering. |

1. **Name the task.** Open with one title and a sentence that says when the rule applies.
   Give longer bodies descriptive section headings. Use bold action leads for long list items.
   For a numbered rule, keep the stable heading and start its body with the action.
2. **Put required steps first.** Use short orders in execution order. Keep approvals,
   exact commands, limits, exceptions and stop conditions beside the decision.
   End with the observable check that proves the work succeeded.
3. **Link to one owner.** Keep the procedure where it runs. Link optional examples,
   rationale and troubleshooting at the relevant step. Say exactly when to read
   a required reference. Avoid another summary of the same policy in a hook.
4. **Check the change.** Compare the old and new decisions on an ordinary request,
   an exception and a failure. Verify the route, linked headings and any text a
   script extracts. Preserve historical evidence and verbatim prompts.

For example, [Rule 95](../../skills/google-workspace/references/google.md#trigger-rule-95) owns the Drive
copy procedure. A paper edit still updates the PDF in the project repository.
The private agent log gets the Drive link. A question about the draft neither
creates a new copy nor changes who can read it.

For an entry point, link to the procedure and tell the agent when to open it. A raw URL
alone does not load the instructions. A short rule can fit under its title without
additional sections.

Open each numbered rule with a **bold action**. Wrap ordinary rule text near
80–100 characters. Tests flag lines over 200, excluding tables, fenced blocks,
long destinations and the exact SNAP authorization. Never wrap a required literal
just to satisfy a line check.

Use the [checks and budgets](#maintenance-budgets-and-checks) below.
The following migration figures describe the earlier audit.

## Scope and measurements

Audited on 10-04-2026 against commit `2b53349`. The [inventory](inventory.tsv) covers all 223 tracked paths: 219 text files and four binary artifacts. This is a repository-wide content/loading audit, not a claim that every executable or historical experiment was rerun. Exact file sizes below are deterministic byte counts, not sampled estimates or model token counts.

| Startup file or chain | Before (bytes) | After (bytes) | Reduction |
|---|---:|---:|---:|
| AGENTS.md | 23,006 | 4,771 | 79.26% |
| CLAUDE.md | 24,281 | 4,771 | 80.35% |
| INDEX_RULES.md | 193,333 | 19,547 | 89.89% |
| Codex entry + index, once each | 216,339 | 24,318 | 88.76% |
| Claude entry + index, once each | 217,614 | 24,318 | 88.83% |

Actual injected context depends on the client and overlapping global/project files. These are source-byte savings, not measured latency, token savings or instruction-following accuracy. In particular, the index is explicitly read by the agent, not automatically included by each client's native instruction loader. Duplicate entry loading still costs context, but is now small.

## Decisions from the full inventory

- Replace the duplicated startup rule prose in both entry points with identical shared content. Keep ordinary Markdown and explicit read instructions so clients need no shared import syntax.
- Turn INDEX_RULES.md into the always-read contract and all-rule routing table. All 11 hard rules, 59 trigger rules and 11 guidelines retain their IDs and complete detailed bodies in eight topic files under `~/agents-config/rules/`.
- Move the optional machine/workflow/writing catalog to `~/agents-config/CATALOG.md`. Preserve known index anchors and the sign-in route. Reading a link is an explicit next action; an unloaded link is not context.
- Shorten README navigation and move long operator recipes to the setup reference. Preserve relevant section redirects and clearly label obsolete setup notes.
- Keep task-specific workflow, machine and writing guides on demand. Their length serves a concrete procedure; rewriting them wholesale would risk losing constraints for little startup benefit. Keep executable behavior, binary assets and frozen experiment/review evidence intact except the narrowly listed generated-instruction fixes.
- Fix generated Vals Claude profile guidance to follow the shared entry instead of an old summary label, make the Stanford Codex profile refresh fast-forward-only, correct two path/rule-number comments, and document the actual Claude global file in repo onboarding. SNAP setup now also creates a native regular Claude user-file pointer only when absent, preserving existing files/links. These edits do not deploy or overwrite any live profile.

The inventory's initial dispositions are audit recommendations, not a final changed-file list. Git records the implemented scope. All audit artifacts live in this folder; permanent shared validation lives in `~/agents-config/scripts/`.

## Policy preservation and clarified conflicts

The [migration manifest](rule-migration.json) records every original rule's content digest and destination. Its eleven exact wording changes are recorded individually:

1. Config refresh no longer silently requests reviewer QA or publishes another owner's pending edits.
2. A short pull-request summary may have fewer than five bullets; the redundant one-line-each wording was removed.
3. Credential discovery says to load values transiently without printing them.
4. `Q go` follows the global explicit-review policy; it alone does not request Mega QA. The matching screenshot workflow agrees.
5. The remote-landing headline says requested review; its description and completion-email wording make the verdict conditional and remove the prohibited “QA: not requested” boilerplate.
6. Weekly-update references use their stable index rule numbers; the Codex launcher description names its actual process check without denying separately configured remote capabilities.

The original seven changes remain recorded, followed by four precise review fixes. Two unique entry-point paragraphs (source integrity after fetch failures and connector/runtime verification) are separately recorded and preserved in the broad-investigation workflow. The migration checker compares each numbered body with its own designated section, then checks those two paragraphs. The entry summaries also retain explicit waiting for key-script approval, current-work-only review opt-ins and anti-fabrication wording.

These resolve contradictions with existing stronger/current rules; they do not introduce a new review tier or spending authorization. The original SNAP task-specific pre-approval exception remains in Rule 51 and is now visible beside the key-loading approval summary. It still does not authorize new agent-authored provider calls, new charges or broader task scope. Required literal dispatch snippets, review-family gates, fixed evaluation budgets, full denominators, sign-in/final-action boundaries and schedule-format exceptions remain in the detailed rules.

Run the migration receipt on this revision to verify all 81 full rule bodies after link relocation and those eleven recorded changes:

```bash
python3 docs/instruction-audit/verify_migration.py
```

This compares with the recorded baseline and is specific to this migration; later intentional policy edits can naturally differ. The ordinary maintenance checker below is the ongoing contract.

## Client compatibility

Checked official documentation on 10-04-2026. Heuristics, parser limits and application-specific memory limits are distinct.

As of 12-09-2026, a canary test supersedes this table for which rules file and
skill folders each client loads. Read [What each client reads](../../skills/README.md#what-each-client-reads).
It found that Grok loads no project rules or skills until you trust the folder.

| Client | Loading and size guidance | Repository choice |
|---|---|---|
| Codex | Global `$CODEX_HOME/AGENTS.md` (usually `~/.codex/AGENTS.md`); nonempty override takes precedence. Project files accumulate root-to-working-directory. Documented default combined instruction limit is 32 KiB. | Small uppercase entry, explicit index read, no increase to the cap. Verify loaded paths and active profile. |
| Claude Code | User file is `~/.claude/CLAUDE.md`; `~/CLAUDE.md` is an ancestor file. Target under 200 lines per file; imports expand at startup. The automatic MEMORY.md limit is a separate feature. | Keep a small CLAUDE adapter. Do not eagerly import the long rule collection. Preserve local instructions when connecting the global file. |
| Cursor | Project/nested AGENTS.md; native rule files have their own metadata. Guidance recommends focused rules under 500 lines. Its command-line client reads both root entry families. | Same concise body in both entries; no assumption that the client deduplicates them. |
| Antigravity | Current docs support AGENTS.md and GEMINI.md, including global files under `~/.gemini/`. Per-file truncation at 24,000 bytes includes imports; active always-on/global rules also share a token budget. | The portable entry is well below the file cap; leave long detail pages as explicit task reads. Do not assume Claude-style import semantics. |
| Grok Build | Loads both filename families and compatibility rule directories; `grok inspect --json` reports loaded paths and estimated tokens without a model call. A local trust restriction was observed separately below, not inferred from that documentation. | Small consistent adapters; verify discovery on the actual trusted workspace. No invented universal global filename or cap. |

Sources: [Codex discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [OpenAI prompt-maintenance guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra), [Claude memory and instructions](https://code.claude.com/docs/en/memory), [Cursor rules](https://cursor.com/docs/rules), [Cursor command-line loading](https://cursor.com/docs/cli/using), [Antigravity rules](https://antigravity.google/docs/rules), [Grok project rules](https://docs.x.ai/build/features/project-rules.md).

Claude's newer native AGENTS support does not justify deleting CLAUDE.md: older clients and existing layouts still use the latter, and newer discovery defaults can prefer it when present. Client limits can change; verify current documentation before changing an adapter. A line heuristic alone would have approved the old 108-line CLAUDE.md despite its 24,281 bytes.

## Maintenance budgets and checks

These are repository-chosen growth guardrails, not vendor guarantees:

| File | Bytes at most | Whitespace words at most | Lines at most |
|---|---:|---:|---:|
| Each entry point, without its `## Skill settings` section | 7,200 | 880 | 140 |
| The `## Skill settings` section of each entry point | 7,000 | 780 | 160 |
| Index | 22,000 | 2,900 | 240 |

Read the index explicitly. Never import all the detail pages into a startup file.
Add the trigger to the index and keep the procedure in one place. If a safeguard
requires more space, document the size change and its effect on loading.
These budgets apply to maintained entry points. Leave historical measurements intact.

### Effect of the payment and time-sensitive request safeguard on loading

As of 12-20-2026. Rule 99 adds an always-visible reminder to each entry point
and one trigger row to the index, so a payment, bill, fine, citation, refund
or time-sensitive personal request is not left in a research prompt. Each
entry core grew from 6,443 bytes, 785 words and 103 lines to 6,911 bytes,
844 words and 109 lines. The index grew from 18,948 bytes, 2,787 words and
201 lines to 19,219 bytes, 2,826 words and 202 lines. The checker caps sit
about 4% above those sizes. Codex still has room under its 32 KiB combined
default, and Antigravity still has room under its 24,000-byte file cap.

### Effect of the Skill settings section on loading

As of 12-12-2026. Each entry point ends with a `## Skill settings` section: one
`###` block per skill that reads values (addresses, file paths, model names), so
a skill names its setting instead of repeating the value. The section grew each
entry point from 6,393 bytes, 767 words and 104 lines to 12,718 bytes, 1,479
words and 254 lines. The checker budgets the core and the section separately,
and the section's cap sits 7 to 10% above its current 6,369 bytes, 712 words
and 149 lines, so growth needs a documented decision.

| Client | Limit | This entry point |
|---|---|---|
| Codex | 32 KiB combined default | 12,718 bytes, leaving about 20 KB for project files |
| Antigravity | 24,000 bytes per file, imports included | 12,718 bytes |
| Claude Code | Under 200 lines per file (guidance, not a cutoff) | 254 lines; the always-on core is 105 |
| Cursor | Focused rules under 500 lines | 254 lines |

A host that reaches the file twice, through `~/CLAUDE.md` and through the
`~/.claude/CLAUDE.md` import, loads it twice. A project `AGENTS.md` above about
20 KB no longer fits beside it under Codex's default cap; raising
`project_doc_max_bytes` is a host setting this repository does not change.
Keep only the blocks for the skills you use when you copy the section to
another setup.

```bash
python3 scripts/check_instruction_docs.py
python3 scripts/tests/test_instruction_docs.py
for f in scripts/{agy-session-start-agents-config,claude-session-start-agents-config,install_codex_su_node,setup_claude_vals_snap,refresh-agents-config}.sh machine/snap_setup.sh; do
  bash -n "$f" || exit 1
done
git diff --check
```

The checker compares the shared entries, enforces size budgets, checks rule
coverage and routes, checks that `workflows/` and `writing/` hold only the paths
listed in `redirects.tsv`, and resolves relative links and heading anchors in
every Markdown file except installed packages, local profiles, hidden folders,
`archive/`, `experiments/` and the archived board design.
Run the migration script only against the original migration revision. It
compares historical text byte for byte. It already fails at Hard Rule 3 on
`9726b66`. Preserve the historical record.

### Old workflow and writing paths

As of 12-12-2026. Every guide that lived in `workflows/` or `writing/` now
belongs to the skill that uses it, under `skills/<name>/references/` or
`assets/`. [`redirects.tsv`](redirects.tsv) lists each old path that stays, with
the skill file it points to, and the checker allows no other file of any type or
depth in those two folders. A row has one of three kinds:

- **stub:** exactly a title ending in `(moved)`, the Doc link, a TLDR and one
  `Moved to the <skill> skill:` line with a link to a file inside that skill, and
  nothing else. A link from a chat, another repository or an older checkout still
  lands on the new text, and no stub carries guidance that could pass for current.
  The skill's `SKILL.md` must name the file the stub points to.
- **copy:** a byte-identical copy of a skill asset, so an old image URL still
  loads (`writing/ml_research/assets/whatsapp_rylan_poster_advice.png`). Git stores
  the identical bytes once.
- **kept:** a real file that stays. `workflows/smart-job-agent-prompt.md` is a
  template that scripts read, `workflows/agent-sync-ping.yml` is a GitHub Actions
  template and `workflows/agent-board-design/` is an archived design.

A stub that differs from its template, a copy that differs from its asset, a
listed path that is missing and a row that points outside its skill all fail, and
so does a live Markdown file that links a stub or copy, inline or reference
style. Delete a stub only after no link to it remains, and remove its row in the
same commit; links outside this repository cannot be searched.
[`inventory.tsv`](inventory.tsv) records the 10-04-2026 audit and still lists the
old paths.

For a rewrite, compare each rule with its old text and index row. Account for
changes to commands, quoted triggers, links, addresses, quantities, exceptions
and stop conditions. Keep the SNAP pre-approval on one line. Exercise both the
normal and missing-index paths of each changed hook.

## Runtime verification and requested review

Local Codex global instructions resolve through `/Users/brandomiranda/.codex/AGENTS.md` to `/Users/brandomiranda/agents-config/AGENTS.md`; no global override was present. Claude's `/Users/brandomiranda/.claude/CLAUDE.md` imports `/Users/brandomiranda/agents-config/CLAUDE.md`, and `/Users/brandomiranda/CLAUDE.md` is also a nonempty link. The running builder explicitly read the edited branch index; publication alone does not prove already-running sessions reloaded it. Fresh sessions and other hosts must refresh normally.

Installed client versions were checked without model calls. Grok's read-only discovery check reported the project untrusted, so project-rule loading there was not established; trust was not changed. No standalone Antigravity global entry was present in the inspected conventional paths. Repository compatibility does not claim every host has been deployed or authenticated.

One requested Claude Code review completed with `claude-opus-5-5`, explicitly permitted by the user, after `claude-fable-5-1` returned an out-of-credits error without reviewing files. The launcher passed `--effort max` and `--dangerously-skip-permissions`; initialization confirms the actual Opus model and bypass-permissions mode. The reviewer could not inspect its own effort, but the builder subsequently verified the saved client transcript: `effort` and `perTurnEffort` are `max` throughout the recorded turns.

The reviewed commit `2a99acf` received **FAIL as committed: 0 critical, 3 major**, plus minor findings. The builder applied the three required fixes and reconciled every minor item; no second model-review round ran. Final deterministic checks: nine validator tests, all 81 designated rule bodies plus two entry-only paragraphs, all local links in the checked layer, four shell syntax checks, and three native-pointer creation/preservation fixture cases. The exact initial review and each resolution are in [the review receipt](review.md). Existing wrapper checks also passed. Final byte counts above include the fixes.
