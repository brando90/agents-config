# Run and report Brando’s research

## Choose work that answers the question

Prioritize the thesis and startup: public and private VeriBench, the trustworthy judge, and
reinforcement learning for code verification. Give one good experiment the compute it needs.
Revisit side projects roughly every three months (10-21-2026 and 10-22-2026).

Run useful experiments on available CPUs and GPUs within project budgets and provider
limits. Try Sherlock, FarmShare, SNAP, mercury and skampere hosts. A whole node is
appropriate when one study needs it. Keep useful work running and release idle jobs. Fix and
retry a failed run until it succeeds or its failure is clear. Record failed experiments so
no one repeats them.

Public VeriBench open-weight runs need no go-ahead (Hard Rule 5, 12-16-2026). The Gemini setup is the prover
default only. Select the judge separately (11-04-2026). Keep a private benchmark and its
mirror synchronized.

## Establish what passed

A “prover” or “entailment check” means a
[Lean proof that compiles](../../proof-lean-numeric/references/lean-toolchain.md#trigger-rule-20). Report a model
reading as a pre-screen. Check that the agent’s specification is satisfiable. Count vacuous
passes separately and exclude them from the pass rate. Preserve the gold specification.
Allow only `propext`, `Classical.choice` and `Quot.sound`: no added axioms, `sorry` or
`native_decide`.

Look up the solver’s and judge’s settings in the experiment record or on the cluster,
including model checkpoint, quantization, thinking mode, effort and harness. For a single
model call write “single-call LLM.” Include the judge’s validation status and identify
settings still missing after the lookup. Brando, 10-31-2026: “I thought we were doing actual
proofs.”

## Report the four VeriBench metrics

Use the paper’s definitions across the paper, experiment notes and agent instructions. Keep
names such as “formal spec coverage” (FSC), “harsh,” “smooth,” `int` and `int_ref` exact.
Differential testing checks code behavior beyond the formal model. Pursue it for both harsh
and smooth metrics. Tag every public VeriBench and vb-priv metric `DT` or `no DT`.

Run the superset `int_ref` once and save per-task results. Derive `int` from those results.
Report `int_ref` harsh and smooth first, followed by `int` harsh and smooth. Compute all
four for a new run. Mark any outstanding value incomplete and give each metric’s definition
beneath the table.

- **Benchmark update.** Use an ASCII table with counts and rates, e.g. `x/y (0.23)`, to two
  significant figures for the rate. Put totals with the metrics (`harsh 7/614`,
  `smooth X/614`), without a separate tasks column. For higher-is-better scores, Brando’s
  benchmark-difficulty heuristic calls >0.98 saturated, <0.9 good, <0.5 great and 0 best.
  [Guideline 25](../../veribench-runs/references/veribench.md#guideline-rule-25)
- **Per-task agreement.** Give each solver its own short ASCII table. Use only the task
  filename and one column per checker (`U` for ub9sc, `G` for Gemini). Each checker entry is
  `0` or `1`.

For a derivation, put the limits of the metric or loss at the top and typeset the full
derivation in LaTeX. Save the `.tex`, `.md` and `.pdf` together in the project’s GitHub
experiment folder on main and in Drive, comment access by link if possible, otherwise view.
Read the rendered pages before sending the PDF.
[Derivation delivery](../../write-derivation-pdf/references/math-delivery.md#trigger-rule-91)
