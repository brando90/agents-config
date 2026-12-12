---
name: mega-tech-report
description: Use when recording a research result, numbering a project’s experiments, or rebuilding its combined technical report.
---

# Build a chronological research report

Give each result its own LaTeX fragment. Date it by the first appearance
of that result on `main`, even if its experiment started earlier.

## Add a result

Run the [builder](scripts/build_mega_report.py) with `--init` once, from the repository root.
It creates `mega_tech_report/` inside the repo's paper folder, `paper_latex_and_notes/`
or an existing `paper_latex/`. Never create a root `latex/`. If one exists, move it to
the report folder first under [Rule 49](../expt-folders/references/repo-layout.md#trigger-rule-49).
Copy the [template](assets/result_template.tex) to
`results/NN_<slug>.tex`. Fill the headers and check every number against
the experiment’s results record. Update the existing fragment for a rerun.

Follow the [report conventions](references/procedure.md) for ordering,
metrics, links and privacy. Keep the generated result list automatic.

## Check the output

```bash
builder="$HOME/agents-config/skills/mega-tech-report/scripts/build_mega_report.py"
python3 "$builder" --check
python3 "$builder"
```

Read the rendered pages. Commit the fragments, results record and rebuilt
PDF together. Return the verified report and source links.

**Rule aliases:** [Trigger Rule 93](references/technical-report.md#trigger-rule-93).
