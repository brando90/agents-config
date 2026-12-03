# Diagnose a missing Claude desktop session

Find an index record the app created for the same account and organization.
Each record belongs to one folder under the Claude application support
directory.

```text
~/Library/Application Support/Claude/
  claude-code-sessions/<account uuid>/<org uuid>/local_<uuid>.json
```

On 11-02-2026 the Vals index already contained 75 personal session records
copied by hand. Terminal transcripts from `~/.claude-vals/projects` and
`~/.claude-su/projects` still lacked records. The app resumed transcripts
from `~/.claude/projects`.

The Vals profile also lacked the shared hooks and skills, and Stanford lacked
the shared `CLAUDE.md` import. After profile sync, all three profiles reported
`already in sync`. That check covers settings. The separate index and desktop
reload establish whether a terminal session appears.

The index format is private. The original integration was verified against
desktop app 4.4212.0 and Claude Code 2.1.309. If an update stops listing
generated records, compare their fields with a freshly app-written record.
