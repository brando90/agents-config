# Label the six moves in LaTeX

The CS197 bit flip is the change from move 2 to move 3.
Put each comment immediately above the sentence it describes. Keep one
sentence per line inside `\begin{abstract}` and `\end{abstract}`, with no
blank lines unless the venue requires a structured abstract.

```tex
% CS197 move 1: problem motivation (failure mode) -- <specific problem>.
% CS197 move 2: prior assumption (the bit) -- <what prior work assumes>.
% CS197 move 3: alternative (flip the bit) -- <what we propose instead>.
% CS197 move 4: instantiation -- <how the method or analysis puts the idea into practice>.
% CS197 move 5: evaluation (setup / headline numbers / diagnostic result) -- <headline setup and numbers>.
% CS197 move 6: implication (north star) -- <field-level shift>.
```

Label format (Brando, 09-25-2026): `move N: <recipe name> (<bit term>) -- <what this sentence does>`, so the recipe step and the CS197 term are both visible. Split any move that spans sentences into `4a`/`4b`, `5a`/`5b`/`5c`, and never reuse a bare move number for two sentences. Record in the comment why a wording was chosen when it protects a claim (e.g. "target" instead of "test" when a property is proposed but unmeasured) and the artifact path behind each number.

Split move 5 into `5a`, `5b`, etc. when the abstract separately states the benchmark artifact, metric, headline result, and calibration caveat. Keep these labels in comments only; never put CS197 jargon in rendered prose. If an existing `.tex` abstract lacks the comments, add them. If the prose changes, update the comments so they remain accurate.
