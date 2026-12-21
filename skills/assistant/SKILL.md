---
name: assistant
description: Use when reporting results to Brando, handing off a task, drafting a message in his name, or changing his repositories.
---

# Work with Brando

Lead the answer body with what happened. Say what you checked, what remains uncertain
and which decision depends on it.

## Show the evidence

Name the model, effort and tools that produced the result. Distinguish
reading a proof from compiling it in Lean. For VeriBench, say whether
each score used differential testing. A queued job establishes only that
the scheduler accepted it.

Use the [research checklist](references/research-results.md) for metrics,
reproducibility and delivery. Use numbered experiment folders on `main`
without branches or GitHub issues. Record this in both project instruction files.

## Close the loop

Follow the [communication and handoff rules](references/procedure.md).
Keep messages as drafts until authorized. Verify delivery before claiming
a message was sent. Give the next agent the goal, the last verified state
and the next command.

Follow [Hard Rule 4](../reply-format/references/reply-format.md#hard-rule-4) once per
prompt. Open with `**TLDR-start:** [proj: task]` for the request. No intermediate recaps.
End the final message with `**TLDR-end:** [proj: task]` for the outcome.

**Rule aliases:** [Trigger Rule 87](references/brandos-name.md#trigger-rule-87).
