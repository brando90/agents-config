# Snapshot schema

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/round-robin/references/snapshot-schema.md>

**TLDR:** One JSON file lists each account with its group, rank, CLI, allowance readings and read times; `scripts/pick_account.py` reads it and never writes it. The owner's real file lives in a private repository, not here.

## Top level

| Field | Meaning |
|---|---|
| `schema` | Format version, currently `1`. |
| `as_of` | When the snapshot was last refreshed, ISO 8601 with a UTC offset. |
| `source` | Where the numbers came from. |
| `policy.order` | Group names, most preferred first. Default `["personal", "vals", "stanford", "other"]`. An account whose group is not listed goes last. |
| `policy.default_reserve_pct` | Percent left below which an account is skipped. Default `20`. |
| `policy.stale_after_hours` | Oldest read the picker trusts. Default `12`. |
| `accounts` | List of accounts, below. |

## Account

| Field | Meaning |
|---|---|
| `id`, `label` | Stable short name (used by `--exclude`) and a display name. |
| `group` | One of the `policy.order` names. |
| `rank` | Order inside a group; lower first. |
| `cli` | The command to launch with (`codexd`, `clauded`, `agy`, `pi`...). `null` means no way to launch, so it is skipped. |
| `how` | One line: profile, model, limits, cautions. No secrets. |
| `windows` | Map of window name (`five_hour`, `weekly`) to `{ "left_pct": number or null, "resets": ISO time or null }`. Percent **left**, never used. |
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
4. Sort the rest by `policy.order`, then `rank`. The first is the pick; the others are the fallbacks.

## Exit codes

`0` an account was picked. `3` nothing is available: stop or wait. `2` the snapshot is missing or malformed.
