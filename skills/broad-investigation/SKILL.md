---
name: broad-investigation
description: Use when a command, tool or service fails or looks unsupported, before you declare a problem blocked, or before you ask the user for a fact you could find yourself.
---

# Investigate before declaring a blocker

1. **When a requested command, subcommand or alias does not exist,** read the installed tool's help
   and find the supported operation. Serve the user's outcome: a request to list runs ends in a
   listing or a precisely diagnosed access failure, never "alias unsupported".
2. **Before you ask the user for a fact or declare a blocker,** find it yourself from
   [primary sources](references/broad-investigation.md#use-complementary-sources), never waiting for
   the user to name a website or explain a tool: local help, logs and the installed implementation
   (only the configuration fields you need, never a credential file), then the user's links,
   official documentation and upstream source, then, where authorized, read-only status requests to
   the real service. Follow the evidence beyond the current repository (sibling repositories,
   packages, authorized hosts), never by dumping a home directory.
3. **When a page reader or fetch fails,** try official Markdown, the documentation index, a sitemap,
   raw repository files or another authorized reader; a reader error does not show the page is
   missing. Mark gaps unresolved and never fabricate content.
4. **Before any public search,** strip credentials, private endpoints, account identifiers and
   unpublished internal model names from the query. Public research never authorizes publishing
   private evidence or contacting collaborators.
5. **After a failed attempt,** name its layer (syntax, installation, configuration, authentication,
   permissions, network, service availability, unsupported feature) and change the next step. When
   the first route cannot finish, take the
   [least disruptive one that can](references/broad-investigation.md#keep-moving-through-recoverable-failures):
   the agent's own tools before a personal browser or desktop app, in the background, preserving
   active input, focus, pointer and clipboard.
6. **With a desktop or cloud connector,** follow
   [connector tandem verification](../connector-tandem/references/codex-connector-tandem.md): a
   shared plugin catalog or relaxed permissions does not establish callable tools.
7. **Before you report,** apply reversible fixes the task authorizes and rerun the check that shows
   the requested outcome. Report the attempts, decisive observation, repair and verifying check, and
   keep local installation, remote access, model catalog visibility, successful inference and
   completed evaluation apart. If still blocked, finish the independent parts, then name the failed
   operation, concrete error and missing dependency or authority.
8. **After solving it,** record reusable public procedures and official links in agents-config
   (dated observations as observations), keep credentials and private evidence in the private
   store, and for an enduring cross-agent rule update both agent entry points.
9. **When another authorized machine already works,** apply
   [verified-host bootstrap](../verified-host-bootstrap/references/verified-host-bootstrap.md)
   before rebuilding. **For Vals work,** continue with
   [Valkyrie diagnosis](../valkyrie/references/valkyrie.md).

## Rules of engagement

**Authorized:** read-only investigation, reversible fixes the task authorizes and the least
disruptive authorized fallback. Never new spending, personal experiment funding, changed scientific
settings, overwriting another owner's work, bypassing access controls or a paid inference test run
as metadata discovery.
**Ask only when:** authorized sources and routes cannot supply what gates the remaining action;
state assumptions and continue independent work.
**Ends when:** the check for the requested outcome passes, or the narrower blocker is reported.
