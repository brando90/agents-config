---
name: fork-sync
description: Use when onboarding Brando’s fork of a collaborator’s repository, syncing it with upstream before or after work, or auditing its branches, README, and agent rules.
---

<a id="fork-sync--repo-rules-fork-sync"></a>

# Keep a working fork in sync with upstream

Publish fork work to `origin` (`brando90/<REPO>`). Fetch from `upstream` with
its push URL set to `no_push`. Never push, open an issue or pull request, or
delete a branch on the upstream repository.

<a id="mode-1-onboard-a-new-fork"></a>
<a id="rule-tiers"></a>
<a id="placeholders"></a>

## Set up the fork

Verify its parent and default branch. Check the fetch URL even if a remote
named `upstream` already exists.

```bash
gh repo view brando90/<REPO> --json nameWithOwner,isFork,parent,defaultBranchRef
git remote -v
```

If missing, add `upstream` with
`git remote add upstream https://github.com/<UPSTREAM_OWNER>/<UPSTREAM_REPO>.git`.
Set `git remote set-url --push upstream no_push` and confirm `origin` points
to Brando’s fork. Fetch `origin`, then sync upstream on the fork's default
branch as described below before writing files.

Use the [template selection and placeholder examples](references/onboarding.md)
to install the research or software rules. Keep `AGENTS.md` and `CLAUDE.md`
byte-identical and put Brando's fork header above the verbatim upstream
README. Leave `.gitignore` alone unless Brando requests an edit. After
checking the files, stage them by name, commit, and push directly to the
fork's default branch.

```bash
git add -- AGENTS.md CLAUDE.md README.md .cursor/rules/
```

<a id="mode-2-sync-an-existing-fork-before--after-any-work"></a>

## Sync before and after work

On the fork's default branch (usually `main`), record the current commit
before fetching. If upstream has advanced, fast-forward when possible or
merge its default branch.

```bash
prev=$(git rev-parse HEAD)
git fetch upstream
git merge-base --is-ancestor upstream/<DEFAULT_BRANCH> HEAD || git merge --no-edit upstream/<DEFAULT_BRANCH>
```

**Check experiment inputs before any prompt or experiment.** If the merge
moved `HEAD`, inspect `git diff --stat "$prev"..HEAD`. Check everything under
`experiments/` and every shared file that an active or frozen experiment
reads or imports. If an upstream update touches one of its inputs, stop and
show Brando the exact diff before running or continuing that experiment.
For each new experiment, pin the upstream commit and input file hashes in
its `PROTOCOL.md` or manifest.

**Resolve conflicts by ownership.** For conflicts under `experiments/` keep
the fork’s files (`git checkout --ours -- experiments/...`) unless Brando
directs otherwise. Inspect the upstream diff for those paths, since the fork's
conflict resolution can hide a changed input in the merged tree. For
`README.md`, retain Brando’s top section, then `---`, then
`# Original README (upstream, unchanged below)` followed by the exact
upstream README.

**Finish both syncs.** Run the checks below and push `<DEFAULT_BRANCH>` to
`origin` if it moved. Start work on the synced branch. After the work passes
its checks, repeat the upstream sync and push to `origin`. If upstream is
unreadable (private, 404 or offline) or the histories cannot be joined,
record the exact reason and last synced commit in the commit message and reply.

<a id="mode-3-branch-hygiene-on-the-fork"></a>

## Bring fork branches back to the default branch

On research forks, put new work in
`experiments/NN_<descriptive_setup>_start_<DDMonYYYY>/` on the default branch.
Use [Rule 39](../../rules/research.md#trigger-rule-39) and
[experiment-dates](../experiment-dates/SKILL.md) for the folder convention.

Inspect `git diff <DEFAULT_BRANCH>..<branch>` for each other local or
`origin` branch. Merge unique work into the default branch. Use
`git merge -s ours <branch>` only after verifying every change already
landed or was superseded. Push the default branch without forcing. Delete
the merged fork branch with `git branch -d <branch>` and
`git push origin --delete <branch>` as applicable.

<a id="deterministic-verification-checklist-before-pushing"></a>

## Check the fork before pushing

- **Remotes and history.** Check `git remote -v` for the `no_push` upstream
  push URL. Fetch upstream and verify
  `git merge-base --is-ancestor upstream/<DEFAULT_BRANCH> HEAD` succeeds.
- **Instructions and README.** Run `cmp -s CLAUDE.md AGENTS.md`. Compare the
  README text below the marker byte for byte with
  `git show upstream/<DEFAULT_BRANCH>:README.md`. If upstream has no README,
  record that difference. Resolve all relative links in both instruction
  files, the README and `.cursor/rules/*.mdc`.
- **Project checks.** Run `python -m pytest -q` if tests exist and
  `ruff check .` if Python files changed. Check `git diff --check` and
  confirm any `.gitignore` edit was requested.
- **Model reviews.** Light and mid quality assurance require explicit
  opt-in under [Hard Rule 3](../../rules/safety-and-models.md#hard-rule-3).
  Apply [Rule 97](../../rules/safety-and-models.md#trigger-rule-97) for Mega QA.

[Canonical fork-sync skill](https://github.com/brando90/agents-config/blob/main/skills/fork-sync/SKILL.md)
