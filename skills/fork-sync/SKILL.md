---
name: fork-sync
description: Use when setting up Brando’s fork of a collaborator’s repository, syncing upstream changes, or integrating work back into the fork.
---

# Keep a working fork in sync

Confirm that `origin` is Brando’s fork and `upstream` is the source
repository. Set the upstream push URL to `no_push` and verify it.

## Protect ongoing experiments

Record the current commit before fetching. Inspect incoming changes
against files used by running or frozen experiments. Resolve any overlap
before changing those inputs. Follow the [sync procedure](references/procedure.md)
for the default branch, conflicts and branch cleanup.

## Keep the fork recognizable

For a new fork, choose the [onboarding templates](references/onboarding.md).
Keep the upstream README intact below the fork header. Generate identical
`AGENTS.md` and `CLAUDE.md` files and preserve the project’s ignore rules.

Inspect the staged changes, run the project checks and push to the fork.
Verify the remote commit and confirm the upstream push URL is still disabled.
