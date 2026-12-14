# Snapshot schema

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/round-robin/references/snapshot-schema.md>

**TLDR:** One JSON file lists each account with its group, rank, CLI, allowance readings and read times; `scripts/pick_account.py` reads it and never writes it. The owner's real file lives in a private repository, not here.

## Top level

| Field | Meaning |
|---|---|
| `schema` | Format version, currently `1`. |
| `as_of` | When the snapshot was last refreshed, ISO 8601 with a UTC offset. |
| `source` | Where the numbers came from. |
| `policy.order` | Group names used only to break ties, most preferred first. Default `["personal", "stanford", "other", "vals"]`. An account whose group is not listed goes last. The old default `["personal", "vals", "stanford", "other"]` is treated as the new default. |
| `policy.default_reserve_pct` | Percent left below which an account is skipped. Default `20`. |
| `policy.stale_after_hours` | Oldest read the picker trusts. Default `12`. |
| `policy.reset_boost_k` | Strength of the soon-reset boost in the score. Default `24`. |
| `policy.default_reset_hours` | Hours to reset assumed when no live window gives a reset time. Default `168`. |
| `accounts` | List of accounts, below. |

## Account

| Field | Meaning |
|---|---|
| `id`, `label` | Stable short name (used by `--exclude`) and a display name. |
| `group` | One of the `policy.order` names. `cursor-ultra`, `grok-ultra` and any account with `pool: "ultra"` count as `personal` for tie-breaks, whatever group they list. |
| `rank` | Order inside a group; lower first. Only used to break ties. |
| `cli` | The command to launch with (`codexd`, `clauded`, `agy`, `agent`, `pi`...). `null` means no way to launch, so it is skipped. |
| `how` | One line: profile, model, limits, cautions. No secrets. |
| `windows` | Map of window name (`five_hour`, `weekly`) to `{ "left_pct": number or null, "resets": ISO time or null }`. Percent **left**, never used. `resets` may be missing; the picker then assumes 168 h. |
| `read` | When the readings were taken, ISO 8601 with offset. `null` means never read, so it is skipped. |
| `reserve_pct` | Overrides `policy.default_reserve_pct` for this account. |
| `stale_after_hours` | Overrides `policy.stale_after_hours` for this account. |
| `stale`, `stale_note` | `true` skips the account whatever its age. Set it when the source says the reading is stale. |
| `enabled`, `disabled_reason` | `false` skips the account (not set up, not a rotation lane). |
| `jobs` | If present, only these job kinds (for example `["writing"]`) may use it; match with `--job`. |
| `pool` | Accounts that share one allowance share a `pool` name. Informational: when one hits a limit, exclude all of its pool. |
| `state`, `note`, `read_source`, `read_note`, `doc_row` | Free text for people. The picker ignores them. |

## How the picker decides

1. Drop disabled, wrong-job, no-CLI, never-read, marked-stale and too-old accounts.
2. Drop a window whose `resets` time has passed: that reading describes a window that has since refilled. If an account has no other numeric window it is skipped until someone re-reads it.
3. Skip the account when any remaining window shows less than the reserve left. A missing number is never guessed: an account with no numeric window is skipped.
4. Score each remaining account: `spare = pct_left - reserve`, using the tightest live window's percent left; `hours_to_reset` = hours until the soonest upcoming `resets` among its live windows (168 if none is given); `score = spare * (1 + k / max(hours_to_reset, 1))`, `k = 24` by default.
5. Pick one account by weighted random draw, with probability `score / sum(scores)` (uniform if every score is 0). `--greedy` picks the highest score; `--seed` makes the draw reproducible. Equal scores are ordered by `policy.order`, then `rank`.
6. The other eligible accounts are the fallbacks, listed by score, highest first.

The soon-reset boost favors credits that would expire unused. The tie order (personal, then Stanford, other, Vals) never overrides the score. The fixed-priority plan router (`tools/plan-router`, Vals and Stanford lanes first) is a separate tool with its own order; both honor reserves and the no-extra-charges rule. The picker reads numbers and never refreshes them: refresh a snapshot only from an account's own meter, and keep its read time.

## Exit codes

`0` an account was picked. `3` nothing is available: stop or wait. `2` the snapshot is missing or malformed.
