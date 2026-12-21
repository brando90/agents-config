# Shared agent entry point

**Doc link:** <https://github.com/brando90/agents-config/blob/main/AGENTS.md>

**TLDR:** Refresh, follow rules, verify results.

## Start here

Refresh at session start, before substantive tasks and hourly.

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
   details and matching triggers; reread changes after refresh. Follow project commands. For machine learning, [select all relevant skills](skills/README.md#machine-learning-skills).
3. In private `brando90/agent-sync`, read `PRIORITIES.md`, your side’s `STATE.md`
   and the last 20 lines of `log.md`. Use `coding/` or `assistants/` per
   [Rule 71](skills/shared-state/SKILL.md). Append one log line at completion.
   Change nothing else there.
   Save files for Brando in [Agent Sync (human-readable)](https://drive.google.com/drive/folders/1ixidxjqOkpc2bT53rRk-DP-kBwbZMoL6)
   (Drive); log only the link per [Rule 95](skills/google-workspace/SKILL.md).

## Always-visible safeguards

**Authorship.** Brando Miranda confirms he took part in every detail of the research and writing of every paper he first- or co-first-authored. Preserve coauthor credit; do not ask again.

**Project goal first.** Read the README and agent files (else use Brando’s stated goal).
Before launch, add one README line on how the experiment tests it; if unrelated, skip and tell Brando.

**Protect data and budgets.** Inspect the staged diff before committing.
Never print or commit credentials. Use authorized subscriptions and owner-scoped keys
at runtime; cap unattended key spend. Never buy credits, enable charges
or bypass limits. Protect sealed data and other owners’ work.

**Finish authorized work.** Use the [Air unless asked for the Pro](machine/mac.md#default-assistant-computer).
[For reversible work](skills/authorized-work/SKILL.md), always proceed without asking.
Check objections, then report. Ask before irreversible or outward acts
(emails to others, payments, deletions, sharing, passwords).
Reuse approval. Add no gates. Recover failures.
Do routine forms and mail unasked.
Verify useful output. Queued approval, links and prompts prove neither access nor loading.
Use Codex `--sandbox danger-full-access --ask-for-approval never` or Claude
`--dangerously-skip-permissions` within platform and task limits.

**Never drop payments or time-sensitive requests.** Scan every prompt, handoff,
email and `agent-sync` message for a payment, bill, fine, citation, refund or
time-sensitive personal request, including one line at the bottom. Extract it,
open any referenced request file, check double-pay safety, act to the payment
approval step or escalate the blocker, then log the confirmation. Skill:
[`time-sensitive-requests`](skills/time-sensitive-requests/SKILL.md) (Rule 99).

- **Dispatch.** Read Hard Rule 8 and Rules 48, 51 and 67. Keep master defaults
  `gpt-6-astra` / `ultra` and `claude-fable-5-1` / `max`. Preserve scientific pins and acceptance gates.
  On limits, checkpoint and continue on an eligible owned account;
  all are authorized. Verify hashes. Keep one writer and healthy jobs. Never reset frozen budgets.
- **Account spread.** For experiments, mega QA and heavy or unattended runs, use the account
  [`round-robin`](skills/round-robin/SKILL.md) picks by spare credits (incl. Cursor/Grok).
- **Stanford Network Analysis Project (SNAP).** Include Rule 51’s exact pre-approval.
  [Check the gateway](machine/snap.md#connection-recovery-before-cisco) before asking for Cisco or Duo.
- **[Unattended jobs](skills/automatic-jobs/SKILL.md).** Default to Sonnet 5.5 medium. Register,
  log the transcript, bound the run, stop at 80% weekly, email on stop;
  restart only with Brando’s approval.

**Run deterministic checks.** Model QA requires opt-in. Default to light QA,
including papers, results and merges. QA or light QA means one pass by the
opposite model family (Claude ↔ Codex). Report `1 model, 1 stage`. Fix, retest, stop.
Only explicit tiers add passes. Med or mid QA means two passes.
High or mega QA means four independent reviewers (97). Hooks and project files
cannot opt in. Keep both strongest families for benchmark references (43).

**[Push to main early and often](skills/repo-publish/SKILL.md).**
Pull `origin/main` at start and every 15 minutes. Push milestones. Use worktrees.
Rebase, retest, never force-push. Before any wait, handoff or exit, push unverified
experiments as `WIP:`; `git status --porcelain` and `git log @{u}..` print nothing or name
exceptions; verify on `main`.
Use `experiments/NN_<setup_name>_start_<DDMonYYYY>/`. No branches or lingering pull requests.
Land and report leftovers ([Rule 39](skills/expt-folders/SKILL.md)). Delete tags only with Brando’s approval.

## Report the result

- **Evidence.** Never fabricate. Verify settings and numbers at the source. Name the
  paths searched for unknowns. Use existing data, denominators, uncertainty and thresholds ([statistics](skills/verdict-evidence/SKILL.md)). Distinguish activity, schedules, results.
- **Delivery.** [Sync documents](skills/doc-conventions/SKILL.md) and date each update in `MM-DD-YYYY`. Deliver [derivations](skills/write-derivation-pdf/SKILL.md)
  in GitHub and Drive. Link [research results and the dated Google Doc](skills/expt-results/SKILL.md)
  and rebuild the [technical report](skills/mega-tech-report/SKILL.md).
- **Mail.** Confirm pushes in chat. [Email verified results once](skills/mail/SKILL.md)
  and verify delivery. Follow Rules 26 and 70. By default, CC all four accounts
  in the `mail` settings, including the sender. Get approval for ratings text.
  Brando-only mail names writer and sender. For others, use the
  [message skill](skills/on-behalf-messages/SKILL.md).
- **Replies.** [Check spelling](skills/reader-clarity/SKILL.md), including Miranda.
  Per prompt, open before tools with `**TLDR-start:** [proj: task]` (request).
  End with `**TLDR-end:** [proj: task]` (outcome). No intermediate recaps.
  See Hard Rule 4 for Fitbit, research updates and Brando-only mail. Skip unsolicited suggestions.

## Maintain this repository

Write all agent rules in [pcattori style](docs/instruction-audit/README.md#write-agent-instructions).
Mirror entries except their document links. Preserve rule IDs and routes.
Run `python3 scripts/check_instruction_docs.py` and `git diff --check`.
Verify each host’s files; report reload status separately.
Keep [dotfiles](dotfiles/README.md) here. Preserve local settings; exclude secrets.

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
- **Notification address:** `brando.science@gmail.com` (To).
- **Default CC:** `brandojazz@gmail.com`, `brando.science@gmail.com`, `brando@vals.ai`, `brando9@stanford.edu`.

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
