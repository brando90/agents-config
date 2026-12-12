---
name: attachment-intake
description: Use when Brando attaches images, screenshots or transcripts to a task.
---

# Save the original with its project

When asked to save, file, keep or transcribe an attached image, or to make a
hypothesis, experiment, issue or prompt from it, work in this order.

1. **Find the target.** Identify the hypothesis, experiment or project from the
   request and the repo. Save under `<that-folder>/assets/` unless the user
   names another subfolder, such as `figures/` or `notes/`. If creating the
   target is part of the task, create both directories together with `mkdir -p`.
2. **Copy the original** under a descriptive snake_case name, such as
   `source_photo.jpg`, `handwritten_<topic>.jpg` or `screenshot_<feature>.png`.
   Replace opaque upload filenames.
3. **Before drafting or finalizing** the derived `pre_prompt.md`, `issue.md`,
   transcription, plan or README entry, link the saved `assets/...` path (or its
   specified equivalent) and the original upload path when available.
4. **Shape the derived file.** A hypothesis carries **Goal** (one sentence),
   **Confidence** (percentage or low/medium/high), **Importance** (0-10 or
   low/medium/high) and any **Key uncertainty** near the top. A transcription is
   a same-basename `.md` next to the image with its provenance, the original
   image path and the `**TLDR:**` header from
   [Rule 16](../doc-conventions/references/documents.md#trigger-rule-16). Mark
   screenshots of third-party papers or figures as such.
5. **Commit** the image and the transcription, prompt or issue file in the
   normal workflow (the `repo-publish` skill covers landing work on `main`).
   Keep this convention discoverable in the
   [experiment workflow](../expt-results/references/expts-and-results.md).

## Rules of engagement

**Authorized:** copying the original into the project, creating its
directories, writing the derived file and committing both.
**Ask only when:** the target hypothesis, experiment or project is genuinely
ambiguous.
**Ends when:** the original sits under its descriptive name, the derived file
links it, and both are committed.

**Rule aliases:** [Trigger Rule 28](references/attachments.md#trigger-rule-28)
