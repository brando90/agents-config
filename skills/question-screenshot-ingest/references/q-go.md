# Q go packets

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/question-screenshot-ingest/references/q-go.md>

**TLDR:** Full rule text for the `question-screenshot-ingest` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 29

**Turn screenshots into a numbered question packet on exact `Q go`.**
When screenshots come with that phrase, follow the
[screenshot intake workflow](../SKILL.md).

1. Save the images to root-level `questions/<NN>_<slug>/assets/` and
   transcribe the handwritten question.
2. Create `README.md`, `transcription.md`, `pre_prompt.md`, `PROTOCOL.md`,
   `coding_agent_prompt.md` and `issue.md`. Open the GitHub issue from
   `issue.md`.
3. Use only the review tier explicitly requested under Hard Rule 3.
   Commit only relevant files, push to `main` and verify `origin/main`.
