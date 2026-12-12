# Agent-Config: shared instructions for coding agents

**Doc link:** <https://github.com/brando90/agents-config/blob/main/README.md>

**TLDR:** Start at `~/agents-config/INDEX_RULES.md`, then read the relevant topic rules and references. All clients share the same policy.

**[Machine learning skills](skills/README.md#machine-learning-skills)** · Choose skills for experiments, training, model judges, writing and review. [All skills](skills/README.md)

By [Brando Miranda](https://brando90.github.io/brandomiranda/). [Contributions welcome](https://github.com/brando90/agents-config/issues).

## The Three-Layer Architecture

1. Start with [AGENTS.md](AGENTS.md) or [CLAUDE.md](CLAUDE.md). Refresh the shared checkout.
2. Read [INDEX_RULES.md](INDEX_RULES.md), all Hard Rule details and every matching
   [rule](rules/) before acting. Follow links explicitly.
3. Use [CATALOG.md](CATALOG.md) for task-specific references. When editing any
   instructions, follow the [writing guide](docs/instruction-audit/README.md#write-agent-instructions).

For research, [sync findings](skills/doc-conventions/references/documents.md#trigger-rule-16), keep
[daily decks](skills/daily-research-slides/SKILL.md) separate and
[notify Brando once](skills/mail/references/mail.md#trigger-rule-14).

## agent-sync (`brando90/agent-sync`)

| What | Where |
|---|---|
| Reusable instructions, skills and dotfiles | This public repository |
| Priorities, project state, requests and the task log | Private [agent-sync](https://github.com/brando90/agent-sync) under [Rule 71](skills/shared-state/references/agent-sync.md#trigger-rule-71) |
| Source files, compiled papers and project `SYNC.md` | The project repository |
| Human-readable copies | [Agent Sync on Drive](https://drive.google.com/drive/folders/1ixidxjqOkpc2bT53rRk-DP-kBwbZMoL6) under [Rule 95](skills/google-workspace/references/google.md#trigger-rule-95) |

Log the Drive link in the private repository. Keep unpublished work out of
this public one. See the [shared state workflow](skills/shared-state/references/agent-sync-workflow.md)
for setup, verification and copy-ready instructions for other assistants.

## Dotfiles and shared app shortcuts

This repository is also the canonical home for [dotfiles and shared pane shortcuts](dotfiles/README.md). The former `brando90/.dotfiles` content is preserved under `dotfiles/legacy/`; new shared configuration belongs here, not in the retired repository.

## Client compatibility

| Client | Instruction discovery and practical guidance |
|---|---|
| [Codex](https://developers.openai.com/codex/guides/agents-md) | Global `$CODEX_HOME/AGENTS.md` (normally `~/.codex/AGENTS.md`) and repository files; observe its instruction budget. |
| [Claude Code](https://code.claude.com/docs/en/memory) | Global `~/.claude/CLAUDE.md` and ancestor/project files. Under 200 lines is a heuristic; imports still consume context. |
| [Cursor](https://cursor.com/docs/cli/using) | The command-line interface reads both root entrypoints; [rules guidance](https://cursor.com/docs/rules) recommends under 500 lines. |
| [Antigravity](https://antigravity.google/docs/rules) | AGENTS.md or GEMINI.md; globals in `~/.gemini/`; 24,000-byte per-rule cap. Import syntax differs from Claude's. |
| [Grok Build](https://docs.x.ai/build/features/project-rules.md) | Reads both entrypoint families and global `~/.grok/` rules. Verify discovery with `grok inspect`. |

Verify installed versions and actual loaded files; pulling or linking does not reload a running agent. The [instruction audit](docs/instruction-audit/README.md) records sources and byte/word counts alongside line heuristics.

## Quick Start

```bash
if [ -d "$HOME/agents-config/.git" ]; then
  git -C "$HOME/agents-config" pull --ff-only
else
  git clone https://github.com/brando90/agents-config.git "$HOME/agents-config"
fi

# Create missing default-profile entry points; preserve every existing file/link.
mkdir -p "$HOME/.codex" "$HOME/.claude"
if [ ! -e "$HOME/.codex/AGENTS.md" ] && [ ! -L "$HOME/.codex/AGENTS.md" ]; then
  ln -s "$HOME/agents-config/AGENTS.md" "$HOME/.codex/AGENTS.md"
fi
if [ ! -e "$HOME/.claude/CLAUDE.md" ] && [ ! -L "$HOME/.claude/CLAUDE.md" ]; then
  printf '%s\n' '# Shared agent instructions' 'Read `~/agents-config/CLAUDE.md` before working; follow its shared-index routing.' > "$HOME/.claude/CLAUDE.md"
fi
```

Preserve existing profile instructions and add routing to `~/agents-config/INDEX_RULES.md` where needed. Use the active profile's paths; verify nonempty files, link targets, and loading in a fresh session.

## Directory Structure

Use the index at startup and open the relevant guide when the task calls for it.

### File map

An orientation map; the linked files are authoritative. `Kind` separates what agents execute from what only records history.

| Path | Kind | Purpose |
| --- | --- | --- |
| [`AGENTS.md`](AGENTS.md), [`CLAUDE.md`](CLAUDE.md) | Executable policy | Always-loaded startup rules (identical; budgeted) |
| [`INDEX_RULES.md`](INDEX_RULES.md) | Executable policy | Rule router and rule ids |
| [`CATALOG.md`](CATALOG.md) | Index | Where every guide lives |
| [`rules/`](rules/) | Executable policy | Detailed shared rules by topic |
| [`skills/`](skills/README.md) | Executable workflows | On-demand skills, one folder each (the Pi installer reaches them through the `config/pi/skills` link) |
| [`workflows/`](workflows/), [`writing/`](writing/) | Redirects | Stubs that send old links to the skill now holding each guide, one image copy for an old URL and the kept files (`workflows/smart-job-agent-prompt.md`, `workflows/agent-sync-ping.yml`, `workflows/agent-board-design/`); [`redirects.tsv`](docs/instruction-audit/redirects.tsv) lists every path |
| [`machine/`](machine/) | Host notes | Live per-host and cluster notes and setup guides |
| [`config/`](config/pi/README.md) | Runtime config | Pi installer, accounts, sync |
| [`dotfiles/`](dotfiles/README.md) | Runtime config | Shared app shortcuts and safe installer |
| [`scripts/`](scripts/) (tests in `scripts/tests/`), [`tests/`](tests/) | Tools | Dispatch, sync and check scripts with their tests |
| [`claude-code-settings.json`](claude-code-settings.json) | Runtime config | Claude Code hook config |
| [`personal/`](personal/) | Personal data | Contacts and email signature |
| [`jobs-inbox/`](jobs-inbox/README.md) | Queue | Pending and dispatched job files |
| [`experiments/`](experiments/) | Records | Active experiments |
| [`docs/`](docs/), [`docs/todo/`](docs/todo/) | Records | Setup reference, audit receipt, restructure notes, open to-dos |
| [`archive/`](archive/) | History | Superseded or dated material, kept for evidence (moved, not deleted) |

Keep useful task-scoped references intact. Add procedures to their topic and routing entry, not every startup file.

## Selecting experiment models and judges

Use [model-and-agent selection](skills/model-budget/references/model-and-agent-selection.md) for new, unpinned model-calling workloads: compare relevant quality and total task cost, validate judges for their role, and preserve frozen settings and required reference acceptance.

## Investigating problems and using Valkyrie

Use [broad investigation](skills/broad-investigation/references/broad-investigation.md), [Valkyrie diagnosis](skills/valkyrie/references/valkyrie.md), and [verified-host bootstrap](skills/verified-host-bootstrap/references/verified-host-bootstrap.md) for their respective tasks. Public procedures stay here; credentials and private configuration stay in authorized private storage.

## Reusable macOS AI App Setup

For a new computer, start with the [copy-ready Mac setup prompt and verification checklist](machine/new-mac-setup.md). It installs the coding tools, previews configuration changes, and tests the actual keyboard and window behavior. The [advanced macOS agent-access guide](machine/macos-ai-apps/ai_agent_automatable_setup_codex_clauded.md) covers the separate, broader trusted-agent setup.

## New Server Setup

See [server setup reference](docs/setup-reference.md#new-server-setup) and the matching machine guide in [CATALOG.md](CATALOG.md).

## Remote Access (Claude Remote Control & Codex)

Use [maintained remote dispatch](skills/snap-access/references/remote-job-dispatch.md). Earlier setup recipes remain in the [operator reference](docs/setup-reference.md#remote-access-claude-remote-control--codex).

## DFS Job Queue (Running Experiments Across SNAP Nodes)

For the distributed filesystem (DFS) queue on Stanford Network Analysis Project (SNAP) hosts, see [remote job dispatch](skills/snap-access/references/remote-job-dispatch.md) and the [setup reference](docs/setup-reference.md#dfs-job-queue-running-experiments-across-snap-nodes).

### Keeping watchers alive: keytab + cron (no password prompt, ever)

See the [watcher persistence recipe](docs/setup-reference.md#keeping-watchers-alive-keytab--cron-no-password-prompt-ever).

## How to Integrate with Your Project Repos

Use [repo initialization](skills/repo-init/references/repo-init.md). Keep project-specific instructions alongside the project and shared policy here.

## Migrating from a Monolithic CLAUDE.md

See the [migration procedure](docs/setup-reference.md#migrating-from-a-monolithic-claudemd); small files can stay intact.

## Initialization Guides

See [passwordless host access](machine/init_no_passwords_snap_kinit.md) and [server-side credential renewal](docs/todo/todo_infinite_reauth_kinit_server_side.md).

## Security

Public repository: keep secrets and private host details out of commits. Use private configuration references. Model work follows Hard Rule 9 through approved clients and budgets.

## Related Work

[Related projects and historical comparisons](docs/reference/background.md#related-work).

## Citation

[Repository and related-paper citations](docs/reference/background.md#citation). Licensed under [Apache 2.0](LICENSE).

## Acknowledgments

[Design credit and acknowledgments](docs/reference/background.md#acknowledgments), including Yegor Denisov-Blanch's contribution to the original idea.
