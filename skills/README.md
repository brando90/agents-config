# Skills index

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/README.md>

**TLDR:** Every skill is a folder with a `SKILL.md`, all in this one folder, and every former rule is now one of them: [INDEX_RULES.md](../INDEX_RULES.md) routes each rule number to its skill, and [Settings](#settings) lists the values a skill reads from `CLAUDE.md`. `config/pi/skills` is a link to this folder, so the Pi installer and the auto-sync service link every skill here into `~/.codex/skills`, `~/.claude/skills`, `~/.agents/skills` and `~/.gemini/config/skills`. A project skill lives in its repository’s `.claude/skills/` with a link in `.agents/skills/`, so [every client loads it](#share-skills-with-every-client).

## Skills

Each skill is a folder here with a `SKILL.md`. **Adapted from** names the numbered rules the skill replaces (the Hard Rules, Trigger Rules and Guidelines of [INDEX_RULES.md](../INDEX_RULES.md); the numbers still resolve there) or the upstream skill it came from. A blank cell means no numbered rule and no upstream skill.

| Skill | Adapted from | What it does |
|---|---|---|
| [`assistant`](assistant/SKILL.md) | Trigger Rule 87 | Reports results to Brando: what happened, what produced it, what is uncertain |
| [`atlas`](atlas/SKILL.md) |  | Controls tabs, bookmarks and history in the ChatGPT Atlas app on macOS |
| [`attachment-intake`](attachment-intake/SKILL.md) | Trigger Rule 28 | Saves attached images, screenshots and transcripts with their project |
| [`authorized-work`](authorized-work/SKILL.md) | Trigger Rules 17, 57; Guideline 14 | Finishes authorized work instead of asking again or adding limits |
| [`automatic-jobs`](automatic-jobs/SKILL.md) |  | Registers, logs and bounds every unattended Claude or Codex job |
| [`backup-summary-slides`](backup-summary-slides/SKILL.md) |  | Adds five backup slides to a talk or writes a five-slide summary |
| [`broad-investigation`](broad-investigation/SKILL.md) |  | Finds the cause of a failure from primary sources before declaring a blocker or asking the user |
| [`claude-app-session-sync`](claude-app-session-sync/SKILL.md) | Trigger Rules 73, 86 | Syncs Claude profiles, skills and hooks, and lists sessions in the desktop app |
| [`cli-accounts`](cli-accounts/SKILL.md) |  | Adds a Claude Code or Codex account profile and shows which account a session bills |
| [`collaborators`](collaborators/SKILL.md) |  | Resolves a person’s name, email and GitHub handle from the roster |
| [`compute-launch`](compute-launch/SKILL.md) | Trigger Rules 9, 55, 75, 80 | Launches GPU work on free devices and releases the hardware after |
| [`connector-tandem`](connector-tandem/SKILL.md) |  | Verifies connectors in each desktop, web or cloud task and bridges data when tools are missing |
| [`cross-machine-projects`](cross-machine-projects/SKILL.md) |  | Plans shared task views and remote project access for a project that runs on several computers |
| [`daily-research-slides`](daily-research-slides/SKILL.md) |  | Updates the Vals and Sanmi daily research decks |
| [`decisive-test`](decisive-test/SKILL.md) | Trigger Rules 50, 83 | Picks the cheapest test that settles an uncertain choice, then runs it |
| [`devices`](devices/SKILL.md) | Trigger Rules 59, 63, 65; Guideline 22 | Reaches Brando’s phone, editor, Mac and shell, and unfreezes a stuck Mac |
| [`doc-conventions`](doc-conventions/SKILL.md) | Trigger Rules 16, 53, 54, 90 | Titles, dates and names every note, document, deck and log |
| [`eval-runs`](eval-runs/SKILL.md) | Trigger Rules 61, 72 | Runs the whole declared evaluation: frozen matrix, preflight, full report |
| [`experiment-dates`](experiment-dates/SKILL.md) | Trigger Rule 88 | Adds start and end dates to experiment folder names without breaking links |
| [`expt-folders`](expt-folders/SKILL.md) | Trigger Rules 39, 49 | Gives each experiment one setup-named folder on main |
| [`expt-results`](expt-results/SKILL.md) | Trigger Rules 37, 92 | Keeps run results live, then publishes each verified result |
| [`fork-sync`](fork-sync/SKILL.md) |  | Keeps a working fork of a collaborator’s repository in sync with upstream |
| [`google-workspace`](google-workspace/SKILL.md) | Trigger Rules 68, 94, 95 | Creates, shares and saves Google files, calendar events and Drive uploads |
| [`instructions-maintain`](instructions-maintain/SKILL.md) | Hard Rules 6, 7; Trigger Rule 6; Guidelines 15, 16 | Edits agents-config and project agent instructions, with the checker as the gate |
| [`interactive-html-explainer`](interactive-html-explainer/SKILL.md) |  | Builds a standalone interactive HTML lesson with a diagram and chart |
| [`llm-judge-recipe`](llm-judge-recipe/SKILL.md) | Trigger Rule 77 | Checks a model judge against human ratings and for bias |
| [`mail`](mail/SKILL.md) | Trigger Rules 14, 26, 70; Guideline 23 | Sends one email to the right people, including run notices |
| [`meeting-notes`](meeting-notes/SKILL.md) | Trigger Rule 66 | Keeps a meeting transcript verbatim, then summarizes it with action items |
| [`mega-qa`](mega-qa/SKILL.md) | Trigger Rule 97 | Runs four independent reviews of one commit on explicit high or mega QA requests |
| [`mega-tech-report`](mega-tech-report/SKILL.md) | Trigger Rule 93 | Builds one chronological report from a `.tex` file per research result |
| [`ml-research-practice`](ml-research-practice/SKILL.md) | Trigger Rule 76 | Predicts what an evaluation will measure and traces one example |
| [`ml-research-writing`](ml-research-writing/SKILL.md) | Trigger Rule 13 | Writes a machine learning paper whose claims follow from its evidence |
| [`ml-training-recipe`](ml-training-recipe/SKILL.md) | Trigger Rule 98 | Checks the data, loss and training loop before tuning |
| [`model-budget`](model-budget/SKILL.md) | Hard Rules 8, 9; Guideline 19 | Picks the model and effort, wires provider keys and caps billed work |
| [`on-behalf-messages`](on-behalf-messages/SKILL.md) | Guideline 20 | Drafts, revises and sends messages as Brando |
| [`paper-build`](paper-build/SKILL.md) | Trigger Rules 35, 89; Guideline 24 | Commits a current PDF with every paper edit and keeps the appendix in bounds |
| [`paper-title-writing`](paper-title-writing/SKILL.md) |  | Puts the finding in a paper title and compares candidates |
| [`phd-defense-slides`](phd-defense-slides/SKILL.md) |  | Builds a doctoral-defense style talk from a paper |
| [`phd-defense-stanford`](phd-defense-stanford/SKILL.md) |  | Outlines one Stanford defense across several papers |
| [`pi-local-herdr`](pi-local-herdr/SKILL.md) |  | Runs Pi with Gemini or local Ollama and recovers a Herdr connection |
| [`proof-lean-numeric`](proof-lean-numeric/SKILL.md) | Trigger Rule 20; [`pcattori/pr-proof`](https://github.com/pcattori/skills/tree/b8d862b7719f998380b486c75f0b68c4b90ff738/skills/pr-proof) | Proves a claim with Lean or a numerical run and labels which |
| [`python-release`](python-release/SKILL.md) | Trigger Rule 11 | Bumps the version and publishes ultimate-utils to PyPI |
| [`qa-tiers`](qa-tiers/SKILL.md) | Hard Rule 3; Trigger Rules 10, 43 | Runs QA at the tier Brando named, with two families for benchmark references |
| [`question-screenshot-ingest`](question-screenshot-ingest/SKILL.md) | Trigger Rule 29 | Turns a “Q go” screenshot into a numbered research question packet |
| [`reader-clarity`](reader-clarity/SKILL.md) | Hard Rule 10; Trigger Rules 23, 24, 79; Guideline 17 | Writes so a cold reader follows: no shorthand, checked names and spelling |
| [`reply-format`](reply-format/SKILL.md) | Hard Rules 4, 5; Trigger Rules 15, 27, 41, 74 | Opens once, answers directly and closes with graded next steps |
| [`repo-init`](repo-init/SKILL.md) |  | Onboards a repository to agents-config and checks that it loads the shared rules |
| [`repo-leftovers`](repo-leftovers/SKILL.md) | Trigger Rules 18, 19 | Lands or removes leftover branches, pull requests and temporary copies |
| [`repo-publish`](repo-publish/SKILL.md) | Hard Rule 2; Trigger Rules 7, 8, 81 | Commits, pushes and merges verified work straight to main |
| [`repo-publish-remote`](repo-publish-remote/SKILL.md) | Trigger Rule 46 | Lands a remote worker’s finished result on main |
| [`round-robin`](round-robin/SKILL.md) |   | Picks the AI account with allowance left for heavy or unattended work and fails over on limits |
| [`repo-worktrees`](repo-worktrees/SKILL.md) |  | Gives each parallel agent its own git worktree and removes it once its work is preserved |
| [`research-launch-stack`](research-launch-stack/SKILL.md) |  | Prepares a paper launch: project page, thread, blog draft and assets |
| [`review-paper`](review-paper/SKILL.md) |  | Reviews a machine learning submission in Brando’s words |
| [`sail-blog-writing`](sail-blog-writing/SKILL.md) | Trigger Rule 31 | Turns a paper into a Stanford AI Lab blog post or teaser |
| [`sbsbz-cardinal-print-flyers`](sbsbz-cardinal-print-flyers/SKILL.md) |  | Prints Stanford Bachata Sensual & Brazilian Zouk flyers on Cardinal Print |
| [`sbsbz-financial-officer`](sbsbz-financial-officer/SKILL.md) |  | Handles the club’s financial-officer tasks: invoices, quotes and funding requests |
| [`sdr-scholar-mirror`](sdr-scholar-mirror/SKILL.md) |  | Publish Stanford Digital Repository (SDR) mirrors and verify public Google Scholar links |
| [`scientific-terminology`](scientific-terminology/SKILL.md) | Trigger Rule 85 | Uses one term per concept across a paper |
| [`secrets`](secrets/SKILL.md) | Hard Rule 1; Guidelines 18, 21 | Keeps credentials out of diffs and finds keys without printing them |
| [`shared-state`](shared-state/SKILL.md) | Trigger Rule 71 | Reads agent-sync state at the start and logs one line at the end |
| [`skill-write`](skill-write/SKILL.md) | [`pcattori/skill-write`](https://github.com/pcattori/skills/tree/b8d862b7719f998380b486c75f0b68c4b90ff738/skills/skill-write), vendored unchanged | Authors and organizes agent skills |
| [`slides-commit`](slides-commit/SKILL.md) | Trigger Rule 40 | Commits each slide deck with regenerated PDF and Markdown siblings |
| [`snap-access`](snap-access/SKILL.md) | Trigger Rules 38, 78 | Reaches SNAP hosts and submits Slurm jobs |
| [`technical-explainer-style`](technical-explainer-style/SKILL.md) | Trigger Rule 60 | Explains a technical idea through claims, definitions and examples |
| [`time-sensitive-requests`](time-sensitive-requests/SKILL.md) | Trigger Rule 99 | Extracts and finishes a payment, bill, fine, citation, refund or other time-sensitive personal request |
| [`valkyrie`](valkyrie/SKILL.md) |  | Sets up and diagnoses Vals Valkyrie, its benchmark services and its model gateway |
| [`verdict-evidence`](verdict-evidence/SKILL.md) | Hard Rule 11; Trigger Rule 47 | Shows the measurements behind every verdict, comparison or result |
| [`veribench-runs`](veribench-runs/SKILL.md) | Trigger Rules 82, 84; Guideline 25 | Labels every VeriBench number with its release |
| [`verified-host-bootstrap`](verified-host-bootstrap/SKILL.md) |  | Rebuilds an integration on a new machine from a host where it already works |
| [`web-access`](web-access/SKILL.md) | Trigger Rules 34, 62, 96 | Reaches a site by the first route that finishes |
| [`weekly-notes`](weekly-notes/SKILL.md) | Trigger Rules 56, 64 | Reads the weekly notes before planning, then files the weekly update |
| [`worker-board`](worker-board/SKILL.md) | Trigger Rules 45, 52 | Keeps the master checkpoint and agent board current |
| [`worker-dispatch`](worker-dispatch/SKILL.md) | Trigger Rules 12, 42, 51, 69 | Dispatches, resumes and supervises background workers |
| [`worker-prompt`](worker-prompt/SKILL.md) | Trigger Rules 36, 67 | Writes the prompt, runbook or handoff for another coding agent |
| [`worker-recovery`](worker-recovery/SKILL.md) | Trigger Rules 44, 48, 58 | Checkpoints, then continues past a usage, context or capacity limit |
| [`write-abstract`](write-abstract/SKILL.md) | Trigger Rule 22 | Drafts a machine learning abstract from notes and evidence |
| [`write-blog-post`](write-blog-post/SKILL.md) | Trigger Rule 25 | Writes and edits posts for Brando’s personal blog |
| [`write-derivation-pdf`](write-derivation-pdf/SKILL.md) | Trigger Rule 91 | Typesets a derivation with its assumptions and limits |
| [`write-for-humans`](write-for-humans/SKILL.md) | [`pcattori/write-for-humans`](https://github.com/pcattori/skills/tree/b8d862b7719f998380b486c75f0b68c4b90ff738/skills/write-for-humans), vendored unchanged | Writes Markdown that people can scan |
| [`write-intro`](write-intro/SKILL.md) | Trigger Rule 21 | Writes the introduction from the abstract and the results |
| [`write-linkedin-post`](write-linkedin-post/SKILL.md) | Trigger Rule 33 | Announces a paper on LinkedIn with checked results and credits |
| [`write-poster`](write-poster/SKILL.md) | Trigger Rule 30 | Turns a paper into a conference poster and checks readability |
| [`write-tweet-thread`](write-tweet-thread/SKILL.md) | Trigger Rule 32 | Writes a numbered research thread and checks each post’s length |

Personal skills with private content go in the Git-ignored `config/pi/private-skills/` and are never committed.

**Vendored skills.** `skill-write` and `write-for-humans` are copied unchanged from
[pcattori/skills at `b8d862b`](https://github.com/pcattori/skills/tree/b8d862b7719f998380b486c75f0b68c4b90ff738/skills)
(12-07-2026), under the MIT License. Each folder keeps Pedro Cattori’s `LICENSE`.
To update them, copy both folders from a newer commit, change the hash here and
edit nothing but paths.

The old Pi copy of `pi-local-herdr` is kept in [`archive/pi-local-herdr-pi-copy-2026-10-27/`](../archive/pi-local-herdr-pi-copy-2026-10-27/); deleting it is part of Stage 3 and waits on Brando's word.

## Settings

Some skills read settings from the `## Skill settings` section at the end of `CLAUDE.md` and `AGENTS.md`, under a heading named for the skill. The values in this repository are Brando’s: replace them with yours when you reuse a skill, and leave out any you don’t need. Put the section in the file your harness always loads, like `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, or `~/.pi/agent/AGENTS.md`:

```markdown
## Skill settings

Each skill reads its own block. A skill with no block needs no settings.

### worker-prompt

- **Default tier:** Codex GPT-5.6 Sol at `high` (`xhigh` only for hard reasoning), or the matching Claude Code tier.
- **Bulk-experiment tier:** for well-specified bulk experiments, a regular thinking tier such as `claude-sonnet-5` or GPT-5.6 Terra.
```

A skill reads the block that its steps name (“your `mail` settings”); a value two skills need lives in one block. `scripts/check_instruction_docs.py` checks that every block is read by a skill, that every pointer has a block, and that this table lists each setting once.

| Skill | Setting | Default |
|---|---|---|
| `automatic-jobs` | Default model | None |
| `automatic-jobs` | Max-effort models | None |
| `automatic-jobs` | Weekly meters | None |
| `collaborators` | Canonical roster file | None |
| `compute-launch` | Pre-approved cluster | None; launch anyway, waiting only for cost or a missing credential (Hard Rule 5) |
| `compute-launch` | Reachable clusters | None |
| `compute-launch` | Free-GPU hosts | None |
| `devices` | Own contact name | None |
| `doc-conventions` | Daily-deck time | None |
| `eval-runs` | Gate settings directories | None |
| `eval-runs` | Launch gate script | None, so ask before each launch |
| `eval-runs` | Gate limits | None, so use the gate script's own defaults |
| `eval-runs` | Project spend threshold | None, so ask before each Vals-paid run |
| `eval-runs` | Hard spend limit | None, so ask |
| `eval-runs` | Per-task cost source | None, so use the latest run records |
| `google-workspace` | Agent Sync Drive folder | None |
| `google-workspace` | Guest addresses | None |
| `mail` | Sender | None |
| `mail` | Password file | None |
| `mail` | Notification address | None |
| `mail` | Default CC | None |
| `meeting-notes` | Template | None |
| `model-budget` | Master (strongest) models and efforts | None |
| `model-budget` | Key restrictions | None |
| `model-budget` | Balances | None |
| `paper-build` | Installed tools per host | None, so detect with `command -v` |
| `paper-build` | launchd label | None |
| `python-release` | ultimate-utils checkout | None |
| `python-release` | PyPI token file | None |
| `qa-tiers` | Repair driver | None |
| `reader-clarity` | Internal planning shorthand | None |
| `reader-clarity` | Contacts file | None |
| `reader-clarity` | Path examples | None |
| `reply-format` | Default collaborator | None, so the collaborator the conversation implies |
| `repo-leftovers` | Evidence folder | None |
| `repo-publish` | Read-only mirror | None |
| `repo-publish-remote` | Token file | None |
| `round-robin` | Snapshot path | `ROUND_ROBIN_SNAPSHOT`, else `~/agent-sync/round-robin/accounts.json` |
| `round-robin` | Policy | Order personal, Vals, Stanford, other; 20% reserve; 12 hours stale |
| `secrets` | Key directory | None |
| `secrets` | Common non-model files | None |
| `secrets` | Provider key files | None |
| `shared-state` | State repo | None |
| `shared-state` | Public inbox | None |
| `shared-state` | Assistant tag | None |
| `shared-state` | Assistant | None |
| `slides-commit` | Backup-only decks | None |
| `verdict-evidence` | Pi and best open-weight model setup | None |
| `veribench-runs` | Claude-side pass model and effort | None |
| `veribench-runs` | Paper and deck | None |
| `web-access` | Sender numbers | None |
| `web-access` | Messages page | None |
| `weekly-notes` | Document per project | None |
| `weekly-notes` | Links file | None, so the machine’s agent memory |
| `weekly-notes` | Default projects | None |
| `worker-board` | Client label | None |
| `worker-dispatch` | Launchers | None |
| `worker-dispatch` | Job log directory | None |
| `worker-prompt` | Default tier | None |
| `worker-prompt` | Bulk-experiment tier | None |
| `worker-recovery` | To-do heading | `none` |
| `worker-recovery` | Eligible accounts and clients | None |

## Machine learning skills

Pick every row that applies. Read the linked skill before the corresponding step.
If your client does not list a skill, open its `SKILL.md` under `~/agents-config/skills/` directly.

| What are you doing? | Skills to read | Shared rules |
|---|---|---|
| Design an experiment, check a scorer or explain a surprising result | [Research practice](ml-research-practice/SKILL.md) · [Lecture sources](ml-research-practice/references/source-cs229/README.md) | [76](ml-research-practice/references/practice-trigger.md#trigger-rule-76) |
| Train, fine-tune or tune against an evaluation | [Training recipe](ml-training-recipe/SKILL.md) · [Optional diagnostics](ml-training-recipe/references/checklist.md) | [98](ml-training-recipe/references/training-trigger.md#trigger-rule-98) |
| Build or validate a large language model judge or reward model | [Judge recipe](llm-judge-recipe/SKILL.md) | [77](llm-judge-recipe/references/judge-trigger.md#trigger-rule-77) |
| Write a paper or report | [Research writing](ml-research-writing/SKILL.md) · [Scientific terminology](scientific-terminology/SKILL.md) | [13](ml-research-writing/references/paper-work.md#trigger-rule-13), [85](scientific-terminology/references/ml-terms.md#trigger-rule-85) |
| Review a paper | [Paper review](review-paper/SKILL.md) | [13](ml-research-writing/references/paper-work.md#trigger-rule-13) |

For example, when fine-tuning a judge, use research practice to define the evaluation,
the training recipe to check the run before a sweep, and the judge recipe to compare
predictions with human ratings.

## Write a skill

Load Pedro Cattori’s [`skill-write`](skill-write/SKILL.md) and
[`write-for-humans`](write-for-humans/SKILL.md) skills, then read the
[shared writing guide](../docs/instruction-audit/README.md#write-agent-instructions)
and the [Stanford defense example](phd-defense-stanford/SKILL.md).

1. Match the folder and frontmatter name. Describe the distinct requests that
   load the skill in the user’s words.
2. **Test the description alone.** After reading only the `description`, a
   person must be able to say what the skill does and when it loads. Open with a
   plain-words summary of what it does unless the name already says it. Then
   write `Use when` and list the distinct cases in the words the user would
   actually say. Use no jargon and no synonyms for the same case.
   For example, ❌ `Use when working on docs, documentation or writing.`
   ✅ `Write Markdown that people can scan. Use when writing or revising docs, READMEs, PR descriptions, or skills.`
3. Give `SKILL.md` one task heading. State the required steps and their checks
   there. Link specialized procedures and examples in `references/` where needed.
4. Run `python3 scripts/check_instruction_docs.py` from the root. Do not add
   files to `workflows/` or `writing/`: they hold only redirects to skills.

## Share skills with every client

As of 12-09-2026

Claude Code, Codex, Cursor, Antigravity and Grok must load the same rules and
skills in every repository. They look in different folders, so keep one real
copy and link the rest to it.

1. **Put each project skill in `.claude/skills/<name>/`.** Commit the real
   folder there and nowhere else in the repository.
2. **Link it from `.agents/skills/<name>`.** Codex and Antigravity never read
   `.claude/skills/`. From the repository root, run:

   ```bash
   mkdir -p .agents/skills
   for d in .claude/skills/*/; do
     n=$(basename "$d")
     if [ -e ".agents/skills/$n" ] && [ ! -L ".agents/skills/$n" ]; then echo "delete the copy .agents/skills/$n first"; continue; fi
     ln -sfn "../../.claude/skills/$n" ".agents/skills/$n"
   done
   git add .agents/skills
   ```

3. **Keep the shared project rules in `AGENTS.md`.** Every client reads it,
   except that Claude Code reads `CLAUDE.md` instead when both exist. Keep the
   two files identical.
4. **Trust the repository in Grok once.** Grok skips project rules and skills in
   a folder you have not trusted. Run `grok --trust` in the repository, then quit.
5. **Verify before you commit.** This prints nothing but `in sync` when every
   entry is a working link and both folders list the same skills:

   ```bash
   for l in .agents/skills/*; do test -L "$l" || echo "COPY $l"; test -f "$l/SKILL.md" || echo "BROKEN $l"; done; diff <(ls .claude/skills) <(ls .agents/skills) && echo "in sync"
   ```

Personal skills for every project live in `~/agents-config/skills/<name>/`.
The [installer](../config/pi/README.md#shared-skills-migration--10-24-2026)
links them into each client’s user folder. After a client update, rerun the
canary check: `python3 ~/agents-config/scripts/check_skill_discovery.py` makes
one short subscription call per client and case, and `--no-model` makes none.

### What each client reads

Tested on Brando’s Mac on 12-09-2026 with
[`check_skill_discovery.py`](../scripts/check_skill_discovery.py): each client
found a canary skill or rules file, or it did not. Links means it followed a
committed symbolic link to the skill folder.

| Client | Project rules | Personal rules | Project skills | Personal skills | Evidence |
|---|---|---|---|---|---|
| Claude Code 2.1.340 | `CLAUDE.md`, or `AGENTS.md` when no `CLAUDE.md` exists | `~/.claude/CLAUDE.md` | `.claude/skills`, links | `~/.claude/skills` | Test; [skills](https://code.claude.com/docs/en/skills), [memory](https://code.claude.com/docs/en/memory) |
| Codex 0.175.0 | `AGENTS.md` | `~/.codex/AGENTS.md` | `.agents/skills`, links | `~/.agents/skills`, `~/.codex/skills` | Test; [skills](https://learn.chatgpt.com/docs/build-skills), [rules](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| Antigravity CLI 1.5.27 (`agy`) | `AGENTS.md`, `GEMINI.md` | The agents-config plugin’s `rules/` | `.agents/skills`, links; old `.agent/skills` | `~/.agents/skills`, `~/.gemini/config/skills` | Test; [skills](https://antigravity.google/docs/skills), [rules](https://antigravity.google/docs/rules), `agy changelog` 1.5.16 |
| Grok Build 1.0.106 (`grok`) | `AGENTS.md`, `CLAUDE.md`, after folder trust | `~/.grok/AGENTS.md`, `~/.claude/CLAUDE.md`, `~/.cursor/rules` | `.grok`, `.agents`, `.claude` and `.cursor` skills, links, after folder trust | `~/.grok`, `~/.agents`, `~/.claude` and `~/.cursor` skills | Test; [skills](https://docs.grok.com/build/features/skills-plugins-marketplaces), `~/.grok/docs/user-guide/08-skills.md` |
| Cursor CLI 2026.11.11 (`agent`) | `AGENTS.md`, `CLAUDE.md` | `~/.cursor/rules` | `.cursor`, `.agents`, `.claude`, `.codex` and `.grok` skills | `~/.cursor`, `~/.agents`, `~/.claude` and `~/.codex` skills | Documentation and installed code; not tested because the CLI was signed out; [skills](https://docs.grok.com/build/agents-window/skills) |

No tested client read `.gemini/skills`. The Antigravity app and editor document
only `~/.gemini/config/skills` for personal skills, so the installer links there
too. Cursor’s documentation pages now redirect to Grok Build’s at `docs.grok.com`.

## Rolling this out to the hosts

No re-install is needed. `config/pi/skills` is a link to this folder, so live links (for example `~/.claude/skills/atlas` pointing at `~/agents-config/config/pi/skills/atlas`) keep resolving after `git pull` and are not rewritten. Enrolled hosts link every new skill folder through the auto-sync service by themselves. A host that already holds a different copy under a new skill’s name stops with “Existing skill copy differs”; run `python3 ~/agents-config/config/pi/install.py --runtime-only --adopt-skill-copies` there once to back up that copy and link the skill.

Order matters: pull on every enrolled host (the Mac and the SNAP shared checkout) at about the same time. A host that has not pulled yet receives the new skill files from the auto-sync hub into its old real `config/pi/skills/` folder, and its next `git pull` then stops with "config/pi/skills ... Aborting" (the refresh hook prints a warning). Recovery on that host:

```
git -C ~/agents-config status --short config/pi/skills
# move the listed files into ~/Desktop/skills-aside/ (they are copies of files that now live in skills/), then:
git -C ~/agents-config pull --ff-only
```

If the installer ever reports a duplicate skill name, run `ls -l ~/.claude/skills ~/.codex/skills ~/.agents/skills` and remove the stale copy it names.
