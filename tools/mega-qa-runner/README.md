# mega-qa-runner

**Doc link:** <https://github.com/brando90/agents-config/blob/main/tools/mega-qa-runner/README.md>

**TLDR:** `mega_qa_runner.py` sends one prompt to the four [Mega QA](../../skills/mega-qa/SKILL.md)
seats (Gemini via `agy`, Claude Code, Codex, Cursor or Grok) in parallel, keeps every transcript,
and writes a table of verdicts. A seat that fails is a missing seat, never a pass.

## Use

```bash
git worktree add --detach "$HOME/.worktrees/<project>/qa" "$QA_SHA"
python3 tools/mega-qa-runner/mega_qa_runner.py \
  --prompt-file question.md --workdir "$HOME/.worktrees/<project>/qa" --out qa-run-$(date +%m-%d-%Y)
```

Output folder: `collated.md` (table, then each seat's findings), `summary.json`, `prompt.txt`,
and per seat `<seat>.log` (stdout, parsed for the verdict) plus `<seat>.stderr.log`.
Exit code 0 only when all four seats report and all say `VERDICT: MERGE`.

## Rules the runner enforces

- **End condition.** Each seat has `--timeout` seconds (default 900) for all its launch forms
  together. At the limit the whole process group gets SIGTERM, then SIGKILL, and the seat is
  recorded as `timeout`. After a seat exits the runner kills stragglers in its group. Preflight
  checks, version probes and `git` run in tracked process groups too, and the runner is a Linux
  child subreaper: a descendant that left its group (setsid) is reparented to the runner and killed
  at the end. SIGINT, SIGTERM, SIGHUP and SIGQUIT stop every child and exit 3; SIGKILL or an
  out-of-memory kill cannot be caught, so run it under `timeout` when that matters.
- **Statuses.** `ok`, `no-verdict`, `timeout`, `truncated` (output over `--max-bytes`), `crash`
  (nonzero exit, bad launch form), `gated` (preflight failed), `not-installed`, `cancelled`.
  Anything except `ok` is a missing seat. A second review from a provider already seated cannot
  fill it (the launch command must run the slot's own CLI). Only Brando can waive a seat.
  A launch form that never ran (`not-installed`, `gated`, bad form) lets the next form of the same
  seat try; a form that ran ends the seat, so a blocking answer is never replaced by a fallback's.
- **A valid reply** ends with exactly one `VERDICT: MERGE` or `VERDICT: DO-NOT-MERGE` line that is
  the last non-empty line and is not inside a code fence (backtick or tilde fences, indented code
  and terminal colour codes are handled), with at least `--min-chars` (default 400) of prose
  outside code fences. The parser reads the seat's whole stdout, so a CLI that echoes the prompt
  or prints a transcript there can distort it: use each CLI's final-message mode. Any other
  line outside a fence that has the word "verdict" followed (after at most 24 symbols) by a vote
  word (bold, backticks, quotes, bullets, check boxes, underscores) makes the reply invalid; such
  lines never count as a vote. Only the first `--max-bytes` of a log is read. Detached helpers a
  seat leaves behind (found by the `MEGA_QA_SEAT` variable every seat's environment carries) are
  killed when that seat ends, and a final check marks a seat `changed` if
  its log differs from what was judged. A seat that fails the format check but
  whose last line still says DO-NOT-MERGE in any formatting, or that exits nonzero after a valid
  `VERDICT: DO-NOT-MERGE`, blocks the run (exit 1), and the reply of every seat that is not ok is
  printed in `collated.md` so nobody waives a missing seat without seeing it.
- **Overall.** `DO-NOT-MERGE` if any reporting seat says so (exit 1); `MERGE` only when all four
  report `MERGE` (exit 0); otherwise `INCOMPLETE` (exit 2). The exit code comes from seat
  statuses, never from the verdict words. Runner errors and signals exit 3.
- **What a seat sees.** A fresh snapshot of `--workdir` per launch form: tracked and non-ignored
  files of a git work tree (any git failure other than "not a repository" stops the seat), no
  `.git`, no `.env`, `.npmrc`, key, credential or state files by name, no `--out` folder, and
  only relative links to files that are copied too.
  Seats run with an environment allowlist; names containing token, secret, password, auth, or
  api key never pass, `CODEX_HOME` and `CLAUDE_CONFIG_DIR` go only to their own seat, and
  `--pass-env <seat>:<NAME>` adds one variable for one seat. Recorded commands have anything
  credential-shaped replaced by `<redacted>`.
- **Private output.** The run folder is mode 0700 and every file in it 0600. `{prompt}` launch
  forms (agy, Cursor agent) still place the prompt in the process arguments, visible to other
  users of the same host through `ps`; use `{prompt_file}` or stdin forms on shared hosts.
- **Launch forms** are those of the [procedure](../../skills/mega-qa/references/procedure.md).
  Point Codex or Claude at a wrapper with `MEGA_QA_CODEX_CMD` or `MEGA_QA_CLAUDE_CMD` (the command
  prefix replaces the first word; the table label, config hash and version probe then show the
  replacement). Replace any seat with `--config seats.json`
  (`{seat: [{label, cmd: [..., "{prompt}", ...], stdin?, preflight?}]}`). Record the actual model
  and effort each CLI reports: the label in the table is what the runner launched, not proof of
  what ran. The CLI version column probes the provider's own binary (the word after `--` for a
  wrapper).

## Threat model

The config file, the `MEGA_QA_*_CMD` variables and the environment are trusted input. The runner
guards against accidents and ordinary reviewer behaviour: a CLI that hangs, floods, echoes the
prompt, quotes examples, exits late, spawns background helpers, or a workdir that holds a stray
`.env`. It is not a sandbox against a hostile provider, and a seat can read and write whatever
the user can, so keep real credentials out of the snapshot and review in a throwaway worktree.

## Test

`python3 tools/mega-qa-runner/test_mega_qa_runner.py` uses fake seats only and calls no provider.
