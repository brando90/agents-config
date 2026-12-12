---
name: cli-accounts
description: Use when adding a Claude Code or Codex account profile, wiring its shell wrappers on a Mac or a SNAP node, or checking which account a CLI session bills.
---

# Add a CLI account profile

1. **Before you add an account,** give it its own directory. Each CLI takes its identity from one variable, `CLAUDE_CONFIG_DIR` (Claude Code) or `CODEX_HOME` (Codex); the [account table](references/multi-account-agent-clis.md#the-one-idea) lists each directory. Never export it: the wrapper sets it per call, so plain `claude` and `codex` keep the personal account.
2. **On the Mac,** define `<cli>-<account>` and the full-trust `<cli>d-<account>` in `~/.zshrc` as functions, not aliases (zsh does not expand aliases inside function bodies), then log in under the variable: `/login` in Claude Code, `codex login` in Codex ([commands](references/multi-account-agent-clis.md#1-mac--claude-code-under-a-new-account), Codex in the next section). Give Codex a mode 700 directory with its own `config.toml` (it inherits nothing from `~/.codex`) and start its wrapper with `env -u OPENAI_API_KEY`: a stray key silently switches Codex to API billing. With no browser, drive the login from a pty and scrub its log: it holds the Claude setup token in cleartext.
3. **To check which account a session bills,** read the profile's own record: `oauthAccount` in `<dir>/.claude.json` (the login never says which org you picked) or `codex login status` under `CODEX_HOME=<dir>`.
4. **On SNAP,** keep runtime and profile node-local, never on DFS, and share only the grant file ([SNAP section](references/multi-account-agent-clis.md#3-snap--the-same-accounts-on-every-node) and its scripts table). Use a setup token for Claude Code, not a copied credential file: refresh tokens rotate, so shared credentials log the other machines out. For Codex pick `AUTH_MODE=copy` (default) or `device` (a grant per node, for long unattended runs).
5. **Before you dispatch onto a new profile,** probe each model you plan to use: an unentitled one answers `Usage credits are required for this model`. Give `deploy_cc.sh` an explicit `--model` when its default is not entitled.
6. **When you pick a SNAP worker's profile,** default to the personal launcher; payer-named profiles stay on their own accounts. Never dispatch an unattended full-permission SNAP worker on the enterprise-managed Codex profile: its policy downgrades approval, sandbox and web search.
7. **When you add a profile,** register it in `scripts/agent_board.py` (`CONFIGS`, `WRAPPERS`, `SECTION_TITLES`), `scripts/deploy_cc.sh` (the `--profile` case arms) and `INDEX_RULES.md` (the account abbreviation), or `--resume-dead` resumes its sessions under the personal wrapper. Then run `python3 scripts/tests/test_agent_board_resume.py` and `python3 scripts/tests/test_dispatch_scripts.py`.
8. **When you write an account's scripts,** keep five guardrails: identity guard before sharing; credentials on stdin, never argv; the wrapper scrubs the inherited environment; grants mode 600, owned by you, never a symlink, re-checked at every launch; runtime binaries content-addressed, never overwritten in place. On the Mac, compute the credential's Keychain entry `Claude Code-credentials-<first 8 of sha256(config dir path)>`; never fall back to the bare entry for another profile: that is the personal login.
9. **After each install,** run the [live probes](references/multi-account-agent-clis.md#verification--what-was-actually-probed-09-16-2026-from-the-mac-orchestrator) on the Mac and on every node the push reaches: a wrapper on `PATH` is not evidence that the profile is installed. On the Mac the wrappers are zsh functions, so call them through `zsh -ic`. For failures, see the [troubleshooting table](references/multi-account-agent-clis.md#troubleshooting).

## Rules of engagement

- **Authorized:** every step above, for the requested account.
- **Ask only when:** the rules name no case.
- **Ends when:** the live probes answer on the Mac and on every node pushed to, and both tests pass.
