---
name: round-robin
description: Spreads heavy or unattended agent work across the owner's AI accounts by spare credits. Use when starting experiments, a mega QA, overnight or autonomous work, a billed batch, or when a running job hits a usage limit.
---

# Spread heavy work across the accounts that have credits

Pick the account first, then launch. A picker script reads a snapshot of each account's remaining allowance, Cursor/Grok included, and names the account with the most spare credits. Any project's heavy run uses it, judge and verifier experiments (vb, vb-priv, cert judge, trustworthy judges, corr vs ce) most of all.

## Rules (Brando, Dec 14 2026)

- **Rotate per request (Brando, Dec 16 13:16):** each request goes to the included-plan lane served least recently (Vals, Stanford, Cursor, Grok, the Google plan with its orchestrator models), so the accounts drain at about the same rate and none is run to its limit. His personal Codex and Claude come after those lanes. `plan-rr` keeps the rotation in `~/.local/state/plan-router/rotation.json` and logs each answered request to `rotation-log.jsonl`. vb-priv jobs add `--vals-only`.
- **Keys as extra lanes (Brando, Dec 16 13:19):** the Koyejo lab key and the Vals key (Pi harness) run after the plan lanes without `--allow-paid`, 6 small jobs a day each; `plan-rr --spend` prints their use per lane. Other keys still need `--allow-paid`. Overage and credit purchases stay off.
- **Never stall:** launch on the picker's pick and fail over to the next on a limit. Never wait while any account has included usage. Brando: "experiments don't stall for key projects, especially if we have accounts that still have usage."
- **Key projects:** vb, vb-priv, corr vs ce and anarres jobs launch with `plan-rr --key-project` (implies `--urgent`) when the plan router (`tools/plan-router`) is in use, so they never sit in the exit-5 WAIT; other jobs may add `--wait` to sleep until the WAIT time and run.
- **vb-priv stays on Vals accounts:** exclude every other account from its pick.
- **Included usage only:** no overage, credits or top-ups on any account. It is a billing limit, never a cap on experiments.
- **Stale is not empty:** a stale or missing reading is not "no allowance": `plan-rr` re-reads the lane (router refresh, login or usage read, never a prompt probe) before skipping it, and never pays because of it; heavy jobs may end on the Google plan.
- **Cursor/Grok is an ordinary lane:** the picker takes it when it scores. No special routing.

## GitHub Copilot on Macs

Use `github-copilot` for self-contained prompts that allow automatic model selection.
Skip it for fixed models, tool use, heavy jobs, experiments, writing and Vals-only work.
Pass the job type to the picker and add `--skip github-copilot` to the router for other
ineligible jobs. The picker reads a local allowance alongside the default snapshot.
The router checks the signed-in account and live allowance before each request.
It reserves 20% plus a rounding margin and a 30-credit job cap.

On each Mac, run `tools/plan-router/install-copilot-mac.sh` from the repo root.
Sign in locally with `copilot-su login --web-flow` if needed. Check GitHub for
the current plan and confirm paid usage is off. Run
`copilot-rr --verify free --account LOGIN --included-only` with the actual login.
Use `student` when GitHub shows an active Student plan. Repeat after a plan change
or 30 days. The check sends a small coding prompt and requires the correct answer.
Use `copilot-rr --status` to refresh the meter without sending a prompt.
Never copy sign-in credentials between Macs.

## Steps

1. **Find the snapshot:** use the path in your `round-robin` settings or `ROUND_ROBIN_SNAPSHOT`, and `git pull --rebase` its repository. If it is missing or unreadable, stop and report it; never guess an account.
2. **Run the picker:** `python3 ~/agents-config/skills/round-robin/scripts/pick_account.py --snapshot <path>`. Add `--json` to parse the result, `--job writing` for writing-only routes, `--greedy` for the top score, `--seed <value>` to repeat a draw. How it decides: [snapshot schema](references/snapshot-schema.md#how-the-picker-decides).
3. **Launch on the pick** with the CLI it prints, under the pins your task needs (`model-budget`, `worker-dispatch`). Record the account, CLI, model and the picker's reading in the job's checkpoint.
4. **On a usage limit,** rerun the picker with `--exclude <account-id>` and continue the checkpoint on the next account ([failing over](references/failover-and-mega-qa.md#failing-over)). `plan-rr` does this itself: a failing lane is recorded and skipped, and pay-per-call Pi keys run only with `--allow-paid`.
5. **For mega QA,** ask the picker for each reviewer stage's account ([Mega QA](references/failover-and-mega-qa.md#mega-qa)).
6. **On exit code 3,** every account is gated. Read the reasons first: an account skipped as stale, never read or past its reset window may have room, so re-read its own meter, update the snapshot, and rerun. If all are still gated, checkpoint and report the earliest reset; for a key project also say which account returns first. Never use paid credits, overage, top-ups or a key you were not given for the job.

After changing the picker, run `python3 ~/agents-config/skills/round-robin/scripts/test_pick_account.py`; every test must report `ok`.

## Rules of engagement

- **Authorized:** reading the snapshot, running the picker, and launching on its pick through that account's own CLI.
- **Ask only when:** the rules name no case. Exit code 3 is a stop, not a question.
- **Ends when:** the job is launched on the picked account with the pick recorded, or the stop is reported.
