---
name: secrets
description: Use when a task touches credentials, tokens or keys, before committing or pushing a diff, or before asking Brando for a key or password.
---

# Protect and find credentials

1. **Before every commit or automated push,** inspect the exact staged diff and filenames for API keys, tokens, passwords, `.env*` (including `.env.local` and `.env.prod`), `*.pem`, `*.key`, `id_rsa*`, `credentials*`, anything under the key directory in your `secrets` settings, and assignments matching `(api[_-]?key|token|password|secret|auth|bearer)\s*[:=]\s*["']?[A-Za-z0-9_\-/+]{16,}`.
2. **On a match,** abort and name the file and line without printing the value. Treat a pushed secret as compromised and rotate it immediately; existing clones can retain it after a history rewrite.
3. **If the owner tells you to commit a secret anyway,** push back. Confirm twice before honoring the override, then still rotate the secret afterward.
4. **To use a secret,** reference an environment variable, the key directory or `~/.ssh/config`. Load it transiently into the authorized tool or environment and never print the value.
5. **When listing keys, tokens, configs or credentials** in the key directory, `~/.ssh/` or `~/.config/`, use `ls -la` so hidden files appear.
6. **Before asking the owner for a credential,** run `ls -la` on the key directory and check the relevant local and configured cluster stores. Resolve shared-store symlinks and scan each distinct store once, over an authorized SSH connection or private runner. Check the common non-model files and provider key files named in your `secrets` settings, within [Hard Rule 9](../model-budget/references/model-and-budget.md#hard-rule-9)'s secret, owner-scope and budget limits. Compare credentials on the host and return only matching paths, masked identifiers and scan coverage. Report inaccessible hosts as unverified. Verify sponsor and project ownership from account metadata when available.

## Rules of engagement

- **Authorized:** reading the credential stores, loading secrets transiently, aborting a commit or push on a match, and rotating a pushed secret immediately.
- **Ask only when:** the stores above hold no match (report unreachable hosts as unverified), or the owner insists on committing a secret (confirm twice).
- **Ends when:** the staged diff has been inspected with no match left, or the credential check has returned matching paths, masked identifiers and scan coverage, with no value printed.

**Rule aliases:** [Hard Rule 1](references/protect-secrets.md#hard-rule-1), [Guideline Rule 18](references/credential-stores.md#guideline-rule-18), [Guideline Rule 21](references/credential-stores.md#guideline-rule-21)
