---
name: fork-sync
description: Onboard and maintain Brando's working forks of collaborator/upstream repositories: wire a read-only upstream remote (no_push), sync upstream before and after work, run the mandatory pre-prompt/experiment non-interference check, keep README.md's fork header above the unchanged upstream README, merge branches straight to main with numbered dated experiment folders, and stamp byte-identical AGENTS.md/CLAUDE.md plus .cursor/rules/*.mdc rules. Use when onboarding a new fork, syncing a fork with upstream, checking fork rules, or auditing fork hygiene.
---

# Fork Sync & Repo Rules (`fork-sync`)

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/fork-sync/SKILL.md>

**TLDR:** Keep `brando90/<repo>` separate from read-only `upstream` (`push` disabled via `no_push`), sync `upstream/<default_branch>` into `main` before and after work, **stop and report** if `upstream` modified active/frozen experiment inputs, preserve Brando's top section in `README.md` above `# Original README (upstream, unchanged below)`, and mirror `judge-reference-anchoring`'s `AGENTS.md`, `CLAUDE.md`, and `.cursor/rules/*.mdc` layout.

---

## Rule Tiers

Pick the tier matching the fork before instantiating [`templates/`](templates/):

| Tier | When to use | Files stamped |
|---|---|---|
| **ML research fork** *(default)* | Research repos with experiments, benchmarks, judges, or papers (modeled on `brando90/judge-reference-anchoring`) | Byte-identical `AGENTS.md` + `CLAUDE.md` (all 6 sections), all 5 `.cursor/rules/*.mdc` files (`repo-rules.mdc`, `experiment-folders-on-main.mdc`, `merge-to-main.mdc`, `ml-research-standards.mdc`, `result-clarity.mdc`), and `README.md` fork header |
| **Non-ML / software fork** | Code/tooling forks without ML experiments or benchmarks | Byte-identical `AGENTS.md` + `CLAUDE.md` (core fork-sync + branch-hygiene + verification sections), `.cursor/rules/repo-rules.mdc` + `.cursor/rules/merge-to-main.mdc` (add `experiment-folders-on-main.mdc` only if the fork holds `experiments/`), and `README.md` fork header |

---

## Placeholders

Fill every placeholder below before writing files into the target fork:

| Placeholder | Meaning | Example (`mixture-of-graders`) |
|---|---|---|
| `<REPO>` | Repository name | `mixture-of-graders` |
| `<UPSTREAM_OWNER>` | Upstream GitHub owner/org | `eric-h-chen` |
| `<UPSTREAM_REPO>` | Upstream repo name (usually `<REPO>`) | `mixture-of-graders` |
| `<DEFAULT_BRANCH>` | Default branch on `origin` and `upstream` | `main` |
| `<DATE>` | Today's local date (`YYYY-MM-DD`, `America/Los_Angeles`) | `2026-11-29` |
| `<FORK_PURPOSE>` | One-sentence description of what Brando runs in this fork | `Brando's primary working fork for CoT-Judge / Mixture-of-Graders experiments, kept separate from Eric Chen's upstream repository.` |
| `<SHARED_PATHS>` | Repo-relative paths read/imported by active or frozen experiments (non-interference guard) | `` `src/`, `data/`, `analyze_correlations.py`, `correlation_analysis.py`, `correlation_utils.py`, `diagnose_matching.py`, `requirements.txt`, `run_judges_claude.sh` `` |
| `<SISTER_REPOS>` | Related `brando90/*` repositories to cross-link rather than duplicate | `brando90/veribench`, `brando90/trustworthy-theorem-judges`, `brando90/judges-dont-need-psychometrics-or-corr`, `brando90/cert-judge`, `brando90/judge-reference-anchoring` |

---

## Mode 1: Onboard a New Fork

1. **Verify fork identity and upstream parent:**
   ```bash
   gh repo view brando90/<REPO> --json nameWithOwner,isFork,parent,defaultBranchRef
   git remote -v
   ```
   Confirm `origin` points to `brando90/<REPO>`. If `upstream` is missing, add it and disable push immediately:
   ```bash
   git remote add upstream https://github.com/<UPSTREAM_OWNER>/<UPSTREAM_REPO>.git
   git remote set-url --push upstream no_push
   ```
2. **Sync `upstream/<DEFAULT_BRANCH>` into `<DEFAULT_BRANCH>` first:**
   ```bash
   git fetch origin
   git fetch upstream
   git merge --no-edit upstream/<DEFAULT_BRANCH>   # or --ff-only if clean fast-forward
   git push origin <DEFAULT_BRANCH>
   ```
3. **Stamp instruction files from [`templates/`](templates/):**
   - Instantiate `AGENTS.md` and `CLAUDE.md` from [`templates/AGENTS_CLAUDE.md.tmpl`](templates/AGENTS_CLAUDE.md.tmpl) (for Non-ML forks, keep Sections 1, 2/branch hygiene, and 5; omit ML-specific sections if inapplicable) and ensure they are **byte-identical** (`cmp -s CLAUDE.md AGENTS.md`).
   - Instantiate `.cursor/rules/*.mdc` from `templates/*.mdc.tmpl` according to the chosen Rule Tier.
   - Prepend [`templates/README_FORK_HEADER.md.tmpl`](templates/README_FORK_HEADER.md.tmpl) to the top of `README.md`, followed by `\n---\n\n# Original README (upstream, unchanged below)\n\n`, keeping upstream's `README.md` **verbatim** below it.
   - Never edit `.gitignore` unless Brando explicitly asks.
4. **Verify, commit with explicit pathspecs, and push straight to `origin/<DEFAULT_BRANCH>`:**
   ```bash
   git add -- AGENTS.md CLAUDE.md README.md .cursor/rules/
   ```
   Run the deterministic verification checklist below before `git push origin <DEFAULT_BRANCH>`.

---

## Mode 2: Sync an Existing Fork (Before & After Any Work)

1. **Pre-work sync (mandatory before any task or prompt/experiment):**
   ```bash
   prev=$(git rev-parse HEAD)
   git fetch upstream
   git merge-base --is-ancestor upstream/<DEFAULT_BRANCH> HEAD || git merge --no-edit upstream/<DEFAULT_BRANCH>
   ```
   Push `<DEFAULT_BRANCH>` to `origin` if it moved. Never start work on a stale `<DEFAULT_BRANCH>`.
2. **Mandatory pre-prompt / experiment non-interference check:**
   Whenever `upstream/<DEFAULT_BRANCH>` brings in new commits (`$prev != $(git rev-parse HEAD)`):
   - Inspect `git diff --stat "$prev"..HEAD`.
   - Verify nothing from `upstream` modified:
     - anything under `experiments/`, or
     - any shared file active or frozen experiments read or import (`<SHARED_PATHS>`).
   - **If an upstream update touches any file used by an active or frozen experiment: STOP and report the exact diff to Brando before running or continuing that experiment.** Never silently run a prompt or experiment on altered upstream inputs.
   - Pin the `upstream/<DEFAULT_BRANCH>` commit SHA and input file hashes in every new experiment's `PROTOCOL.md` / manifest.
3. **Merge conflict resolution rules:**
   - `experiments/`: resolve conflicts in favor of **this fork** (`git checkout --ours -- experiments/...`) unless Brando directs otherwise.
   - `README.md`: keep Brando's top section, then `---`, then `# Original README (upstream, unchanged below)`, then upstream's `README.md` verbatim below.
4. **Unreachable or non-joinable upstream:**
   - If `upstream` cannot be read (e.g., private/404/offline) or histories cannot be joined, state the exact reason and last synced SHA plainly in the commit message and reply; never skip silently.
5. **Post-work sync:**
   - After finishing work and passing deterministic checks, sync with `upstream/<DEFAULT_BRANCH>` again and push `<DEFAULT_BRANCH>` to `origin` so the fork holds both upstream's newest commits and our work.
   - **Never push to, or open a PR or issue on, `<UPSTREAM_OWNER>/<UPSTREAM_REPO>`.**

---

## Mode 3: Branch Hygiene on the Fork

- In research forks, prefer numbered dated experiment folders on `<DEFAULT_BRANCH>` (`experiments/NN_<descriptive_setup>_start_<DDMonYYYY>/`, per [Rule 39](../../rules/research.md#trigger-rule-39) and [`experiment-dates`](../experiment-dates/SKILL.md)) over feature branches, PRs, or GitHub issues.
- If any non-`<DEFAULT_BRANCH>` branch exists locally or on `origin`:
  1. Inspect `git diff <DEFAULT_BRANCH>..<branch>` so no unique work is lost.
  2. Merge it into `<DEFAULT_BRANCH>` by default (no force-push; use `git merge -s ours <branch>` only after verifying all its contents are already landed/superseded on `<DEFAULT_BRANCH>`).
  3. Push `<DEFAULT_BRANCH>` to `origin` and delete the merged branch (`git branch -d <branch>`, `git push origin --delete <branch>`) so only `<DEFAULT_BRANCH>` remains on `origin`.
- **Never touch or delete branches on read-only `upstream`.**

---

## Deterministic Verification Checklist (Before Pushing)

1. `git remote -v` shows `upstream` push URL is `no_push`.
2. `git fetch upstream && git merge-base --is-ancestor upstream/<DEFAULT_BRANCH> HEAD` succeeds.
3. `cmp -s CLAUDE.md AGENTS.md` exits `0`.
4. Text below `# Original README (upstream, unchanged below)` in `README.md` matches `git show upstream/<DEFAULT_BRANCH>:README.md` verbatim (or record exact difference if upstream has no `README.md`).
5. All relative Markdown links in `AGENTS.md`, `CLAUDE.md`, `README.md`, and `.cursor/rules/*.mdc` resolve on disk.
6. Project deterministic checks pass (`python -m pytest -q` if tests exist, `ruff check .` if Python files changed, `git diff --check` is empty, `.gitignore` untouched unless requested).
7. Light and mid QA are **explicit opt-in only** per Hard Rule 3. Mega QA is [Trigger Rule 97](../../rules/safety-and-models.md#trigger-rule-97).
