# Choose and fill the fork templates

Use the machine learning research tier by default for experiments,
benchmarks, judges or papers. It follows `brando90/judge-reference-anchoring`.
Use the software tier on tooling forks without machine learning experiments
or benchmarks.

| File | Research fork | Software fork |
|---|---|---|
| [AGENTS.md and CLAUDE.md template](../assets/AGENTS_CLAUDE.md.tmpl) | All six numbered sections | Keep section 1, branch hygiene from section 2, and section 5. Omit inapplicable research sections. |
| [.cursor/rules templates](../assets/) | `repo-rules.mdc`, `experiment-folders-on-main.mdc`, `merge-to-main.mdc`, `ml-research-standards.mdc` and `result-clarity.mdc` | `repo-rules.mdc` and `merge-to-main.mdc`. Add `experiment-folders-on-main.mdc` when the fork holds `experiments/`. |
| [README fork header](../assets/README_FORK_HEADER.md.tmpl) | Prepend to the upstream README | Same |

Fill the placeholders before copying the templates. These values come from
the `mixture-of-graders` fork and illustrate which details to look up.

| Placeholder | What to fill in | Example |
|---|---|---|
| `<REPO>` | Fork name | `mixture-of-graders` |
| `<UPSTREAM_OWNER>` | Upstream GitHub owner or organization | `eric-h-chen` |
| `<UPSTREAM_REPO>` | Upstream repo name, usually the same as `<REPO>` | `mixture-of-graders` |
| `<DEFAULT_BRANCH>` | Default branch on origin and upstream | `main` |
| `<DATE>` | Local date in `America/Los_Angeles`, formatted `YYYY-MM-DD` for these templates | `2026-11-29` |
| `<FORK_PURPOSE>` | One sentence on what Brando runs here | Brando's primary working fork for CoT-Judge / Mixture-of-Graders experiments, kept separate from Eric Chen's upstream repository. |
| `<SHARED_PATHS>` | Repo-relative inputs that active or frozen experiments read or import | `src/`, `data/`, `analyze_correlations.py`, `correlation_analysis.py`, `correlation_utils.py`, `diagnose_matching.py`, `requirements.txt`, `run_judges_claude.sh` |
| `<SISTER_REPOS>` | Related repositories to cross-link | `brando90/veribench`, `brando90/trustworthy-theorem-judges`, `brando90/judges-dont-need-psychometrics-or-corr`, `brando90/cert-judge`, `brando90/judge-reference-anchoring` |

Generate `AGENTS.md` and `CLAUDE.md` from the same filled text. Drop
`.tmpl` from the installed Cursor filenames. The README header template
already ends with the separator and `# Original README (upstream, unchanged below)`.
Leave a blank line after that marker, then append the upstream README verbatim.
