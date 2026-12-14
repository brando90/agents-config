# Failing over and mega QA

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/round-robin/references/failover-and-mega-qa.md>

**TLDR:** Pick the account before each launch, move to the next pick when a limit hits, and give each mega QA reviewer its own pick.

## When it applies

When a run is heavy or unattended (experiments, mega QA, overnight or autonomous work, a billed batch), load the `round-robin` skill and run on the account it picks, which spreads load by spare credits across all accounts, Cursor/Grok included. Grok bots and coworker sessions dispatch heavy work to the picked account's CLI and only monitor and report themselves.

## Failing over

1. **Checkpoint first.** Save the dated, resumable checkpoint that `worker-recovery` requires (what ran, what is left, how to resume).
2. **Exclude the account that stopped.** Run `pick_account.py --snapshot <path> --exclude <id>`. If it shares a `pool` with other accounts, exclude all of them.
3. **Resume on the pick.** Continue the checkpoint with the CLI the picker names. Keep the pinned model, judge, effort, dataset and scoring protocol of a frozen experiment; if the next account cannot serve the pin, move on to the following one rather than changing the pin.
4. **Repeat** for each new limit. The `--exclude` list grows during one run; it is not saved.
5. **When the picker exits 3,** stop. The skipped reasons name the resets. Report the checkpoint and the earliest reset rather than spending credits.

A mid-run limit message is evidence the snapshot is out of date. When you can read the account's own meter, update the snapshot's number and read time from it; otherwise leave the file alone.

## Mega QA

[Mega QA](../../mega-qa/SKILL.md) pins its models per reviewer. When a reviewer's provider has several accounts (for example a Codex or Claude seat), ask the picker for that seat's account, and keep the seat's pinned model and effort.

- **One pick per stage.** Run the picker again before each stage and each reviewer, not once per QA. Allowances move during a long review.
- **Same provider family.** Seats keep their provider. Take the first pick whose `cli` belongs to the seat's family (`codexd*` for Codex, `clauded*` for Claude, `agy` for Gemini). The picker has no family filter, so use `--json` and select from `pick` and `fallbacks`.
- **Cursor or Grok seat.** Both draw on one shared allowance. Use it only when the picker lists `cursor-ultra` or `grok-ultra` (above its reserve); otherwise the seat is missing.
- **Independence.** Never fill a missing seat with another provider because an account is gated. A seat with no account is missing, and Mega QA reports it as missing.
- **Fresh final stage.** A stage that must start in a fresh context may use a different account of the same family; that does not change the stage order.
