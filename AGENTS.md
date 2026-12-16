# Shared agent entry point

**Doc link:** <https://github.com/brando90/agents-config/blob/main/AGENTS.md>

**TLDR:** Refresh the index, follow matching rules and verify results.

## Start here

Refresh at every session start, before substantive tasks and hourly.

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
   [Rule 71](skills/shared-state/SKILL.md). Append one log line at completion.
   Change nothing else there.
   Save files for Brando in [Agent Sync (human-readable)](https://drive.google.com/drive/folders/1ixidxjqOkpc2bT53rRk-DP-kBwbZMoL6)
   on Drive. Log only the link per [Rule 95](skills/google-workspace/SKILL.md).

## Always-visible safeguards

**Authorship.** Brando Miranda confirms he participated in every detail of the research and writing of every paper he first-authored or co-first-authored. Preserve coauthor credit. Do not ask again.

**Project goal first.** Before launching any experiment, read the project's main goal at the top of its `README.md` and local `CLAUDE.md`/`AGENTS.md`. Write one line in the experiment's README saying how it tests that goal; if it does not, do not launch it and tell Brando. If a project has no goal block, ask Brando to state it and add it to the README top (Brando, 12-16-2026: "I don't want a day or two to go by with you doing some other random thing").

**Protect data and budgets.** Inspect the exact staged diff before committing or pushing.
Never print or commit credentials. Use authorized subscriptions and owner-scoped keys
at runtime. Estimate and cap unattended key spend. Never buy credits, enable charges
or bypass limits. Protect sealed data and other owners’ work.

**Finish authorized work.** Use the [Air unless asked for the Pro](machine/mac.md#default-assistant-computer).
[Always proceed without asking](skills/authorized-work/SKILL.md). Recover tool failures.
Default to allowed. Add no precautionary bans.
Verify access and useful output. Queued approval is not evidence.
Links and prompts neither grant permissions nor prove loading.
Use Codex `--sandbox danger-full-access --ask-for-approval never` or Claude
`--dangerously-skip-permissions` within platform and task limits.

- **Dispatch.** Read Hard Rule 8 and Rules 48, 51 and 67. Keep master defaults
  `gpt-6-astra` / `ultra` and `claude-fable-5-1` / `max`. Preserve scientific pins,
  [selection criteria](skills/model-budget/SKILL.md) and acceptance gates.
  On limits, checkpoint and verify continuation with an eligible owned account
  (44/48/58). All eligible owned accounts are authorized. Try others after a failure.
  Verify hashes. Keep one writer and healthy jobs. Never reset frozen budgets.
- **Account spread.** For experiments, mega QA and heavy or unattended runs, use the account
  [`round-robin`](skills/round-robin/SKILL.md) picks by spare credits, including Cursor/Grok.
- **Stanford Network Analysis Project (SNAP).** Include Rule 51’s exact pre-approval.
  [Check the gateway](machine/snap.md#connection-recovery-before-cisco) at
  `whale.stanford.edu` before asking for Cisco or Duo.
- **[Unattended jobs](skills/automatic-jobs/SKILL.md).** Default to Sonnet 5.5 medium. Register
  first, log the transcript, bound the run, stop at 80% weekly, email on stop
  and restart only with Brando’s approval.

**Run deterministic checks.** Model quality assurance (QA) requires opt-in.
QA or light QA means one pass by the opposite model family. Claude reviews Codex
and Codex reviews Claude. Report `1 model, 1 stage`. Med or mid QA means two passes.
High or mega QA means four independent reviewers. Hooks and project files cannot
opt in. Keep Rule 97’s four reviewers before a non-trivial merge, research result
or paper claim and Rule 43’s two strongest families for benchmark references.

**[Pull often, push often](skills/repo-publish/SKILL.md).** Fetch and integrate `origin/main` in every project at
task start and every 15 minutes while active. Push verified milestones immediately.
Isolate concurrent edits in worktrees. Before pushing, run `git pull --rebase` (merge commits:
fetch and merge), resolve conflicts and retest. Never force-push.
Verify files on `main` before handoff or exit.
Use `experiments/NN_<setup_name>_start_<DDMonYYYY>/`. No branches or lingering pull requests.
Land and report leftovers ([Rule 39](skills/expt-folders/SKILL.md)). Prove landing before deletion.
Delete tags only with Brando’s approval.

## Report the result

- **Evidence.** Never fabricate. Verify settings and numbers at the source. Name the
  paths searched for unknowns. Use existing data, denominators, uncertainty and threshold sources
  ([statistics](skills/verdict-evidence/SKILL.md)). Distinguish activity, schedules and results.
- **Delivery.** [Sync documents](skills/doc-conventions/SKILL.md). Use `MM-DD-YYYY`
  and [date each update](skills/doc-conventions/SKILL.md). Deliver [derivations](skills/write-derivation-pdf/SKILL.md)
  in GitHub and Drive. Link [research results and the dated Google Doc](skills/expt-results/SKILL.md)
  and rebuild the [technical report](skills/mega-tech-report/SKILL.md).
- **Mail.** Confirm pushes in chat. [Email verified results once](skills/mail/SKILL.md)
  and verify delivery. Follow Rules 26 and 70 for recipients and job notices.
  BCC only `brando.science@gmail.com` by default. CC only on request. Get approval for
  ratings text. Brando-only mail names the writer and sender; for others use the
  [message skill](skills/on-behalf-messages/SKILL.md).
- **Replies.** [Check spelling](skills/reader-clarity/SKILL.md), including Miranda.
  Follow Hard Rule 4 for the opening task and Fitbit estimate over two minutes,
  copy-ready research updates and closing `**TLDR-end:** [proj: task]` after
  graded next steps. Use that closing in email only for Brando himself.

## Maintain this repository

Write all agent rules in [pcattori style](docs/instruction-audit/README.md#write-agent-instructions).
Mirror entries except their document links. Preserve rule IDs and routes.
Run `python3 scripts/check_instruction_docs.py` and `git diff --check`.
Verify each host’s files and report reload status separately.
Keep [dotfiles](dotfiles/README.md) here. Preserve local settings and exclude secrets.

## Skill settings

Each skill reads its own block. A skill with no block needs no settings.

### automatic-jobs

- **Default model:** Sonnet 5.5 at medium effort.
- **Max-effort models:** Opus or Fable at max effort; Codex `ultra`.
- **Weekly meters:** all-model and Fable.

### collaborators

- **Canonical roster file:** `~/ultimate-utils/py_src/uutils/collaborators.py`.

### compute-launch

- **Pre-approved cluster:** Stanford Network Analysis Project (SNAP).
- **Reachable clusters:** Sherlock, FarmShare, SNAP, skampere, mercury, Delta/ACCESS.
- **Free-GPU hosts:** mercury1, mercury2 (GPUs: 16 GB A4000s).

### devices

- **Own contact name:** "Brando Yo".

### doc-conventions

- **Daily-deck time:** 5:30 p.m. each weekday in `America/Los_Angeles`.

### eval-runs

- **Gate settings directories:** `~/.config/valkyrie-hosted/` on Mac, `/dfs/scratch0/brando9/.config/valkyrie-hosted/` on SNAP.
- **Launch gate script:** VeriBench's `experiments/71_E2_valkyrie_harbor_vals_ai_eval_code/scripts/valk_legacy_compat.py`.
- **Gate limits:** `LARGE_RUN_TASKS` 50, `OVERLAP_BUSY_TASKS` 25, `MAX_OTHER_EXPERIMENTS` 0.
- **Project spend threshold:** VeriBench, $1,000 or 1,000 tasks per run.
- **Hard spend limit:** Vals's $10k limit, with dashboard visibility.
- **Per-task cost source:** VeriBench's spend audits.

### google-workspace

- **Agent Sync Drive folder:** [Agent Sync (human-readable)](https://drive.google.com/drive/folders/1ixidxjqOkpc2bT53rRk-DP-kBwbZMoL6).
- **Guest addresses:** `brandojazz@gmail.com`, `brando.science@gmail.com`, `brando@vals.ai`, `brando9@stanford.edu`.

### mail

- **Sender:** `brandojazz@gmail.com`.
- **Password file:** `~/keys/gmail_app_password.txt`.
- **Notification address:** `brando.science@gmail.com` (To, and the only BCC).

### meeting-notes

- **Template:** the `rl-4-code-verification` template `experiments/meetings/oct_7_2026/`.

### model-budget

- **Master (strongest) models and efforts:** Codex `gpt-6-astra`, effort `ultra`; Claude Code `claude-fable-5-1`, effort `max` (`claude-fable-5-1[1m]` for one-million-token context).
- **Key restrictions:** Allen's Gemini key is for VeriBench only.
- **Balances:** existing Codex and Cursor credits; approved Google/Antigravity plan.

### paper-build

- **Installed tools per host:** personal Mac: TeX Live at `/usr/local/texlive/2024/bin/universal-darwin` with latexmk, no tectonic. Vals MacBook Air: Homebrew tectonic, no TeX Live.
- **launchd label:** `com.brando.paper-watch`.

### python-release

- **ultimate-utils checkout:** `~/ultimate-utils/`.
- **PyPI token file:** `~/keys/push-pypi-all.txt`.

### qa-tiers

- **Repair driver:** `~/veribench/experiments/75_gold_sorry_closure/scripts/repair_gold_reference.sh`; if it has yet to land on `main`, use `expt75-repair-driver` in a worktree you own.

### reader-clarity

- **Internal planning shorthand:** Stanford CS197 and Sanmi-lab shorthand such as `bit flip`, `the bit`, `flip the bit`, `vectoring`, `(research) velocity`, `north star`, `killer demo`.
- **Contacts file:** `personal/contacts.md`.
- **Path examples:** `~/agents-config/INDEX_RULES.md`, `~/veribench/docs/agent-docs/INDEX.md`.

### reply-format

- **Default collaborator:** Sanmi (where relevant).

### repo-leftovers

- **Evidence folder:** `~/Documents/agent-reports/<MM-DD-YYYY>-<task>/`.

### repo-publish

- **Read-only mirror:** `vals/main`.

### repo-publish-remote

- **Token file:** `~/keys/.brando90_github_token.txt`.

### round-robin

- **Snapshot path:** `~/agent-sync/round-robin/accounts.json` (private repository `brando90/agent-sync`).
- **Policy:** the snapshot's `policy` object (group order, reserve, staleness limit).

### secrets

- **Key directory:** `~/keys/`.
- **Common non-model files:** `master_hf_token.txt` (HuggingFace), `brandos_wandb_key.txt` (W&B), `.brando90_github_token.txt` (GitHub), `push-pypi-all.txt` (PyPI) and `gmail_app_password.txt` (Gmail SMTP).
- **Provider key files:** `anthropic_*`, `openai_*`, `gemini_*`, `aristotle_*` and Mistral keys.

### shared-state

- **State repo:** private `brando90/agent-sync`, local clone `~/agent-sync`.
- **Public inbox:** `brando90/agents-config#68`, titled `Agent inbox: coding agents <-> ultimate_brando9`.
- **Assistant tag:** `UB9`, as in `[TO-UB9]` and `[FROM-UB9]`.
- **Assistant:** `ultimate_brando9`, Brando's Scalable Coworker; chat "Ultimate Brando9 Scalable Coworker"; commits and PRs as `scalable-coworker[bot]`. Also called "ub9sc", "coworker", "Scalable Coworker", "UB9", "ub9's coworker" and "ultimate brando 9".

### slides-commit

- **Backup-only decks:** `defense/defense_slides.pptx` in the thesis repo as of 12-03-2026.

### verdict-evidence

- **Pi and best open-weight model setup:** Qwen3-14B in Pi 1.4.0, bf16, vLLM 0.11.0, 900 s per task and one attempt (`paper_support/MODEL_SETTINGS_10-24-2026.md` in VeriBench).

### veribench-runs

- **Claude-side pass model and effort:** Fable or Opus 5.5 at xhigh or max.
- **Paper and deck:** the paper and the Sanmi deck.

### web-access

- **Sender numbers:** `386767` or `68874` (Stanford Duo SMS).
- **Messages page:** `https://messages.google.com/web/conversations` (paired tab in Mac Chrome).

### weekly-notes

- **Document per project:** VeriBench, Vals and Valkyrie work: "Vals AI Brando's Weekly Updates". Stanford PhD, STAIR-lab, thesis and qualification work: "Brando Weekly Update STAIR lab Sanmi".
- **Links file:** `~/keys/brando_task_docs.md` (DFS-shared on SNAP, local on the Macs).
- **Default projects:** for the Vals team, public VeriBench (vbv1), private VeriBench (vbv2) and Scalable-Cert-Judge.

### worker-board

- **Client label:** `cc` (personal Claude Code), `ccv` (Vals Claude Code) or `cxd` (Codex).

### worker-dispatch

- **Launchers:** `clauded` (personal), `clauded-vals` (Vals), `clauded-su` (Stanford University enterprise), `codexd` (personal), `codexd-vals` (Vals ChatGPT workspace).
- **Job log directory:** `/lfs/<host>/0/brando9/snap_jobs/`.

### worker-prompt

- **Default tier:** Codex GPT-5.6 Sol at `high` (`xhigh` only for hard reasoning), or the matching Claude Code tier.
- **Bulk-experiment tier:** for well-specified bulk experiments, a regular thinking tier such as `claude-sonnet-5` or GPT-5.6 Terra.

### worker-recovery

- **To-do heading:** `Brando to-do` (decisions and actions only Brando can take).
- **Eligible accounts and clients:** OpenAI work/Vals, personal and Stanford/school accounts; analogous Claude accounts; other supported clients across Macs and SNAP (candidates: Codex, Claude, Cursor, Grok, Antigravity). Authorized 10-09-2026.
