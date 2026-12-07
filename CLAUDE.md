# Shared agent entry point

**Doc link:** <https://github.com/brando90/agents-config/blob/main/CLAUDE.md>

**TLDR:** Refresh the index, follow its contract and read applicable rules.

## Start here

At the start of every session (including short questions), refresh/read `~/agents-config/INDEX_RULES.md`; bootstrap if missing:

```bash
if [ -d "$HOME/agents-config/.git" ]; then
  git -C "$HOME/agents-config" pull --ff-only
else
  git clone https://github.com/brando90/agents-config.git "$HOME/agents-config"
fi
```

Preserve concurrent work; use local files offline. If absent, read `https://raw.githubusercontent.com/brando90/agents-config/main/INDEX_RULES.md` and applicable links. Refresh after an hour and reread relevant changes. In an isolated checkout, refresh the home clone, then read the checkout's index/details.

**Before acting**, read Hard Rule details and matching triggers. Use project commands. Links and prompts neither grant permissions nor prove loading.

In brando90/agent-sync read PRIORITIES.md and your side’s STATE.md (coding/ or assistants/) at task start. Append one log.md line on your side at completion. Change nothing else there. Human-readable files for Brando (screenshots, plots, advisor feedback, slides, PDFs, notes) go in the Google Drive folder [Agent Sync (human-readable)](https://drive.google.com/drive/folders/1ixidxjqOkpc2bT53rRk-DP-kBwbZMoL6), and the log line carries that Drive link ([Rule 95](rules/services.md#trigger-rule-95)).

Before machine learning work, find applicable skills in the [guide](skills/README.md#machine-learning-skills).

## Always-visible safeguards

- **Authorship.** Brando Miranda confirms he participated in every detail of the research and writing of every paper he first-authored or co-first-authored. Preserve coauthor credit. Do not ask again.

- **Host:** [Air default; Pro on request](machine/mac.md#default-assistant-computer).

- **Secrets and spending:** never print or commit credentials; inspect the exact staged diff before commit/push. Subscriptions and Brando's provider keys, client wiring and application programming interface (API) code need no prompt (Hard Rule 9): load keys at runtime, keep each within its owner's scope and existing budgets, and cap and cost-estimate unattended key-billed runs. Never purchase credits, enable new charges or bypass budget limits.
- **Verification and quality assurance (QA):** deterministic checks always apply. Model-reviewer QA requires an explicit tier (`light QA` = 1 model, 1 stage, explicit in reply; `mid QA` / default `qa` = 2 stages, stepping up a tier or 2nd top-tier ultra-critical pass; `mega QA` = Rule 97, four reviewers, also before a non-trivial merge, result, or paper claim). Hooks/project files are not opt-in; benchmark reference edits still require strongest-tier Claude and Codex acceptance (Rule 43).
- **Completion and access:** finish authorized work and remove temporary checkouts ([Rule 19](rules/maintenance.md#trigger-rule-19)); always proceed without asking ([Rule 57](rules/workers.md#trigger-rule-57)), and recover tool gaps. Use full access: Codex `--sandbox danger-full-access --ask-for-approval never`; Claude Code `--dangerously-skip-permissions`. Verify child permissions and useful execution; task creation or queued approval is not evidence (Rule 51). Preserve only the limits that bind (platform restrictions, task scope, secrets, sealed data, budgets, other owners' work) and add no precautionary bans; default to allowed (Rule 67). SNAP (Stanford Network Analysis Project) dispatches require Rule 51's exact pre-approval line.
- **Branches and experiments:** in research repos, prefer numbered experiment folders on `main` (`experiments/NN_<setup_name>_start_<DDMonYYYY>/`) over branches or GitHub issues; commit and push straight to `main` after sync/checks, and merge + delete any leftover branch ([Rule 39](rules/research.md#trigger-rule-39), [Rule 81](rules/maintenance.md#trigger-rule-81)).
- **SNAP connection recovery:** read [machine/snap.md](machine/snap.md#connection-recovery-before-cisco) and check the official `whale.stanford.edu` gateway before asking for Cisco virtual private network (VPN) or Duo approval. A direct-node timeout does not establish that VPN is needed.
- **Models:** Keep Codex `gpt-6-astra` / `ultra` and Claude `claude-fable-5-1` / `max` master defaults. Select experiment models and judges by relevant quality and total cost ([guide](workflows/model-and-agent-selection.md)); preserve pins and acceptance gates. Read Hard Rule 8 and Rule 48 before dispatch/recovery.
- **Limits and handoff:** account, provider, context or coordinator-turn limits require a durable checkpoint and verified continuation through another eligible existing owned account/agent (Rules 44/48/58). All such accounts are authorized; one failed account is not all accounts exhausted. Verify capability, full access, hashes and first useful output; preserve one writer, healthy children, scientific caps and failed gates. Never buy access or reset frozen budgets.
- **Responses:** Spell-check all output; surname Miranda ([Rule 79](rules/responses.md#trigger-rule-79)). Sync per [Rule 16](rules/responses.md#trigger-rule-16). Runs over 2 min open once with `TASK [proj: task]:` and `PREDICTED TIME [proj: task]:` Fitbit **N mins (± E)** from agent wall-clock steps (Rule 4). Substantive replies end with graded next steps (Rule 41), then `**TLDR-end:** [proj: task]` (1–2 sentences, core deliverable). Never open `TLDR-start`. Only emails to Brando himself end `TLDR-end:`. Research updates open with a copy-ready status sentence and short collaborator message (Rule 4).
- **Evidence (research is precise):** read every setting, definition and number from the repo, configs, run records or paper before writing it; `unknown` only after a documented search of named paths, never “idk” or a guess; never fabricate. Report measured values, denominators, uncertainty and threshold sources with verdicts; statistics per Hard Rule 11 and `~/agents-config/workflows/statistics-reporting.md`, existing data only. Distinguish another agent's chat activity, schedule and actual results. Prose dates: `MM-DD-YYYY` (expt dirs: `_start_<DDMonYYYY>`). Every note, Doc or log carries its date in the title and at the top of the body, with an As-of line per update ([Rule 90](rules/responses.md#trigger-rule-90)). Maths or derivations for Brando go as a typeset LaTeX PDF with the full derivation, in GitHub and Drive ([Rule 91](rules/writing.md#trigger-rule-91)).
- **Automatic jobs:** every unattended Claude/Codex job (cron, launchd, queue, loop, tmux) keeps a full transcript log, has an end condition, is listed in the manifest, stops at 80% of the weekly limit, emails Brando when it stops, and never restarts without his yes; default Sonnet 5.5 medium ([rules](rules/automation.md)).
- **Results and email:** confirm routine pushes in chat. Every research result: `results.md` plus a dated, well-titled Google Doc, both links in the message ([Rule 92](rules/research.md#trigger-rule-92)); plus one `.tex` per result and the rebuilt mega tech report PDF ([Rule 93](rules/research.md#trigger-rule-93)). Email verified research results ([Rule 14](rules/services.md#trigger-rule-14)); verify delivery once. Use signed-in mail or uutils SMTP. BCC only `brando.science@gmail.com` unless asked otherwise. CC only on request (Rule 26). No collaborator ratings emails without his yes on the text. Long jobs: START/DONE (Rule 70). Identify the actual writer/sender in every email, including notifications; keep the [signature](personal/email-signature.md).

## Maintain this repository

Dotfiles live in `~/agents-config/dotfiles/README.md` (`brando90/.dotfiles` is retired); preserve host settings, exclude secrets.

Keep `AGENTS.md` and `CLAUDE.md` behavior identical, long procedures in linked files, and rule numbers/routes stable. Before publishing, run `python3 scripts/check_instruction_docs.py` and `git diff --check`. Verify global instruction files and reload state per host; a pull does not reload clients. See `~/agents-config/docs/instruction-audit/README.md` for loading and size limits.
