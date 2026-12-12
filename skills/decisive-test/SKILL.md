---
name: decisive-test
description: Use when a research, design, product or evaluation choice is uncertain and needs a test that settles it.
---

# Run the test that settles the choice

1. **Before building anything,** name the failure-critical assumption you can test now
   and the next decision it feeds. Set aside implementation or polish that cannot
   answer the core question.
2. **Choose the cheapest sufficient falsifiable test.** Reuse evidence or code. Use a
   subset, lower fidelity, a manual check or a simulation if it can answer the
   question. Build only what a trustworthy test needs.
3. **Before measuring,** record what would justify continuing, changing direction or
   stopping, and justify the test's scope, time or cost. Use the existing experiment
   record or protocol. Add no new planning paperwork, permission gates or arbitrary
   universal deadlines.
4. **After each result,** measure progress by uncertainty reduced: keep inconclusive
   results explicit, count decisive negative findings as progress and update the next
   test. Record deviations and new iterations without rewriting locked protocols or
   frozen results; follow the `PROTOCOL.md` contract in the
   [experiment workflow](../expt-results/references/expts-and-results.md).

**When the outcome or need is unknown** in research, an experiment, an evaluation or
startup work, also test whether the thing should exist:

1. Name the highest-risk question and run the quickest test that addresses it on the
   current machine with the harness at hand. An approximate name for a
   state-of-the-art harness is enough.
2. Email the user the results and record them in the repo's Markdown files, `vb-priv`
   and `vb-priv-bmg` included.
3. Build endpoints, queues and cross-machine paths in parallel at lower priority.
   Once the test covers the main risk, optimize for speed.

Speed leaves correctness, measurement validity, safety, review, permission and budget
requirements in force. Apply Rules [55](../compute-launch/references/compute.md#trigger-rule-55) and [80](../compute-launch/references/compute.md#trigger-rule-80)
to graphics processing unit (GPU) jobs, and follow "Login checks and machine access"
in the project's `AGENTS.md` for logins. Use plain language with readers
([Rule 23](../reader-clarity/references/reader-clarity.md#trigger-rule-23), [Rule 24](../reader-clarity/references/reader-clarity.md#trigger-rule-24)).

## Rules of engagement

**Authorized:** the cheapest sufficient test, the code it needs, and emailing its results.
**Ask only when:** an existing review, permission or budget requirement demands it; this skill adds no gate.
**Ends when:** the result is judged against the criteria recorded beforehand and, for an existence test, emailed and recorded in the repo's Markdown files.

**Rule aliases:** [Trigger Rule 50](references/decisive-tests.md#trigger-rule-50), [Trigger Rule 83](references/decisive-tests.md#trigger-rule-83)
