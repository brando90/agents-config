---
name: interactive-html-explainer
description: Use when building a standalone interactive HTML lesson, turning an explanation into a visual demo, or illustrating an equation with a slider and chart.
---

# Build an interactive explanation

Choose one quantity the reader can change. Ask what they expect to happen
before showing the result. Use the same example, labels and units throughout.

## Connect the views

Follow the [page guide](../../skills/interactive-html-explainer/references/guide.md)
and [teaching style](../../skills/technical-explainer-style/SKILL.md). Draw the flow
with Mermaid, typeset the relation with KaTeX and use D3 to show what
changes. Explain each symbol beside the equation. Close with the answer
to the opening question.

## Test what the reader sees

Deliver one HTML file by default. For offline use, include the dependencies
and test without a network connection. Check that the diagram and equations
render, the chart responds at both extremes and the initial state is
readable on a narrow screen. Report the path, checks and any browser
behavior you could not verify.
