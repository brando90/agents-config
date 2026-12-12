# Technical report

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/mega-tech-report/references/technical-report.md>

**TLDR:** Full rule text for the `mega-tech-report` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 93

**Build one chronological technical report from per-result LaTeX fragments.**
Apply when finishing, reporting or updating a research result, starting an
experiment in a repo without `NN_` numbers, or when Brando asks for “the tech
report”, “all results” or “the whole record”. Include this rule's text in worker
prompts.

1. **Number experiments once.** Begin folders with `NN_` and use
   [Rule 88](../../experiment-dates/references/lifecycle.md#trigger-rule-88) for dates. Never reuse a number. Number unnumbered
   experiments the next time you touch them.
2. **Create one fragment per result.** Write `<report folder>/results/NN_<slug>.tex`.
   The report folder is `mega_tech_report/` inside the repo's one paper folder,
   `paper_latex_and_notes/` or an existing `paper_latex/`. If it is missing, create it with
   `skills/mega-tech-report/build_mega_report.py --init`. Never create a root `latex/`.
   If one exists, move it to the report folder first under [Rule 49](../../expt-folders/references/repo-layout.md#trigger-rule-49).
   Use a new slug for another result from the same experiment. Add a dated “Update”
   subsection to the existing fragment for a rerun of the same result.
3. **Use chronological metadata.** Start the fragment without a preamble and with
   these exact header fields.

   ```text
   %% title:
   %% result-date: MM-DD-YYYY
   %% result-time: HH:MM
   %% experiment:
   %% headline:
   ```

   Find `result-date` from the result's first landing on `main` using
   `git log --follow` on `results.md`. Order by date, then time, then NN.
4. **Follow Rule 92's layout.** Give the bottom line and a table with every
   metric, then caveats and an appendix with methods, harness and model.
   For judge work, put RPS, CE and TVD first, with Spearman and Pearson
   as secondary columns. Link `results.md`, the Doc and the commit. Copy
   numbers directly from `results.md` and verify each number token there.
   Keep rater names, emails and rater-level rows out of public repo fragments.
5. **Build the report and publish the set.** Generate `<report folder>/mega_tech_report.tex`
   and its automatic result list with
   `python3 ~/agents-config/skills/mega-tech-report/build_mega_report.py --latex-dir <report folder>`.
   Use `--single NN` to build one result. Rebuild `mega_tech_report.pdf` for each new
   result and commit and push it with the `.tex` files and `results.md` to `main`.
   If LaTeX is unavailable, report that and push the fragment anyway. Add the
   PDF link alongside the Doc and commit links in the reporting message.
