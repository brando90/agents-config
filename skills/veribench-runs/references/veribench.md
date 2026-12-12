# VeriBench runs and sets

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/veribench-runs/references/veribench.md>

**TLDR:** Full rule text for the `veribench-runs` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 82

**Use and report the current public VeriBench release.** Apply when planning,
running, scoring or reporting public VeriBench, or pinning or updating its task
pack, scorer or splits.

1. **Verify before every run.** Run
   `git ls-remote https://github.com/brando90/veribench.git refs/heads/main` and
   read “Public release and reproducibility” in `README.md` on `origin/main`.
   This section defines the release. If the release, task count or splits change,
   use the new release and update this rule and the project pin in the same reviewed
   commit.
2. **Preserve locked protocols.** Use the current release for new protocols and
   name the recorded pins for locked protocols.
3. **Put the version beside every number.** VBV1 is public VeriBench. Private VBV2
   and `vb-priv-bmg` are separate sets.

On 10-28-2026 (`brando90/veribench` `main` at `21846fd73b`), the Harbor registry
release was `veribench@1.3` with the agent-spec v2 instruction and 896 tasks across
six splits (EasySet 41, CSSet 25, HumanEval 56, RealCodeSet 32, SecuritySet 460,
IndustrySet 282). Releases `veribench@1.0` through `@1.2` only reproduce the
NeurIPS-2026 numbers.

## Trigger Rule 84

**Compute internal + reference (`int_ref`) first.** Apply whenever running, scoring
or reporting `vb-priv` or `vb-priv-bmg`, and for new VeriBench,
VeriBench differential testing (DT), and cert/search judge runs.

1. Run `int_ref` once and save every per-task result. Derive internal-only
   (`int`) from those saved scores without a separate run.
2. Lead each update with harsh `int_ref`, then smooth `int_ref`, then `int`.
   If `int_ref` was not computed, explain why.

## Guideline Rule 25

**Use harsh scores to assess VeriBench saturation.** For VeriBench and VB private
(the Vals and BMG sets), use the best frontier model's accuracy on the harsh
metric. Above 0.98 is saturated and excluded from the unsolved count. At most 0.9
is good, at most 0.5 is great, and exactly 0 is best (no frontier model solved it).

- **Report counts and denominators.** Give all four buckets, name the set and frontier
  models behind the scores, and use the names in [VeriBench sets](../../../workflows/vb-sets.md),
  such as VeriBench 896, VB256, TinyVeriBench-256 and VB private. Use all 896 tasks for
  VeriBench numbers or name which split was not run. VeriBench has no `Core` split or
  614-task view.
- **Label the general heuristic.** When higher is better, treat the best frontier
  score near 0.98 to 0.99 or above as solved, for smooth or harsh (0/1) metrics.
  Call this a rule of thumb and name the set, metric and models. Apply the stricter
  VeriBench and VB private tiers for those sets.

**Use the established score names and definitions.**

- **Harsh metric.** A harsh pass requires `IC_tests = IC_proofs = FSC = 1` on
  the same task, each within `1e-9` of 1. Use the full task denominator.
  Use “harsh metric” and retire the labels “strict” and “judged”. See
  `paper_support/open_weight_pi_runs/SLIDE5_EXACT_COMPUTATION_10-24-2026.md`
  in VeriBench for slide 5's exact computation.
- **IC-pass.** Count tasks with `IC_tests = IC_proofs = 1` without the judge.
  `IC_tests = 1` means Lean compiles with at least one `example`.
  `IC_proofs = 1` means every named theorem is proved. Property-based tests
  are unscored, and compilation does not establish that all unit tests pass.
- **Formal specification coverage (FSC).** This judge factor ranges from 0 to 1.
  The in-repo scorer and open-weight Gemini runs use integer scores 0–10, the
  median of three calls divided by 10. The paper and Sanmi deck's validated judge
  (experiment 100 H2) uses two members rated 0–5, takes the median of three for
  each, averages the members and divides by 5. FSC = 1 requires 10/10 for the
  former scorer or 5/5 from both members for the latter.
- **Smooth metric.** SCSC is `(IC_tests*IC_proofs*FSC)^(1/3)` in `[0,1]`.
  The system score applies the formula to the factor means. Label a mean of
  per-task smooth scores as a sensitivity analysis.

**Distinguish the four metric versions.** Report the term count N and version
(internal or internal + reference) in every column header. Average each main term
over tasks sharing the same denominator, then take the geometric mean of the N
term means for the smooth score.

- `HCSCv_int` counts tasks where all three internal factors equal 1.
- `SCSCv_int` is `(mean IC_tests x mean IC_proofs x mean FSC)^(1/3)`.
- `hCSCv_int_ref` counts tasks where all five factors equal 1 on the same task.
- `sCSCv_int_ref` is `(five term means)^(1/5)`.

The added factors `RC_tests` and `RC_proofs` measure reference consistency
(previously EC) by running the gold tests and theorems on the agent's code.
Report reference columns when computed. Otherwise mark them uncomputed and explain why.

**Cite exact definitions and numbers.** Quote table definitions verbatim from the
paper and deck, check them against the scorer and cite the specific sources.
In every research table caption, figure caption and result note, give verified
definitions and values with a file, section or script for each one. Mark unconfirmed
details and disclose disagreements between paper and scorer. Include scorer version,
judge model and rubric, and harness. Name the harness for each model run, judge or
evaluation, or use “single-call LLM” (large language model). Use “task” or “problem”,
write counts as “614 tasks”, and show Brando ASCII tables in code blocks.

**Synchronize VB private before working.** Run `git pull` in `brando90/vb-priv-bmg`,
then read `experiments/vb-priv/SYNC.md` and its linked table. Use that status file
or a table regenerated by `experiments/vb-priv/reconcile_table.py` for counts.
After a material change (count, finished review or frontier run, public Python or
gold edit, or rule change), add a dated Log line, update Current state, and commit
and push.

**Apply VB private acceptance in order.** First get a Claude-side pass (Fable or
Opus 5.5 at xhigh or max, from any of Brando's Claude accounts). Next require harsh
`<= 0.9` on a frontier-agent run on the exact reviewed task bytes. Track smooth
without using it to decide acceptance. Count a saved frontier cell only when its
input is byte-identical to the reviewed public Python and its judgment used the
current reference.
