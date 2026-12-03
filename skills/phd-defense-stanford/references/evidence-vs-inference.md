# What does the score let us infer? Slides 5 and 6 (12-03-2026)

**As of 12-03-2026** · [Source deck at thesis revision 99748e1](https://github.com/brando90/brandos-stanford-thesis/blob/99748e117d3d12f171e10eabcd08561b0e84eb30/defense/defense_slides.pptx) (private)

**Takeaway.** Give the audience a reason to reconsider its first impression.
On slide 5 the problems stay fixed and the score changes. On slide 6 the
patches stay fixed and the leaderboard changes. In both cases, the last
click asks what evidence would justify the broader claim.

These are the actual final frames. In the [four-click sequence](../SKILL.md#make-the-evidence-gap-visible),
the title and sources are visible before the first click. The arrow marks
the inference under examination. Read it aloud as “Does that mean …?”

## Slide 5 — Same problems, different ways to choose an answer

![Slide 5. On the same math exams, o1 averaged 93% with a scorer choosing among 1,000 solutions and 74% with one answer. Would it match top students on unfamiliar problems?](slide-5-aime.png)

1. **Claim.** [OpenAI’s summary](https://openai.com/index/learning-to-reason-with-llms/)
   compares o1 with the top 500 students in the United States. Ask what
   listeners would expect if they gave o1 and those students a new math problem.
2. **Score and inference.** On the 2024 American Invitational Mathematics
   Examination (AIME), o1 averaged 13.9/15 (93%). Explain “reranking” in
   two sentences. “o1 generated 1,000 solutions per problem. A trained
   scorer picked one.” OpenAI describes this procedure later in the article.
3. **Comparison.** “11.1/15” alone leaves the audience doing arithmetic.
   Say “Same exams, one answer per problem. Accuracy fell from 93% to 74%,
   a drop of **19 percentage points**.” These are rounded averages. Both
   the number of attempts and the selection method changed.
4. **Open question.** Would o1 match those students on unfamiliar problems
   under comparable conditions? Give both groups the same unseen items,
   use the same grading rule and specify the time, tools and computing
   resources allowed. One model answer does not simulate a student.

**Where the argument stops.** The comparison shows that the procedure
matters. It gives no student rank for 11.1/15. Even if the two averages
were identical, performance on new problems would still be an open question.

**Spoken handoff.** “I test one part of that question. What happens when
we change the numbers in a Putnam problem and keep the solution method?”
The Putnam study evaluated o1-preview, a different model, without a
head-to-head comparison against those students.

## Slide 6 — Same patches, different leaderboard

![Slide 6. Claude Opus 4.5 averaged an 80.9% pass rate. A separate study changed 11 of 45 earlier leaderboard ranks after adding tests and correcting scoring errors.](slide-6-swe-bench.png)

1. **Claim.** [Anthropic’s opening](https://www.anthropic.com/news/claude-opus-4-5)
   makes a broad claim about coding, agents and computer use. Narrow the
   discussion to bug fixing. Anthropic reported several evaluations.
2. **Score and inference.** Opus 4.5 led the six models in the chart.
   Its 80.9% is an average test pass rate over five trials on 500 software
   tasks. Ask “Does the highest pass rate mean the most reliable fixes?”
   See the [system card, Tables 2.3.A and 2.4.A](https://www-cdn.anthropic.com/bf10f64990cfda0ba858290be7b8cc6317685f47.pdf#page=20).
3. **Comparison.** [Yu and colleagues, §4.4](https://aclanthology.org/2025.acl-long.189.pdf#page=8)
   rescored an **earlier** SWE-bench Verified leaderboard. They added tests
   and fixed how the benchmark read test results. **11 of 45 entries
   (24.4%) changed rank. First place became a tie.** The study did not
   evaluate Opus 4.5. The percentage counts entries that moved.
4. **Open question.** Would Opus still lead if every model’s fixes faced
   the same new tests? Keep the tasks and submitted patches fixed, apply
   the same checks to every model and compare the rankings.

**Why use the tie?** The earlier slide showed that 92 of 584 passing
patches failed added tests on 26 tasks with weak tests
([§4.2](https://aclanthology.org/2025.acl-long.189.pdf#page=6)). That answers
“Can tests miss bugs?” The word *best* asks about relative performance.
For that question, a lead becoming a tie is more direct. If asked, the
two leading scores went from 55.0% and 54.2% to 53.6% each
([Table 2](https://aclanthology.org/2025.acl-long.189.pdf#page=13)).
Neither result estimates a drop in Opus’s score.

**Spoken handoff.** “Even stronger tests cover only some inputs. What can
we prove for every allowed input?” A proof covers the stated specification,
which can still omit behavior the user intended.

## Adapt the comparison to a new claim

| What listeners might conclude | What to show on the third click | What to ask on the fourth |
| --- | --- | --- |
| “It matches these people.” | How much the same system’s score depends on the procedure, with the baseline and units. | Would both groups perform similarly on the same new tasks under comparable conditions? |
| “It’s the best.” | Whether the ordering survives a change in evaluation. Include the population and the fate of the leader. | Would the same systems still lead under a common, stronger check? |
| “A pass means the solution is correct.” | A passing solution that fails a relevant additional check. Show the missed case. | Which required behavior did the original check leave untested? |

If no suitable comparison exists, propose the test and leave its outcome
open. A change in measurement can motivate a construct validity question
without answering it.
