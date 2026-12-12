# Attached images and transcripts

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/attachment-intake/references/attachments.md>

**TLDR:** Full rule text for the `attachment-intake` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 28

**Save the original attachment with its project.** Apply when asked to save, file,
keep or transcribe an attached image, or to make a hypothesis, experiment, issue or
prompt from it.

1. Identify the target hypothesis, experiment or project from the request and repo.
   Ask if the target is genuinely ambiguous. Use `<that-folder>/assets/` unless the
   user names another subfolder, such as `figures/` or `notes/`. If creating the target
   is part of the task, create both directories together with `mkdir -p`.
2. Copy the original under a descriptive snake_case name, such as
   `source_photo.jpg`, `handwritten_<topic>.jpg`, or `screenshot_<feature>.png`.
   Replace opaque upload filenames.
3. Before drafting or finalizing the derived `pre_prompt.md`, `issue.md`,
   transcription, plan or README entry, link the saved `assets/…` path (or its
   specified equivalent) and the original upload path when available.
4. For a hypothesis, put **Goal** (one sentence), **Confidence** (percentage or
   low/medium/high), **Importance** (0–10 or low/medium/high) and any **Key uncertainty**
   near the top. For a transcription, put a same-basename `.md` next to the image,
   include provenance and the original image path, and add Rule 16's `**TLDR:**`
   header. Mark screenshots of third-party papers or figures as such.
5. Commit the image and the transcription, prompt or issue file in the normal workflow.
   Keep this convention discoverable in the
   [experiment workflow](../../expt-results/references/expts-and-results.md).
