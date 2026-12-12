# Find credentials before asking

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/secrets/references/credential-stores.md>

**TLDR:** Full rule text for the `secrets` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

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
