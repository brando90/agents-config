# Agent-Config: shared instructions for coding agents

**Doc link:** <https://github.com/brando90/agents-config/blob/main/README.md>

**TLDR:** Start at `~/agents-config/INDEX_RULES.md`, then read the relevant topic rules and references. All clients share the same policy.

**[Machine learning skills](skills/README.md#machine-learning-skills)** · Choose skills for experiments, training, model judges, writing and review. [All skills](skills/README.md)

By [Brando Miranda](https://brando90.github.io/brandomiranda/). [Contributions welcome](https://github.com/brando90/agents-config/issues).

## The Three-Layer Architecture

1. **Entry points:** [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md) mirror critical reminders and direct the agent to refresh and read the index.
2. **Routing:** [INDEX_RULES.md](INDEX_RULES.md) summarizes everyday rules and routes numbered policies to detailed [topic rules](rules/).
3. **Task references:** [CATALOG.md](CATALOG.md) locates machine, workflow, and writing guides. Read relevant details before acting.

Follow Markdown links explicitly; they are not imports. Keep detailed rules in one canonical file.

[Rule 16](rules/responses.md#trigger-rule-16) keeps substantial research knowledge in both its reproducible Markdown record and the relevant Google Doc or Slides deck. Reuse the destination humans already read, preserve its audience, and verify the update. [Daily research slides](workflows/daily-research-slides.md) keeps Vals and Sanmi updates separate, with 2–3 dated slides per audience per day.

[Result notifications (Rule 14)](rules/services.md#trigger-rule-14) apply to every agent and project: when new verified experiment, evaluation or analysis results are ready, ping Brando and email him, including `brandojazz@gmail.com` and `brando.science@gmail.com`. Verify delivery, keep one notification owner and avoid duplicate completion emails.

## agent-sync (`brando90/agent-sync`)

**Why two repos (`agents-config` vs `agent-sync`):** If privacy were not an issue, everything in `brando90/agent-sync` would live directly in `brando90/agents-config`. Because `brando90/agents-config` is **public** (for portable rules, skills, workflows and dotfiles), live operational state across projects (priorities, in-flight status on private benchmarks like `vb-priv` and unpublished papers, task logs, and cross-agent requests) lives in the **private** repository `brando90/agent-sync`. It is fine to name and link `brando90/agent-sync` here because GitHub keeps the repository itself private.

Shared state for all of Brando's coding agents (`coding/`: Claude Code, Codex, Pi, Antigravity, and other CLI/desktop agents) and assistants (`assistants/`: `ub9sc`, Dot, Grokbot, chat apps) lives in the private repository `brando90/agent-sync` ([workflow](workflows/agent-sync.md), [Rule 71](rules/services.md#trigger-rule-71)):

- At task start: read `PRIORITIES.md`, your side's `STATE.md` (`coding/STATE.md` or `assistants/STATE.md`) and the last 20 lines of your side's `log.md`; open a request file in your side's `requests/` (`<to-agent>-<date>-<slug>.md`) only if it is addressed to you. A request from one side to the other goes in the other side's `requests/`.
- At task end: add one line to your side's `log.md` (`date | agent | what | link`), and update your side's `STATE.md` only if the state changed (coding agents also update `chats/BRIEF.md` for read-only chat apps when `PRIORITIES.md` or `STATE.md` changes).
- Push straight to `main`, no branches. Pull before writing. Never poll the repo on a schedule. Never write keys, passwords or private notes anywhere. Keep each `STATE.md` and `chats/BRIEF.md` under one page; move old things to `archive/`.

Human-readable files Brando reads (screenshots, plots, advisor or reviewer feedback, slides, PDFs, notes) go in the Google Drive folder [Agent Sync (human-readable)](https://drive.google.com/drive/folders/1ixidxjqOkpc2bT53rRk-DP-kBwbZMoL6), one subfolder per project or repo ([Rule 95](rules/services.md#trigger-rule-95)). `brando90/agent-sync` stores the Drive link in the log line. The file stays out of that repo. Per-project `SYNC.md` is a third system: a fact file inside a project repo ([workflow](workflows/agent-sync.md)).

Paste-in for assistants outside git (Dot, Grokbot, chat apps):

```text
Shared state for all my agents lives in the private GitHub repo brando90/agent-sync. At the start of a task, read PRIORITIES.md and assistants/STATE.md and the last 20 lines of assistants/log.md. At the end, add one line to assistants/log.md: date | agent | what | link. Open a file in assistants/requests/ only if its name starts with your name. Never poll it, and never put keys or private notes in it. Human-readable files for Brando (screenshots, plots, advisor feedback, slides, PDFs, notes) go in the Google Drive folder Agent Sync (human-readable) at https://drive.google.com/drive/folders/1ixidxjqOkpc2bT53rRk-DP-kBwbZMoL6, in a subfolder per project, named YYYY-MM-DD_<source>_<what>.<ext>; the log link is that Drive link, and the file stays out of this repo.
```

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

Pi-agent-style layout: a small core, skills each in their own folder, and machine, personal and project material kept apart.

- **Core (loaded first):** `AGENTS.md`, `CLAUDE.md`, `INDEX_RULES.md`, `CATALOG.md`; `rules/` holds the detailed shared policy (preserve established rule identifiers).
- **Skills:** `skills/` (loadable skill folders with `SKILL.md`; the index [skills/README.md](skills/README.md) lists them all; `config/pi/skills` is a link to this folder for the Pi installer).
- **Machines:** `machine/` (hosts, clusters, setup guides) and `config/` (Pi runtime, accounts and sync).
- **Guides:** `workflows/` and `writing/` (focused guides loaded when relevant).
- **Personal:** `personal/` (contacts and email signature).
- **Tools:** `scripts/`, `tests/`, and `dotfiles/` (shared app shortcuts, safe installer and preserved legacy dotfiles; keep credentials outside Git).
- **Records:** `experiments/` (active experiments), `archive/` (dated or superseded material: reports, reviews, QA reports, `machine-proofs/`, retired experiments, non-agent files; historical evidence), `docs/` (human setup reference, audit, background) and `docs/todo/` (open to-do notes).

### File map

An orientation map; the linked files are authoritative. `Kind` separates what agents execute from what only records history.

| Path | Kind | Purpose |
| --- | --- | --- |
| [`AGENTS.md`](AGENTS.md), [`CLAUDE.md`](CLAUDE.md) | Executable policy | Always-loaded startup rules (identical; budgeted) |
| [`INDEX_RULES.md`](INDEX_RULES.md) | Executable policy | Rule router and rule ids |
| [`CATALOG.md`](CATALOG.md) | Index | Where every guide lives |
| [`rules/`](rules/) | Executable policy | Detailed shared rules by topic |
| [`skills/`](skills/README.md) | Executable workflows | On-demand skills, one folder each (the Pi installer reaches them through the `config/pi/skills` link) |
| [`workflows/`](workflows/), [`writing/`](writing/) | Guides | Focused procedures loaded when relevant |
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

Use [model-and-agent selection](workflows/model-and-agent-selection.md) for new, unpinned model-calling workloads: compare relevant quality and total task cost, validate judges for their role, and preserve frozen settings and required reference acceptance.

## Investigating problems and using Valkyrie

Use [broad investigation](workflows/broad-investigation.md), [Valkyrie diagnosis](workflows/valkyrie.md), and [verified-host bootstrap](workflows/verified-host-bootstrap.md) for their respective tasks. Public procedures stay here; credentials and private configuration stay in authorized private storage.

## Reusable macOS AI App Setup

For a new computer, start with the [copy-ready Mac setup prompt and verification checklist](machine/new-mac-setup.md). It installs the coding tools, previews configuration changes, and tests the actual keyboard and window behavior. The [advanced macOS agent-access guide](machine/macos-ai-apps/ai_agent_automatable_setup_codex_clauded.md) covers the separate, broader trusted-agent setup.

## New Server Setup

See [server setup reference](docs/setup-reference.md#new-server-setup) and the matching machine guide in [CATALOG.md](CATALOG.md).

## Remote Access (Claude Remote Control & Codex)

Use [maintained remote dispatch](workflows/remote-job-dispatch.md). Earlier setup recipes remain in the [operator reference](docs/setup-reference.md#remote-access-claude-remote-control--codex).

## DFS Job Queue (Running Experiments Across SNAP Nodes)

For the distributed filesystem (DFS) queue on Stanford Network Analysis Project (SNAP) hosts, see [remote job dispatch](workflows/remote-job-dispatch.md) and the [setup reference](docs/setup-reference.md#dfs-job-queue-running-experiments-across-snap-nodes).

### Keeping watchers alive: keytab + cron (no password prompt, ever)

See the [watcher persistence recipe](docs/setup-reference.md#keeping-watchers-alive-keytab--cron-no-password-prompt-ever).

## How to Integrate with Your Project Repos

Use [repo initialization](workflows/repo-init.md). Keep project-specific instructions alongside the project and shared policy here.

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
