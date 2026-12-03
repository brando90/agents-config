---
name: write-abstract
description: Use when drafting a machine learning paper abstract from a title and notes, revising an existing abstract, or trying alternate opening sentences.
---

# Write a research abstract

Name the failure in the first sentence. What could a reader conclude from
the usual evidence, and where would that conclusion break down?

Read the title and rough ideas first. Check the draft for terminology,
methods and results. Flag any mismatch and trace each number to its source.
Use the [abstract guide](../../writing/ml_research/write-abstract.md) for
the source comments, examples and revision checklist, together with the
[paper writing guide](../ml-research-writing/SKILL.md).

## Build one paragraph

Aim for about 150 words unless the venue specifies otherwise.

1. Show what goes wrong and why it matters.
2. Identify the assumption behind the failure.
3. Say what the authors introduce or show.
4. Name the method, benchmark or metric and explain how it works.
5. Give the decisive comparison, including the metric, setting and values.
6. Close with what the evidence lets the reader do or infer.

Cover the method name and reread the paragraph. Can the reader still say
what changed and why the result matters?

## Give the author a choice

Offer two or three alternate first sentences. Vary what the reader sees
first, keeping the evidence fixed. Flag missing facts and terms worth
reusing in the [introduction](../write-intro/SKILL.md).

In LaTeX, replace the existing abstract in place. Use one sentence per
line with no intervening blank lines. Keep the Stanford CS197 labels in
`% CS197 move ...` comments immediately above the sentences they describe.
Follow the [paper build rule](../../rules/writing.md#trigger-rule-35)
for source edits. Return the file change summary or the inline draft.
