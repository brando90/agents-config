---
name: proof-lean-numeric
description: Use when a claim, lemma, bound or identity needs proof evidence, when an agent or paper says something is "proved", or when the user says 'prove it', 'Lean check' or 'numerical check'.
---

# Prove a claim with Lean or numbers

Adapted from the evidence rule in Pedro Cattori's
[`pr-proof`](https://github.com/pcattori/skills/blob/main/skills/pr-proof/SKILL.md):
proof is evidence you observed yourself in this session. Here the evidence is a
Lean build or a numerical run, never a reading of the argument.

## Label the claim

Before any work, write one label next to the claim and keep it through the
report. Report the outcome (passed, failed, inconclusive) separately.

- **Lean-checked:** Lean compiled the exact statement and proof, with only the
  allowed axioms.
- **Numerically checked:** a run found no counterexample. This is evidence, not
  proof. Never upgrade it to "proved".
- **Reading only:** you read the argument and ran nothing, or the Lean file
  has a `sorry`.

## Check it in Lean

1. State the claim as a Lean `theorem` before proving anything. Name every
   hypothesis you added and every definition you chose.
2. Compile the exact file with the project's pinned toolchain, following
   [Trigger Rule 20](references/lean-toolchain.md#trigger-rule-20). A green
   `lake build` does not count unless it built the module holding the theorem.
   Run [`scripts/lean_check.py`](scripts/lean_check.py), which compiles that
   file, runs `#print axioms` on each declaration and fails on an error, a
   `sorry`, `sorryAx` or any axiom beyond `propext`, `Classical.choice` and
   `Quot.sound`. It also fails a file whose source mentions `sorry` or `admit`, or turns
   warnings off (`warn.sorry`, `guard_msgs`), and a file with an unnamed `example`, because
   an unnamed declaration cannot be axiom-checked; remove the mention (comments count) or
   check that part by hand. Report its command, Lean version and outcome.
3. If the claim needs another axiom, pass it with `--accept-extra` and report
   the result as conditional on it, in the claim's first line.
4. Show the hypotheses are satisfiable: add a named `theorem` with a concrete
   witness for the exact hypotheses and pass it with its own `--decl`, so its axioms
   are checked too (an unnamed `example` is not axiom-checked, and the checker rejects it).
5. After the last edit, compare the Lean statement with the original claim
   word by word: quantifiers, domains, definitions, number types and rounding.
   Have a fresh reader or reviewer do the same when the claim carries a
   paper's result. A proof of a different statement is a different result;
   report both.

## Check it numerically

1. Before the run, state the identity or inequality, its domain, the sampler,
   the precision and the tolerances with a reason for each. Prefer an
   independent reference (exact arithmetic, a second implementation) over
   comparing two expressions that share code.
2. Run [`scripts/numeric_check.py`](scripts/numeric_check.py) with a fixed
   seed. It treats NaN, infinity, an exception and zero executed cases as
   invalid, never as passes.
3. Add the boundaries and adversarial cases you can think of (zero, equality,
   extreme sizes, near-ties), then spend as long searching for a
   counterexample as the proof would have taken.
4. Report requested, executed, failed, invalid and skipped counts, the worst
   error, the first counterexamples and the command.

## Report

Lead with the label and the outcome, then the command and its output, then
what the check does not cover. Name the harness and model that ran it. If
neither Lean nor a numerical run was possible, say so and keep the label
Reading only. Check both scripts with `python3 scripts/test_scripts.py`
after editing them.

**Rule aliases:** [Trigger Rule 20](references/lean-toolchain.md#trigger-rule-20).
