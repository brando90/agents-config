# Check the machine that runs Pi

## Recover a stale SNAP shell

The five SNAP nodes verified on 10-22-2026 use Pi 1.4.0 through
`/dfs/scratch0/brando9/bin/pi`. Each `~/.local/bin/pi` points there. The
launcher resolves the existing node-local package and loads the Node version
manager when needed. Already-open shells require a PATH refresh.

```bash
export PATH="/dfs/scratch0/brando9/bin:$HOME/.local/bin:$PATH"
hash -r
command -v pi
pi --version
pi --check-local
```

Ubuntu's `apt` package called `pi` is unrelated. For the existing
`snap-coder` loopback profile, the launcher reuses a working service or
makes one bounded SSH tunnel attempt to skampere1. It preserves other
explicit provider choices, host-key checks and human authentication
boundaries. It does not start GPU workloads, load provider keys or rewrite
model settings.

The verified fresh-session route was `snap-coder/qwen3-coder-30b`. skampere1
served port 18201. The other nodes forwarded loopback port 18127 to it.
The earlier 27B endpoint was unavailable. Tools and edits run on the shell's
host even when the model server is on a different host.
[Cross-host checks and historical failures](../../../archive/machine-proofs/pi-host-parity-10-22-2026.md)

## Verify Sherlock or FarmShare independently

Authenticate to the target and check its own shell and model. The
[user-level installer](../../../scripts/install_pi_remote.sh) installs
Pi 1.4.0 with npm under the home directory. It requires Node 22.19.0 or
newer and backs up shell files. Installation on Sherlock and FarmShare was
pending in the receipt. Verify the installed command on each host. Copying
the installer there is insufficient.
