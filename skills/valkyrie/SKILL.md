---
name: valkyrie
description: Use when setting up, using or diagnosing Vals Valkyrie, its benchmark services or its model gateway, or when a Valkyrie run fails or routes to the wrong model.
---

# Use hosted Valkyrie

1. **Before you set up or upgrade a host,** use the hosted flow, never the legacy
   AWS/YAML setup: run
   [the migration commands](references/valkyrie.md#hosted-cloud-migration-10-14-2026)
   in order. Upgrade with `uv tool upgrade valkyrie`, coordinating with a shared
   runtime's users; "already installed" is not an update, so confirm the revision
   and that help lists `login`, `secret` and `provider`. `@prod` picks package
   code, not the Tracker. Headless: `valkyrie login --no-browser`; never copy
   refresh credentials. Pick an existing org with `valkyrie org use NAME`; create
   no replacement just because a previous login is absent. Rerun no completed
   scientific cell merely to populate the new service.
2. **When you store secrets or register a benchmark service,** check existing
   provider mappings first (per org; the default is per user). Secret
   names allow only letters, digits and `_+=.@-`: rename a `/` reference in
   `contract.yaml` or map it with `-s ENV_VAR NAME` at run start. Register a
   service with `valkyrie benchmark service set <name> <url>` (`--auth-secret`
   for an org secret); YAML entries register nothing. Saved endpoints are per
   user and org: use distinct names, and keep a signed-in session where they are
   deployed (an access key cannot save one).
3. **Before admitting work,** verify client revision, Tracker, org, provider
   mapping and default, contract secrets, agent bundle access, benchmark
   reachability and authentication, and the model payer (a login or Daytona
   mapping does not fund models).
4. **Before starting, resuming or retrying a run,** follow
   [Rule 72](../eval-runs/references/evaluation-runs.md#trigger-rule-72): one
   large paid experiment at a time.
5. **When a run fails,** check one layer at a time
   ([layers](references/valkyrie.md#diagnose-each-layer-independently)): imports,
   Tracker authentication, agent access, sandbox, benchmark reachability, gateway
   metadata. Inspect `VALKYRIE_URL`, `VALKYRIE_API_KEY` (never print it) and
   `valkyrie whoami`. A missing benchmark registration is not an authentication
   failure. A pre-migration YAML/AWS packet is not a hosted login; reuse a host via
   the `verified-host-bootstrap` skill.
6. **Before promising an agent,** check `valk agent list` and the bundle's
   contract for model and effort support: gateway access alone grants no agent.
   Record bundle, version, model and effort. Upload no proprietary data to make a
   benchmark discoverable.
7. **Before claiming a model or effort is honored,** trace the launch argument
   through the wrapper into the library (`reasoning_effort` and `compute_effort`
   differ; agents may override aliases). Record selector, resolved model,
   effort parameter, fallback and versions privately
   ([routing](references/valkyrie.md#verify-model-routing-and-effort)). A fallback
   alias can switch models after a failure: use a documented no-fallback route;
   never substitute a model or edit a frozen experiment silently. Catalog
   visibility is not inference: run no upstream quickstart or test that calls a
   model.
8. **Before publishing,** keep credentials, private packets, endpoint addresses,
   account and resource identifiers, assigned secret names, internal model aliases
   and catalog dumps out of this repository
   ([scope](references/valkyrie.md#what-belongs-in-this-public-repository)); hand
   off host configuration privately, never via chat.

## Rules of engagement

- **Authorized:** the hosted setup with the approved account's values; read-only
  discovery; model calls within the project's funding, budget and execution rules.
- **Ask only when:** a run would exceed the project spend threshold in your
  `eval-runs` settings, two large paid experiments would overlap (only the user
  approves), or the project's funding or execution rules reserve a model call for
  approval (step 4); never for facts the sources or the host hold.
- **Ends when:** step 3 passes on the target host and its non-secret evidence is
  in the private project checkpoint.
