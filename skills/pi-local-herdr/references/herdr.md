# Check Herdr on this Mac

## Check a client's hook

Run `herdr integration status`. On 10-22-2026 the check found all 17
requested integrations current (pi, omp, claude, codex, copilot, devin, droid,
kimi, opencode, kilo, hermes, qodercli, qwen, cursor, mastracode,
antigravity-cli and grok). Check provider
authentication and coding behavior separately when either is part of the
task. [Integration receipt](../../../archive/machine-proofs/herdr-integrations-proof-10-22-2026.json)

Both Pi launchers explicitly load `~/.pi/agent/extensions/herdr-agent-state.ts`
and skip discovery of other extensions. The official hook is inactive outside
Herdr. In an interactive Herdr session it reports session and agent state to
the local socket. Both launchers emitted session and idle events in the local
test. Full session restoration and remote control require their own checks.
A running client may need its documented reload or restart to pick up the hook.

## Inspect a saved machine and its agent list

`herdr machine list --json` shows the saved profiles. On 10-22-2026 Brando
authorized normal automatic connections for the original six, superseding
the earlier manual, no-retry setup. Adding skampere3 brought the count to
seven. Five Stanford Network Analysis Project (SNAP) nodes have reachable
receipts. An early skampere1 agent-list call timed out. A later call targeted
that saved machine explicitly and reported Pi idle.

| Hosts | Connection to reuse |
|---|---|
| SNAP | Existing aliases with `ProxyJump` through whale. |
| Sherlock | Existing enabled profile ID, `herdr-sherlock` alias and `ControlMaster` socket. Its proxy checks the expiry of an explicitly requested compute allocation. |
| FarmShare | Existing enabled profile ID and `herdr-farmshare` alias. |

On the Mac the last recorded Sherlock and FarmShare checks stopped at Stanford
authentication. Both profiles were enabled and neither failure was a host-key
error. Physical 1Password Touch ID was still required. Before recovering
either host, follow the [Stanford access and allocation instructions](../../../machine/herdr-stanford-access.md).
Preserve normal host-key checks. Passwords, keytabs and login prompts stay
outside this setup. Ask for the actual Duo step when required. Reuse the
existing reconnect behavior without starting another retry loop.

Use `~/.local/bin/herdr-order` to check the order. Local comes first, followed
by skampere1, skampere2, skampere3, mercury1, mercury2, Sherlock and FarmShare.
`herdr-order --apply` backs up the catalog and changes only the order,
preserving profiles and selection. This is a one-time command.

## Test input in the attached terminal

Keep `ui.mouse_capture = true` and `ui.copy_on_select = true` in Herdr.
The saved iTerm2 profile needs mouse reporting, wheel events, clicks and
drags for navigation. Ordinary Command-C and Command-V retain their copy
and paste actions. Option-drag temporarily selects text in the terminal.

| Request | Action and check |
|---|---|
| Paste a local image | Choose **Save to Temp File and Paste Path**. Optionally remember the choice. Confirm the local agent can read the file. |
| Paste a remote image | Use `keys.remote_image_paste = "ctrl+v"` in a supported `herdr --remote` attachment. Verify transfer on the remote host. A pasted Mac temporary path alone is inaccessible on SNAP. |
| Check persistence | Use `herdr config check` and `herdr server reload-config`, then test navigation, selection and paste in iTerm2 and repeat in a fresh session. |

The saved settings and server reload were verified on this Mac. Computer
control denied access to iTerm2, leaving the profile and live gestures
unverified. The [persistence checks and observed agent repairs](../../../archive/machine-proofs/herdr-mouse-agent-repairs-10-22-2026.md)
record what was actually exercised.
