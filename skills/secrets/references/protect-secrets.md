# Protect secrets

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/secrets/references/protect-secrets.md>

**TLDR:** Full rule text for the `secrets` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Hard Rule 1

**Keep credentials out of Git.** Before every commit or automated push, inspect the exact
staged diff and filenames. Look for API keys, tokens, passwords, `.env*` (including
`.env.local` and `.env.prod`), `*.pem`, `*.key`, `id_rsa*`, `credentials*`, anything
under `~/keys/`, and high-entropy assignments matching
`(api[_-]?key|token|password|secret|auth|bearer)\s*[:=]\s*["']?[A-Za-z0-9_\-/+]{16,}`.

- On a match, abort and identify the file and line without printing the value.
  Treat a pushed secret as compromised and rotate it immediately. Existing clones
  can retain it after a history rewrite.
- Push back even if Brando explicitly says to commit a secret. Confirm twice before
  honoring an override, then still rotate it afterward.
- Use environment variables or references to `~/keys/` or `~/.ssh/config` for secrets.
