---
name: pi-local-herdr
description: Use when running Pi with Gemini for VeriBench or with Ollama on this Mac, continuing a saved task, checking Pi on the configured remote hosts, or repairing the installed Herdr integrations, machine profiles, or input settings.
---

<a id="local-pi-and-herdr"></a>

# Run Pi or recover a Herdr connection

Start in the working repository. Choose the launcher that matches the task's
model and budget. A switch from Gemini to local inference takes an explicit
handoff. Use this skill for the installed Pi and Herdr setup. For unrelated
remote-job scheduling, use the [remote dispatch workflow](../../workflows/remote-job-dispatch.md).

<a id="gemini-for-veribench"></a>

## Run authorized VeriBench work with Gemini

Run `~/.local/bin/pi-gemini` interactively or add `-p "task"` for one task.
The default is `google/gemini-3-flash-preview` with minimal thinking and an
8,192-token output limit. To select another Google model within the
experiment's pins, use `PI_GEMINI_MODEL=gemini-3.1-pro-preview pi-gemini`.

This launcher sends the prompt and context to Google using Allen's existing
VeriBench key. Brando authorized this route and its setup test on 10-22-2026.
Stay within the task budget. The wrapper loads `~/keys/gemini_allen_key.txt`
into `GEMINI_API_KEY` at runtime and uses `~/.local/share/pi-gemini/`.
Keep keys out of logs, configuration and Git. Google usage can cost money.
Keep the existing billing settings and use only the authorized key and budget.
Do not add a billing account, credits, subscription or key.

<a id="local-coding-and-recovery"></a>

## Run locally or take over a checkpoint

Run `~/.local/bin/pi-local` interactively or `pi-local -p "task"`.
The local Pi 1.4.0 launcher uses the loopback Ollama service with cloud
features disabled. The model profile lives in `~/.local/share/pi-local/models.json`.
Keep this route free of provider keys and paid calls.

| Continuation | Command |
|---|---|
| Resume a Pi session with its original profile and authentication | `pi-gemini --session PATH` or `pi-local --session PATH` |
| Start a fresh local session after quota or context exhaustion | `pi-resilient CHECKPOINT.md --error-log quota.log -p` |
| Hand another saved task to local Pi | `pi-takeover CHECKPOINT.md -p` |

For either checkpoint handoff, save the checkpoint and stop the old writer
or transfer ownership first. Supply `--previous-pid PID` when known. The
wrappers refuse a live process, share a per-repository lock, preserve the
checkpoint hash and log receipts under `~/.local/state/pi-local/`.
They start a fresh session from that file. They do not invoke or monitor the
paid primary or transfer its native conversation. Preserve failed gates, model
pins, required reviewers, budgets and other owners’ work. Rerun the requested
tests independently after the wrapper exits.

<a id="installed-herdr-integrations"></a>
<a id="cross-machine-control"></a>

## Check a Herdr integration or saved machine

Inspect `herdr integration status` for client hooks and
`herdr machine list --json` for saved profiles. Reuse the existing profile,
check the exact target's agent list, and verify the operation the user needs.
See [Herdr hooks, host access and saved order](references/herdr.md) for the
integration list, Stanford authentication and bounded allocation recovery.

<a id="remote-pi-parity"></a>

## Check Pi on the remote host

In the actual shell, run `command -v pi` and `pi --version`, then
`pi --check-local` for a route check without generation. See the
[SNAP launcher and Sherlock/FarmShare setup](references/remote-pi.md) for a
stale shell, a missing route or an unverified host.

<a id="persistent-mouse-and-clipboard"></a>

## Restore mouse, selection or image paste

Read [Herdr and iTerm2 input settings](references/herdr.md#test-input-in-the-attached-terminal).
Verify the gesture in the attached terminal. A configuration reload covers
only the saved settings.

<a id="reuse-before-reinstalling"></a>
<a id="reproduction-and-evidence"></a>

## Reuse the installation and record what worked

Before reinstalling, inspect the installed versions, model store, machine
catalog and integration status. Repair the observed difference. For Ollama,
check `ollama list`, `ollama ps` and
`launchctl print gui/$(id -u)/com.brando.ollama-local`. This user LaunchAgent
binds to `127.0.0.1:11434`. Check disk space as well as memory before
installing a new local model. Ollama creates a local identity file on first
startup, so honor task-specific limits on new key files.

The [dated Mac setup receipt](../../archive/machine-proofs/mac-pi-herdr-10-22-2026.md)
records one Qwen3.5 9B disposable repair (10 tests, 41.0 seconds, 10-22-2026)
and a Gemini `PONG` (1.58 seconds, 53 input and 2 output tokens). The Gemini
test established connectivity. The installed wrapper’s routing and secret
handling were checked without further generation. Local step receipts stay in
`~/.local/share/pi-local-setup/10-22-2026/`. Local logs are not automatically
published.

Keep configuration and recovery instructions on `brando90/agents-config` main
(ported from pull request #87), including the [local launcher](../../scripts/pi_local.py).
Update the matching section of the existing [Agent Archive guide](https://docs.google.com/document/d/1VkkBXmcezvHvq_XRrV1gw4Q_yPZ6Ni73-efcMhkoCm4/edit)
and preserve its sharing. Reuse that document and repository without opening
a duplicate pull request or creating another profile. Keep credentials in
each application's protected storage. If a connection expires, reconnect
that service in the affected client. Devin needs its own authorization even
when Codex is connected.
