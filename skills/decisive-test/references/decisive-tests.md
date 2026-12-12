# Decisive tests

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/decisive-test/references/decisive-tests.md>

**TLDR:** Full rule text for the `decisive-test` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 50

**Test the assumption that could derail the objective.** Apply by default to
uncertain research, design or experiment work. *Vectoring* means choosing the
failure-critical assumption you can test now. *Research velocity* means the rate
at which you reduce that uncertainty.

1. **Name the assumption and the next decision.** Set aside implementation or
   polish that cannot answer the core question.
2. **Choose the cheapest sufficient falsifiable test.** Reuse evidence or code.
   Use a subset, lower fidelity, manual check or simulation if it can answer the
   question. Build only what a trustworthy test needs.
3. **Record criteria and bounds before measuring.** Say what would justify continuing,
   changing direction or stopping, and justify the test's scope, time or cost.
   Use the existing experiment record or protocol when applicable. Skip new planning
   paperwork, permission gates and arbitrary universal deadlines.
4. **Measure progress by uncertainty reduced.** Keep inconclusive results explicit.
   Count decisive negative findings as progress. Update the next test as evidence
   changes. Record deviations and new iterations without rewriting locked protocols
   or frozen results. Follow the `PROTOCOL.md` contract in the
   [experiment workflow](../../expt-results/references/expts-and-results.md).

Speed leaves correctness, measurement validity, safety, review, permission and
budget requirements in force. Use plain language with readers under Rules 23–24.
For examples, see [Vectoring: Attack the Biggest Uncertainty First](https://brando90.github.io/brandomiranda/2026/04/16/vectoring-in-research.html)
and [Velocity in Research](https://brando90.github.io/brandomiranda/2026/04/16/velocity-in-research.html).

## Trigger Rule 83

**Test whether the thing should exist.** Apply when the outcome or need is unknown
in research, an experiment, an evaluation or startup work.

1. Name the highest-risk question. Run the quickest test that addresses it on
   the current machine with the harness at hand (Pi or Claude Code, for example).
   An approximate name for a state-of-the-art harness is sufficient here.
2. Email Brando the results and record them in the repo's Markdown files, including
   for `vb-priv` and `vb-priv-bmg`.
3. Build endpoints, queues and cross-machine paths in parallel at lower priority.
   Once the test covers the main risk, optimize for speed.

Keep Rule 50's correctness, safety, budget and permission limits. Apply Rules 55 and
80 to GPU (graphics processing unit) jobs. Follow “Login checks and machine access”
in the project's `AGENTS.md` for logins.
