# Maintenance: detailed rules

**Doc link:** <https://github.com/brando90/agents-config/blob/main/rules/maintenance.md>

**TLDR:** Read the matching sections when routed here by `~/agents-config/INDEX_RULES.md`.

## Hard Rule 2

**Fetch at task start and verify before pushing.**

1. Fetch at task start to base work on current `main` and catch overlapping work.
   Each piece of work lives in `experiments/<name>/` on `main`, never in a
   long-lived branch or pull request. [Trigger Rule 39](research.md#trigger-rule-39)
2. Before any `git push`, run `git fetch origin && git status -sb`. If upstream advanced,
   run `git pull --rebase` or rebase onto the updated base, then rerun the relevant tests.
   If you hold an unpushed merge commit, `git fetch` and merge `origin/main` instead,
   because a rebase flattens the merge. This exception applies wherever another rule
   says `git pull --rebase`.
   Never force-push. Never clobber someone else's in-flight edits.
3. Check the diff for secrets, unintended changes and broken imports. Never fabricate
   unavailable source content. Mark it unresolved. Run the relevant deterministic checks and report observed
   results and limitations.
4. Commit and push directly to `main`, following the owner's standing instruction.
   Do not create a branch or pull request for that work. Use
   `experiments/NN_<setup_name>_start_<DDMonYYYY>/` as the canonical record.
   Shared files such as `README.md`, `AGENTS.md`, `CLAUDE.md` and the manuscript
   stay where they belong. If the repository's default branch is not `main`,
   push that branch the same way.
   [Trigger Rule 81](#trigger-rule-81)

## Hard Rule 6

**Refresh agents-config before each new non-trivial request.** Run
`git -C ~/agents-config pull --ff-only`. Reread
`~/agents-config/INDEX_RULES.md` and any changed machine or workflow files relevant to
your environment. In long sessions, check `date` and refresh when an hour has elapsed since
the last pull. Publish only verified changes you own. Apply Hard Rule 3 for model review.

## Hard Rule 7

**Use the supported update hook and package manager.** Claude Code's `SessionStart`
hook in `~/.claude/settings.json` runs `~/agents-config/scripts/auto-update-tools.sh`
at each session start. Major tools include `codex`, `claude` / `clauded` and
`antigravity` (install per https://antigravity.google). Extras include Cursor, Mistral,
Harmonic and Axiom. If a tool looks stale, use its package manager or give a one-line
reminder with the exact update command. For a Homebrew-installed binary, use Homebrew
and never assume `npm`.
Never install or use the deprecated Gemini CLI.

## Trigger Rule 6

**Reread and publish agents-config edits.**

_Trigger: you or the user modify a file under `~/agents-config/`._

Reread the changed files. Keep project-level references, such as a project's `CLAUDE.md`,
consistent. Commit and push before starting the next task.

## Trigger Rule 7

**Open a short pull request only when a direct push is blocked.**

_Trigger: creating a pull request._

Owner repositories do not open a pull request by default. Commit and push
directly to `main` under [Trigger Rule 81](#trigger-rule-81). Use this format
only when branch protection rejected that push, or when the change is in a
repository the owner does not push. Say so when that is the reason. Never
force-push.

- Start with **Summary** (at most 10 concise bullets, fewer for small changes).
- Follow with **Test plan** (2–3 bullets). Include links to the experiment-folder Markdown
  report and relevant docs. Link an existing Weights & Biases (W&B) report when relevant.
  Create one only on explicit request.
- Use an optional **Appendix** for extended context or file lists. Keep the summary
  self-contained for readers who stop there.

## Trigger Rule 8

**Commit and push immediately after verification.**

_Trigger: deterministic checks pass and any quality assurance (QA) Brando requested
under Hard Rule 3 returned PASS or FIXED with zero critical issues._

Run `git commit` and `git push` without asking. Escalate to Brando only for a
requested QA result of FAIL or CRITICAL_ISSUES > 0. Major-only issues in inactive files,
such as archives or historical results, do not block the commit.

## Trigger Rule 11

**Publish ultimate-utils to PyPI.**

_Trigger: QA passes on `~/ultimate-utils/` and changes are pushed to `master`._

1. Increment the patch `version` in `~/ultimate-utils/pyproject.toml`
   (for example, `0.10.3` → `0.10.4`).
2. Commit and push the version bump to `master`.
3. Build, check and upload with `cd ~/ultimate-utils && bash scripts/publish_to_pypi.sh`.
   The script authenticates with `~/keys/push-pypi-all.txt`. Users upgrade with
   `pip install ultimate-utils --upgrade`.

## Trigger Rule 17

**Finish the authorized task end to end without stopping to ask.**

_Trigger: any user task._

Run the smoke check, full end-to-end work and deterministic verification. Run model review
only if Brando requested it under Hard Rule 3. If checking mid-task, start with the
deterministic checks. Commit and `git push` under Trigger Rule 8 before reporting.
Stop after the smoke check only on an explicit request such as "smoke only" or
"stop after smoke".

## Trigger Rule 18

**Land appendix, numeric refresh and small polish branches on `main`.**

_Trigger: changes are limited to appendices (for example,
`paper_latex_and_notes/.../9*_appendix*.tex`), factual or numeric refreshes from a
completed evaluation (including abstract numbers consistent with appendix tables), small
polish or sections few reviewers read closely._

1. Run `git diff --stat origin/main...<branch>` and read the diffs.
2. For changes within scope, push directly to `main` after `git pull --rebase` (or
   after merging `origin/main` if you hold a merge commit). Do not open a pull request
   unless branch protection blocks that push.
3. Hold and ask if the diff changes substantive claims beyond consistency with new appendix
   numbers. This includes the abstract argument, introduction framing, method definitions
   or new headline evaluation numbers. Honor an explicit "don't push to main".

## Trigger Rule 19

**Keep one canonical project and remove finished temporary checkouts.**

_Trigger: creating a worktree, temporary clone or file/folder directly in `~`,
`~/Documents` or `~/Desktop`, completing or canceling that task, or landing a temporary checkout._

**Choose the checkout and owner.** Reuse a suitable owned checkout first. For a worktree,
use the app's managed location or `~/.worktrees/<project>/<task>`. On compute hosts, use
approved job storage. Keep temporary clones out of the project list and off sibling paths
such as `~/project-wt-*` or `~/project-task*`. Record the canonical path, temporary path
and cleanup owner in the task checkpoint. Keep distinct source, data and publishing repos
separate. The worker owns cleanup before completion. The dispatcher takes over if it exits.

**Inspect before removal.** Check registered worktrees, processes and their working
directories, scheduled consumers and active owners. Inspect staged and unstaged changes,
untracked and ignored files, all local refs and unpublished commits, including detached
commits. A clean `git status` or merged branch still needs these checks. Preserve active
or shared work and locked worktrees. Never stop another owner's process to clean up or
delete unique work based on age.

**Verify preservation.** Confirm the intended changes landed and needed results, checkpoints,
private and ignored artifacts reached the canonical project or experiment. Check transfers
against the originals. For canceled or unfinished work, retain the smallest sufficient
recovery package: needed Git history, patches for staged and unstaged changes, untracked
and ignored artifacts, and restoration instructions. Apply the secret and private-data rules.
Verify recovery before removing the checkout. If unresolved, record and report the exact
remaining work, reason, owner and cleanup condition.

**Remove the owned checkout before reporting completion.**

- From a surviving checkout run `git worktree remove <path>`. Respect dirty and locked
  checks. Use the owning app's supported archive or removal operation for its worktrees
  after preserving needed ignored files. Remove standalone temporary clones only after
  verifying all needed refs and files elsewhere.
- Prune only confirmed stale registrations. Verify the old folder is gone, remaining
  registrations resolve and the canonical project works.
- Remove merged task branches with `git branch -d <name>` and
  `git push origin --delete <name>`. Preserve active, shared, release and integration
  branches. If squash or rebase makes `-d` refuse, inspect `git log <branch> --not main`
  and verify the landing and recoverable history before any deliberate forced deletion.
- Remove the actual retired copy. Renames, Finder hiding, full-copy archives and symlinks
  leave cleanup incomplete. Use a temporary compatibility link only for a verified live
  consumer. Record its owner and removal condition, update the consumer, then remove
  the link and checkout. Keep only the recovery evidence still needed.

**Keep new entries out of `~`, `~/Documents` and `~/Desktop`.** This includes dated
task folders (`<task>-MM-DD-YYYY`), smoke/test/audit/evidence folders, `*_worktrees` or
`*_runs`, copies such as `<project>-dt`, loose logs, notes and configs. Use these locations:

- Repository work in its canonical project, with experiments under `experiments/`.
- Worktrees under `~/.worktrees/<project>/<task>` or the app's managed location.
- Scratch files in the session scratchpad or `~/.agent-tasks/<MM-DD-YYYY>-<task>/`.
  Remove them at task end.
- Durable non-repository evidence, screenshots and receipts for Brando in
  `~/Documents/agent-reports/<MM-DD-YYYY>-<task>/` with the Google companion.
  [Rule 16](responses.md#trigger-rule-16)
- Tool logs and configs in `~/.config`, `~/.cache` or the tool's dot folder. Redirect or
  remove stray files a tool drops into `~`.

At task start, run
`python3 ~/agents-config/scripts/home_clutter_audit.py --snapshot <scratch>/home.json`.
Before reporting completion, run it with `--diff` on that file. Move or remove each new
entry, or record its reason, owner and removal condition in the checkpoint. For existing
clutter, run the script without arguments. Apply the same checks before moving or removing
finished agent-made items. List items with unclear ownership or uniqueness for Brando.
Leave Brando's own folders alone.

**Sweep for abandoned checkouts.** Start and end any task that creates a worktree, and
investigate any leftover checkouts, with
`python3 ~/agents-config/scripts/stale_checkout_sweep.py --conservative --json`.
Reconcile each result under the [cleanup workflow](../workflows/checkout-cleanup.md).
The sweep covers `~/.worktrees`, `~/.codex/worktrees`, `~/.cursor/worktrees` and
worktrees registered by repos in `~`. Conservative removal requires an inactive, unlocked
checkout untouched for 24 hours, no local or ignored files or hidden index changes, a HEAD
landed on the remote default branch, and preserved recovery history. Leave app-managed
worktrees to their apps. For each KEEP, reconcile owners and dependencies, then land
authorized work or verify a recovery package before removing it. Never override KEEP based
on age. If a limit stops the owner, list its worktrees in the checkpoint and have the
continuation agent finish and remove them. [Rule 44](workers.md#trigger-rule-44)

**Run the daily backstop as well as task cleanup.** Follow the
[daily checkout-cleanup workflow](../workflows/checkout-cleanup.md). Verify the recurring
job is active in the Codex app. For unattended runs, use `--conservative`, check active
owners and scheduled consumers, then apply only explicit `--only` paths after a successful
fetch. Keep unresolved work with its reason. Never force removal, delete task branches in
this backstop or count a symlink alias as a second clone. Fix contradictory path examples
at their source.

**Keep `--new-project` out of `agy` commands.** Each `agy -p` starts an isolated
conversation under `default-cli-project` (`CLI Project`). The extra flag writes permanent,
non-deduplicated UUID JSON in `~/.gemini/config/projects/` and leaves "No conversations yet"
entries in Antigravity Desktop because the GUI hides `CORTEX_TRAJECTORY_SOURCE_CLI`
trajectories. Omit the flag in evaluation scripts and QA prompts. Backstop with
`python3 ~/agents-config/scripts/prune_agy_ghost_projects.py --apply`, installed by
`install_agy_project_prune.sh` as the Sunday 04:00 AM LaunchAgent
`com.brando.agy-project-prune`.

## Trigger Rule 81

**Land finished work on `origin/main` immediately.**

_Trigger: work in any Brando repository, by any agent or host, passes deterministic checks
and any requested QA returns PASS or FIXED with no critical issues._

1. Commit and push directly to `main`, following the owner's standing instruction.
   Inspect changes and preserve concurrent work: `git pull --rebase` before pushing
   (`git fetch` and merge `origin/main` if you hold a merge commit), never force-push,
   and never clobber someone else's in-flight edits. Do not create
   a branch or pull request for that work. Each piece of work lives in
   `experiments/<name>/`
   on `main`, never in a long-lived branch. Use
   `experiments/NN_<setup_name>_start_<DDMonYYYY>/` as the canonical record.
   Shared files such as `README.md`, `AGENTS.md`, `CLAUDE.md` and the manuscript
   stay where they belong.
   [Trigger Rule 39](research.md#trigger-rule-39) [Hard Rule 2](#hard-rule-2)
2. Track the user's `origin/main` from local `main`. Never set a read-only mirror such
   as `vals/main` as its upstream or force-update `main`. When the default branch is
   not `main`, push that branch with the same rebase rule.
3. Land without asking whether to merge, and do not park finished work on a branch or
   open pull request. If a tool created a temporary checkout branch with no merge
   commits, rebase it onto current `main`, fast-forward `main` to its tip with
   `git push origin HEAD:main`, and delete the temporary branch once
   `git merge-base --is-ancestor <tip> origin/main` holds. Land any other leftover branch or pull request under
   [Trigger Rule 39](research.md#trigger-rule-39), which merges it. Remove worktrees
   under Trigger Rule 19.

If branch protection rejects the direct push, say so and stop. Do not force-push.
Open a pull request only in that case. Honor an explicit "don't push to main",
failed verification or requested QA FAIL, other owners' work, and Rule 43's
two-family acceptance for benchmark references. Never bypass those requirements.
A repository the owner does not push keeps that project's own review path.

## Guideline Rule 14

**Follow direct instructions immediately.** Send when told to send. Ask for
confirmation only for a truly destructive action, such as force-pushing to `main` or
deleting production data.

## Guideline Rule 15

**Reference docs by path and load them on demand.** Cite paths as text, such as
`~/agents-config/machine/mac.md`. A reference here is a written path to a document.

## Guideline Rule 16

**Write all agent rules in pcattori style.** When creating or revising agent instructions,
read the [authoring guide](../docs/instruction-audit/README.md#write-agent-instructions). Apply it to shared and
project entries, Cursor rules, skills, and instructions that templates or hooks generate.

**Keep agents-config and installed instructions consistent.** Keep `INDEX_RULES.md`,
`README.md` and listed paths accurate. Mirror shared behavior reminders in Codex's
`AGENTS.md` and Claude's `CLAUDE.md`. Keep the full rule here or in its linked workflow.
On host setup, verify global files are nonempty and resolve to intended content.
Preserve local instructions when repairing links. Report the host, expanded paths and
whether the running agent actually reloaded them.

## Guideline Rule 18

**Use `ls -la` in credential and config directories.** Include hidden files when
listing keys, tokens, configs or credentials in places such as `~/keys/`, `~/.ssh/`
and `~/.config/`.

## Guideline Rule 21

**Check credential stores before asking Brando.** Start with `ls -la ~/keys/` and
check the relevant local and configured cluster stores. Resolve shared-store symlinks and
scan each distinct store once over an authorized SSH connection or private runner.

- Common non-model files include `master_hf_token.txt` (HuggingFace),
  `brandos_wandb_key.txt` (W&B), `.brando90_github_token.txt` (GitHub),
  `push-pypi-all.txt` (PyPI) and `gmail_app_password.txt` (Gmail SMTP).
- Check provider files such as `anthropic_*`, `openai_*`, `gemini_*`, `aristotle_*` and
  Mistral keys. Use Hard Rule 9's secret, owner-scope and budget limits.
- Compare credentials on the host. Return only matching paths, masked identifiers and
  scan coverage. Report inaccessible hosts as unverified. Verify sponsor and project
  ownership from account metadata when available.
- Load secrets transiently into the authorized tool or environment. Never print values.

## Guideline Rule 22

**Let nvm select Node in `.bashrc`.** Source `nvm.sh` to put the active Node bin
first. Remove hardcoded version prepends such as
`export PATH=".../.nvm/versions/node/v24.14.0/bin:$PATH"` so
`npm install -g <tool>` updates the binary the shell runs after `nvm install`.
See the "npm globals — update loop gotcha" section. [SNAP guide](../machine/snap.md)

## Guideline Rule 23

**Send authorized email from a signed-in Brando account.** Use the client's mail
connector, or `uutils.emailing.send_email_smtp()` from `~/ultimate-utils/` with
`smtp_pass_file="~/keys/gmail_app_password.txt"`. Send when asked without waiting for
a preferred sender.

Follow Trigger Rule 26, including on Rule 70 run notices. Default BCC to
`brando.science@gmail.com` only. Add other Brando inboxes or visible CC only on request.
Preserve primary addressees and collaborator copies. For external mail,
use the [on-behalf messaging skill](../skills/on-behalf-messages/SKILL.md).
[Email signature](../personal/email-signature.md) · [Contacts](../personal/contacts.md)

## Guideline Rule 24

**Recompile and commit paper PDFs after a semantic `.tex` edit.** Follow mandatory
Trigger Rule 35.
