<a id="mega-tech-report"></a>

# Build a chronological research report

Give each result a LaTeX fragment. The builder collects the fragments into
one PDF and orders them by when the results first reached `main`. The first
repository to use this layout was `brando90/trustworthy-theorem-judges` on
11-24-2026, for experiments 16, 22, 25 and 27. [Rule 93](technical-report.md#trigger-rule-93)

<a id="layout-in-a-research-repo"></a>
<a id="steps"></a>

## Set up the report directory

Keep the report in `mega_tech_report/` inside the repository's paper folder,
`paper_latex_and_notes/` or an existing `paper_latex/`. Never create a root `latex/`.
If the repository has one, move it into the paper folder with `git mv` before the
next build, under [Rule 49](../../expt-folders/references/repo-layout.md#trigger-rule-49).
From the repository root, initialize the folder once with the [report builder](../scripts/build_mega_report.py).
The builder finds the folder itself. Pass `--latex-dir <folder>` only to override it.

```sh
builder="$HOME/agents-config/skills/mega-tech-report/scripts/build_mega_report.py"
python3 "$builder" --init
```

```text
paper_latex_and_notes/mega_tech_report/
  mega_preamble.tex       shared packages and macros, now owned by this repo
  mega_tech_report.tex    report wrapper
  mega_meta.tex           generated
  mega_results.tex        generated list of results
  mega_tech_report.pdf    complete report
  results/
    _TEMPLATE.tex         files beginning with _ are skipped
    NN_<slug>.tex         one fragment per result
```

<a id="rules-of-the-order"></a>

## Date the result by its first appearance on main

Copy `results/_TEMPLATE.tex` to `results/NN_<slug>.tex` inside the report
directory. Use the experiment’s existing number, or assign the next unused
number under [Rule 88](../../experiment-dates/references/lifecycle.md#trigger-rule-88). A different
result from the same experiment gets its own slug. A re-run of the same
result gets a dated “Update” subsection in the existing fragment.

Fill all five [template headers](../assets/result_template.tex). Put the title
and headline in `%% title:` and `%% headline:`, and the experiment folder in
`%% experiment:`. Set `%% result-date:` (`MM-DD-YYYY`) and `%% result-time:`
(`HH:MM`) from the result's history on `main`. Start with
`git log --follow --format=%cI main -- <path/to/results.md>`. The oldest
entry is the file’s creation. If the result was added later, inspect the
commit that introduced it. For a merged branch, verify when the result
reached `main`. The order is result date, then time, then experiment number.
Correct the header if a result sorts incorrectly.

## Write from the experiment’s results record

Start with the bottom line, then a results table, caveats and an appendix
with methods, harness and model. Include links to `results.md`, the Google Doc
and the commit. For judge results, put ranked probability score (RPS),
cross-entropy (CE) and total variation distance (TVD) first. Put Spearman and
Pearson correlations in secondary columns at the end. Wrap wide tables in
`\FitWidth{...}`. Copy and check every reported number against `results.md`.
Omit rater names, emails and rater-level rows from public repositories.
[Result layout](../../expt-results/references/live-results.md#trigger-rule-92)

## Build and read the PDF

```sh
python3 "$builder" --check
python3 "$builder"
```

The first command checks headers and lists the order. The second regenerates
the list and compiles the PDF. Keep the result list generated. To read just
one result, add `--single NN`, then delete its temporary `single_*.tex` and
`single_*.pdf` after reading it. A fragment has no preamble. If an older
template mentions `\documentclass` in a comment, remove that comment from
the copied fragment so the builder accepts it.

Read the PDF pages before reporting. Commit the result fragments and PDF to
`main` with `results.md` and give the Doc, commit and PDF links. If LaTeX is
unavailable, publish the sources and say the PDF build is outstanding, as
specified in Rule 93.

[Canonical skill on GitHub](https://github.com/brando90/agents-config/blob/main/skills/mega-tech-report/SKILL.md)
