---
name: verified-host-bootstrap
description: Use when configuring another machine, rebuilding an integration that already works on a verified host, or before asking the user for setup details that host already holds.
---

# Bootstrap from a verified host

1. **Before you save or publish configuration,** pick its layer
   ([layer table](references/verified-host-bootstrap.md#assign-authority-to-the-right-layer)):
   shared behavior and public install procedures in the agents-config Git
   repository; approved private configuration, setup packets and receipts in the
   authorized private store; executables, dependency environments, local paths
   and interactive sign-ins on the receiving host. Never put private packets,
   credentials, account identifiers or internal addresses in a public repository.
2. **Before you ask the user for a setup detail,** inspect the verified host, its
   packet and its receipt over the existing authorized connection: the
   configuration its command-line interface actually selects, environment
   overrides, package revision, owner and intended destination.
3. **Before you apply anything,** compare the approved source, the packet's
   embedded configuration and the destination's settings; bind the manifest to
   content hashes, source provenance and dated checks (modification time proves
   nothing). Back up what you replace. An old packet must not overwrite newer
   configuration because its installer runs, and the hub is not automatically
   the authority for every service or newer local edit: reconcile divergent
   edits explicitly, never by automatic two-way sync.
4. **When you transfer,** send only authorized portable material over private
   transport into owner-only storage and rebuild the runtime for the target
   operating system and processor from recorded versions. Never copy whole
   credential stores, Linux environments or another user's shell and login
   state. Derive the destination home and report expanded absolute paths.
5. **After you install,** verify on the destination: imports, selected
   configuration, service and storage access, requested capabilities, recording
   failures separately. Check that the global Codex and Claude instruction files
   are nonempty and resolve to the intended content; a running agent needs an
   explicit re-read or a new session.
6. **Before you report done,** record a dated private receipt (source owner,
   exact versions, hashes, checks, unresolved host-specific issues), publish
   approved portable changes with their packet and manifest together, and keep
   the older verified copy during replacement. If the hub is unavailable, use a
   verified cached copy within its recorded scope and say its freshness is
   unverified.

Each step is spelled out in
[the five steps](references/verified-host-bootstrap.md#reuse-compare-install-verify).
Metadata readiness, successful model inference and completed evaluation are
separate outcomes; setup authorizes no additional paid calls, scientific-setting
changes or funding-route changes.

## Rules of engagement

- **Authorized:** reading the verified host, packet and receipt, then installing
  and verifying portable configuration on the receiving host; another owner's
  machine only within its authorized account and access scope.
- **Ask only when:** the verified host, packet and receipt lack the fact; never
  ask for one they hold.
- **Ends when:** the requested verification passes on the destination, the dated
  receipt is recorded and a reusable private instruction is left for the next host.
