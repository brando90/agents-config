---
name: skill-write
description: Author and organize agent skills. Use when creating, editing, splitting, merging, or renaming a skill or its supporting files.
---

# Write a skill

A skill is read by two audiences: the agent deciding whether to load it, and a
human maintaining it. Write for both: an accurate trigger for the agent, and a
body a person can scan without their eyes glazing over; load the
`write-for-humans` skill to write it.

## Concepts and workflows

Every skill is one of two kinds, and the kind decides how it's found, split,
and written:

- **Concept:** what to know about a subject, like `lang` or `simplicity`. The
  agent finds it when the subject comes up.
- **Workflow:** how to do a piece of work, like `shape` or `consult`. The user
  asks for it, or another workflow loads it by name.

## Naming and layout

- **Group by prefix:** give related skills a shared prefix when there are several
  in one domain (`pr-`, `skill-`). Name each after the word you'd
  actually type to ask for it.
- **Generic first, specific on top:** keep conventions specific to one host or
  company, like GitLab quick actions for assigning reviewers, in their own skill
  layered on a generic one like `pr-create`.
- **Own skill or reference file:** a concept covers a whole subject, with a
  reference file per part, like `lang`. A workflow gets its own skill when the
  user asks for it or several workflows run it; otherwise it's a reference file
  of the one workflow that runs it. Prefer keeping steps in SKILL.md, where
  they're followed more reliably than in a reference file.
- **Files:** follow the [Agent Skills spec](https://agentskills.io/specification):
  `<name>/SKILL.md`, plus `references/` for docs the agent reads, `assets/` for
  templates and other files it uses in output, and `scripts/` for code it runs.
- **Scripts:** write standard-library Python that runs on the system `python3`
  (3.9 on macOS). Check it with `ruff` and `basedpyright` at their defaults, as the
  editor does; if a fix needs a newer Python, rewrite the code instead.

## Description

List the distinct cases that should load the skill:
`Use when <case>, <case>, or <case>.` Give each case once; synonyms for the same
case add load without adding reach. Don't summarize the body.

- **Workflow:** the cases are what the user asks for, in the words they say or
  type, like `Use when the user says 'shape'…`. Other workflows
  [load it by name](#loading-other-skills), not by matching its description.
- **Concept:** the cases are the moments its subject comes up, like "writing or
  reviewing code". Open with the subject when the moments don't say what the
  skill holds, as in `Language tooling and conventions. Use when …`.

## Body

- **Only what changes behavior:** cut instructions the agent would follow anyway.
- **Capabilities, not products:** name what the agent needs ("inline HTML", "the
  question tool") and what to do without it, not the product or tool that
  provides it. Products should document their own tools.
- **Rules of engagement:** a skill that acts on its own states what the
  request authorizes, when to ask, and how it ends.
- **Steps as orders:** write a step as an order tied to a moment, like "Before
  reading the code, run…", not a condition the agent can decide doesn't apply.
  Put it before any principles, or it reads as one more.

## Warm cache

Keep a short local copy of linked material only when the agent will need it
often and looking it up is expensive; then the skill acts as a warm cache for
what matters most to its task.

Spend the skill's words on what no lookup would turn up: unwritten conventions,
the reasons behind choices, and gotchas the docs don't mention.

## Loading other skills

Point to another skill by name and purpose, as in "load the `spec` skill to
record it". It works wherever the skills are installed, and costs nothing until
it's followed. When only one part of a concept is needed, name the section too,
as in "load the `lang` skill and use the Simplifying section for the code's
language".

## Verify

After renaming or removing a skill, search every skill for its old name and
update the references.

Check that every relative link and `#anchor` pointing into a skill you changed
still resolves by running [check-links.py](scripts/check-links.py).
