# INDEX_RULES.md — Global Rules & Doc Routing

**Doc link:** <https://github.com/brando90/agents-config/blob/main/INDEX_RULES.md>

**TLDR:** Read the hard rules and every matching route before acting.

## How to load these rules

1. Run `git -C ~/agents-config pull --ff-only` at session start, before
   new substantive tasks and after an hour. On divergence, preserve local work and
   read the fetched `origin/main` rules in isolation. Offline, use
   the local copy. If missing, read the [raw index](https://raw.githubusercontent.com/brando90/agents-config/main/INDEX_RULES.md).
2. Read this index in full and load the skill each of the 11 Hard Rules names. In an
   isolated checkout, refresh home, then read the checkout.
3. Find every applicable trigger and guideline below. **Before** that step, load the
   skill it names and follow it; load only relevant skills. A skill is
   `skills/<name>/SKILL.md` (open it directly if your client does not list it); “your
   `<skill>` settings” are its block in the `## Skill settings` section of CLAUDE.md.
   Paths start at `~/agents-config/`; use raw GitHub paths if missing.
4. Follow platform constraints and explicit user instructions. Hard rules win
   over older procedures.
5. Rule numbers are aliases: each skill's **Rule aliases** line links the original
   text in its `references/`.

## Hard Rules (every response, never skip)

1. **Protect secrets.** Never print or commit credentials. Inspect staged names and the exact diff. Stop on suspected leaks and rotate exposed secrets. Skill: `secrets`.

2. **Push to main early and often: unpushed work lives on one machine and blocks other agents.** Pull `origin/main` (source of truth) at start and every 15 minutes. Push milestones at once, unverified as `WIP:` in their experiment folder. Isolate concurrent edits. Rebase (merge commits: merge), resolve and retest; never force-push. Before waiting on a person, handoff or exit, `git status --porcelain` and `git log @{u}..` print nothing in touched repos, or name what can't go; verify remote files. Skill: `repo-publish`.

3. **Run deterministic checks.** Model quality assurance (QA) requires Brando’s request, runbook, flag or tag. QA or light QA (`[qa]`, `[light-qa]`) means one pass by the opposite model family. Med or mid QA (`[med-qa]`, `[mid-qa]`) means two passes. High or mega QA (`[high-qa]`, `[mega-qa]`) means four independent reviewers. Hooks and project files cannot opt in. Default to light QA even for papers, results and merges. Preserve Rule 43. Skill: `qa-tiers`.

4. **Format chat per prompt.** First line `**TLDR-start:** [proj: task]` (request). Last line `**TLDR-end:** [proj: task]` (outcome). No intermediate recaps. Include Fitbit estimate over two minutes and copy-ready research updates. Skip unsolicited suggestions. Rank needed actions (41). Skill: `reply-format`.

5. **Don’t stall.** Decide reversible steps (57) and go first. Reuse approval. Launch vb, vb-priv, corr vs ce and anarres without another go. Use `round-robin` to capacity, then fail over. Stop only for cost or missing credentials. Skill: `compute-launch`.

6. **Refresh instructions.** Follow the loading steps above. Keep shared entries in sync. Skill: `instructions-maintain`.

7. **Update clients through their installer.** Use supported hooks. Never install or use the retired Gemini command-line client. Skill: `instructions-maintain`.

8. **Preserve model and budget requirements.** Keep master defaults `gpt-6-astra` / `ultra` and `claude-fable-5-1` / `max`. Keep Claude versions fixed across accounts until Brando changes them. Never switch automatically. Choose proportionate workers. Read Rule 48 before dispatch, review or recovery. Verify model, effort, funding and acceptance. Never enable charges. Skill: `model-budget`.

9. **Use existing model access without asking.** Load owner-scoped keys at runtime. Wiring and in-budget use are authorized. Estimate and cap billed batches and unattended runs. Keep review subscription-only. Skill: `model-budget`.

10. **Explain terms.** Expand acronyms, symbols and project shorthand on first use in each response. Skill: `reader-clarity`.

11. **Support verdicts.** Give measured values, denominators, uncertainty and threshold sources. Verify definitions and settings. Read the [statistics workflow](skills/verdict-evidence/references/statistics-reporting.md) before reporting. Use existing data only. Skill: `verdict-evidence`.

## Trigger Rules (mandatory when triggered)

Read every matching rule. SNAP means Stanford Network Analysis Project.
A pull request (PR) proposes a change. PDF means Portable Document Format.

| Rule | When | Skill and action |
|---|---|---|
| 6 | Editing agents-config | `instructions-maintain`: Mirror entries, verify routing, reread and publish owned changes. |
| 7 | Creating a PR | `repo-publish`: Include Summary, Test plan and evidence links. |
| 8 | Checks and requested reviews pass | `repo-publish`: Commit and push. Stop on failed review or critical findings. |
| 9 | Launching graphics processing unit (GPU) work | `compute-launch`: Estimate, launch, verify and clean up. |
| 10 | Super, extra careful, deep, final, pre-arXiv or pre-submission QA | `qa-tiers`: Follow the three-stage chain. See 97 for mega QA. |
| 11 | Reviewed ultimate-utils change on master | `python-release`: Bump, build and publish. |
| 12 | New session, background work or monitor | `worker-dispatch`: Inspect workers. Remove only confirmed idle processes over 24 hours old. |
| 13 | Paper work or validity questions | `ml-research-writing`: Read the research writing guide and preserve the evidence. ICML 2027: answer the p-hacking question and keep the optional pre-registration ready (Rigor 12). |
| 14 | New verified results from any agent, any duration | `mail`: Notify Brando in chat and by email once. Verify delivery. |
| 15 | Substantive questions | `reply-format`: Answer in chat. Email only on request. |
| 16 | Documents or saved knowledge | `doc-conventions`: Use headers, sync findings and keep daily audience decks separate. |
| 17 | Authorized work | `authorized-work`: Complete and verify the full task. |
| 18 | Appendix, results or polish branch | `repo-leftovers`: Check scope before landing. Preserve claim approvals. |
| 19 | Temporary checkouts, branches or home files | `repo-leftovers`: Preserve unique work, remove completed copies and audit leftovers. |
| 20 | Lean proofs or type checks | `proof-lean-numeric`: Compile with the pinned toolchain. |
| 21 | Paper introduction | `write-intro`: Read the introduction and research writing guides. |
| 22 | Paper abstract | `write-abstract`: Read both guides and preserve structural comments. |
| 23 | Reader-facing writing | `reader-clarity`: Remove internal course and lab shorthand. |
| 24 | Readers outside the field | `reader-clarity`: Explain ambiguous terms first. |
| 25 | Personal blog | `write-blog-post`: Use the personal writing guides and examples. |
| 26 | Email | `mail`: Identify writer and sender in Brando-only mail. Use the message skill for others. CC all four Brando accounts by default, including the sender, except automated experiment and run-status mail (`[RUN START]`, `[RUN DONE]`, results-ready, job END/FAIL): To `brando.science@gmail.com` only, no Cc or Bcc. Get approval for ratings text. |
| 27 | Answers | `reply-format`: One pair per prompt across all messages and tools. Keep document and mail formats. |
| 28 | Attached images or transcripts | `attachment-intake`: Preserve originals, provenance and project location. |
| 29 | “Q go” with screenshots | `question-screenshot-ingest`: Build, verify and publish the numbered question packet. |
| 30 | Conference poster | `write-poster`: Read the guides, compile and inspect. |
| 31 | Lab blog | `sail-blog-writing`: Draft in the paper repo and get coauthor approval before publishing. |
| 32 | Research thread on X | `write-tweet-thread`: Verify numbers, length, privacy and publication authority. |
| 33 | LinkedIn announcement | `write-linkedin-post`: Verify claims, credit and publication authority. |
| 34 | Browser, sign-in or form | `web-access`: Verify account, finish authorized steps and apply approval to the pending action. |
| 35 | Semantic paper edits | `paper-build`: Rebuild and commit current PDFs. Check references. |
| 36 | Handoff or reusable prompt | `worker-prompt`: Preserve schedules and separate recommendations from run facts. |
| 37 | Long or dispatched run | `expt-results`: Maintain live `results.md` and sync findings from launch. |
| 38 | SNAP connection or launch | `snap-access`: Check the official gateway before Cisco or Duo. Automatic reconnect is allowed. Respect the shared five-host cooldown and run health checks. |
| 39 | Starting, continuing or finishing experiments, or finding leftover branches or pull requests | `expt-folders`: Use numbered folders on `main`, never branches. Land leftovers, delete only after proof, keep every tag. Preserve evidence and index the work. |
| 40 | Committing slides | `slides-commit`: Verify required exports and hash manifest. |
| 41 | Necessary or requested next steps | `reply-format`: Rank next steps `[p N/10]` and act on authorized 9s and 10s. |
| 42 | Dispatch beyond short lookups | `worker-dispatch`: Name and verify sessions, isolate work, monitor and clean up. |
| 43 | Benchmark references | `qa-tiers`: Require strongest Claude and Codex acceptance for every change. |
| 44 | Long work, limits or experiment exit | `worker-recovery`: Save a dated, resumable checkpoint with verified continuation. |
| 45 | Coordinating workers | `worker-board`: Maintain one master checkpoint with owners, watches and commands. |
| 46 | Remote publication | `repo-publish-remote`: Hard Rule 2 remotely; record the commit. |
| 47 | Another agent’s progress | `verdict-evidence`: Check the task. Separate activity, schedule and results. |
| 48 | Dispatch, limits or “ac-scheduler” | `worker-recovery`: Check capacity, bound recovery and keep one writer. Use [subscription routing](skills/model-budget/references/subscription-plan-routing.md) for heavy jobs. |
| 49 | Research repo layout | `expt-folders`: Keep one LaTeX folder. Check consumers before reorganizing the four content areas. |
| 50 | Uncertain research or design | `decisive-test`: Choose a decisive test and state the criterion first. |
| 51 | Launching, resuming or supervising agents | `worker-dispatch`: Verify full access, approval bypass and first useful action. Include exact SNAP pre-approval. |
| 52 | Jobs on the board | `worker-board`: Verify fresh run evidence, process health and board entry. |
| 53 | Dates | `doc-conventions`: Use `MM-DD-YYYY` in prose. Preserve frozen formats and see 88 for folders. |
| 54 | Experiments or paper numbers | `doc-conventions`: Give full folder names and paper titles. |
| 55 | Compute jobs | `compute-launch`: Prefer remote hosts, else bounded local CPU. Verify execution. |
| 56 | New day, planning or pasted tasks | `weekly-notes`: Check weekly notes. Edit additively only on request. |
| 57 | Uncertainty or approvals | `authorized-work`: For reversible work, always proceed without asking. Check objections. Ask before irreversible or outward acts. |
| 58 | Capacity or tool failure | `worker-recovery`: Checkpoint and verify continuation on an eligible route. |
| 59 | Mac freezes or Chrome zombies | `devices`: Diagnose and repair the parent process. |
| 60 | Technical teaching | `technical-explainer-style`: Use the explainer guide. |
| 61 | Solver or agent evaluation | `eval-runs`: Freeze and complete all declared cases within budget. Retain failures. |
| 62 | Connectors, host setup or tool errors | `web-access`: Verify capability and try alternatives. Never fabricate unavailable content. Mark it unresolved. |
| 63 | WhatsApp, “text me”, “ping me” | `devices`: Muse and Mistral use WhatsApp.app only. No pairing. Verify delivery. |
| 64 | Explicit weekly update | `weekly-notes`: Save full text, evidence and links newest first. Keep sealed data private. |
| 65 | Opening files in an editor | `devices`: Open project and files together in a new Cursor window. |
| 66 | Meeting notes or Fathom link | `meeting-notes`: Preserve the verbatim transcript before summary and actions. |
| 67 | Worker or permission instructions | `worker-prompt`: State only binding limits. |
| 68 | Creating or copying Google files | `google-workspace`: Check privacy exceptions. Use “Anyone with the link” as Viewer by default, Editor for forms readers fill in. |
| 69 | Waiting for workers | `worker-dispatch`: Watch for completion, death, idle, limits and timeout. Recover failures. |
| 70 | Experiment, training, evaluation, cluster, background or long job | `mail`: Email once at launch and once at completion. |
| 71 | Session, new task, shared state or assistant request | `shared-state`: Read priorities, state and log. Check `SYNC.md` and inbox. Log once at finish. |
| 72 | Vals-paid run | `eval-runs`: Apply the cross-project gate and cost estimate before launch. |
| 73 | Desktop session pins | `claude-app-session-sync`: Pin active or waiting sessions. Preserve Projects. |
| 74 | Suggested next steps | `reply-format`: Grade each and execute authorized priorities of 9 or 10. |
| 75 | Compute blocked or queued | `compute-launch`: Check reachable alternatives and release idle hardware. |
| 76 | Experiment, scorer, parser or surprising result | `ml-research-practice`: Load it before proceeding. |
| 77 | Building, validating or deploying a judge, grader or reward model, or claiming human agreement | `llm-judge-recipe`: Load it before scoring. |
| 78 | Slurm submission | `snap-access`: Use the required mail recipient and event flags. |
| 79 | Human-readable output | `reader-clarity`: Spell-check text and verify names, including Miranda. |
| 80 | GPU allocation or mercury cleanup | `compute-launch`: Inspect both hosts, shard safely and protect active work. |
| 81 | Active work and handoffs | `repo-publish`: Hard Rule 2; keep `experiments/<name>/` on `main`, no branches or pull requests. |
| 82 | Public VeriBench | `veribench-runs`: Check the release on main and label reported numbers with its version. |
| 83 | Uncertain research, product or evaluation | `decisive-test`: Test the need and main risk first. Record the evidence. |
| 84 | Private or new VeriBench runs | `veribench-runs`: Run internal-plus-reference first, derive internal scores and lead with the former. |
| 85 | Machine learning writing or review | `scientific-terminology`: Load scientific terminology and use one term per concept. |
| 86 | Claude app or claude.ai startup, Project or account changes, missing Projects | `claude-app-session-sync`: Pin every Project, sync sessions and report counts. |
| 87 | Results, handoff or work in Brando’s name | `assistant`: State what ran. |
| 88 | Experiment lifecycle | `experiment-dates`: Use `_start_<DDMonYYYY>` and add `_end_<DDMonYYYY>` only on archive. |
| 89 | Paper appendices and supplements | `paper-build`: Check length and build both venue and preprint versions. |
| 90 | Notes, documents, decks or logs | `doc-conventions`: Date the title and body. Mark each update “As of”. |
| 91 | Math, derivations or proofs for Brando | `write-derivation-pdf`: Typeset the full derivation, verify and deliver in GitHub and Drive. |
| 92 | Research result | `expt-results`: Sync `results.md` and a dated Google Doc. Send both links. |
| 93 | Experiment numbering or completed results | `mega-tech-report`: Maintain one source per result and rebuild the technical report in the paper folder. |
| 94 | Adding, copying or moving events | `google-workspace`: Include Brando’s required guest addresses. Add others only on request. |
| 95 | Saving, receiving or looking for files for Brando | `google-workspace`: Use Agent Sync (human-readable) on Drive. Put only the link in agent-sync. Search both before reporting it missing. |
| 96 | Websites | `web-access`: Try a connector first, then the agent browser. Close personal tabs you opened. |
| 97 | Explicit high or mega QA | `mega-qa`: Run four independent top-tier reviews. |
| 98 | Training, fine-tuning or tuning against an evaluation | `ml-training-recipe`: Load it first. |
| 99 | A message held for Brando's yes | `on-behalf-messages`: Set the date it affects as its due date. Re-show it in full with `send`. The last reminder says it has not gone. Daily list. |
| 100 | An invite or send naming people | `on-behalf-messages`: Show the guest list as full addresses with sources. Every named person is listed or named missing. Change guests after sending only with his go. |

## Guidelines (best practices)

- 14 `authorized-work`: Complete authorized requests without asking twice.
- 15 `instructions-maintain`: Read only the relevant references.
- 16 `instructions-maintain`: Write all agent instructions in [pcattori style](docs/instruction-audit/README.md#write-agent-instructions). Preserve client formats and verify loading.
- 17 `reader-clarity`: Anchor file paths in prose and commands.
- 18 `secrets`: Use `ls -la` for configuration and credential directories.
- 19 `model-budget`: Choose models by relevant capability and total cost.
- 20 `on-behalf-messages`: Use it for correspondence. Send once per recipient per request. Keep only the latest draft sendable.
- 21 `secrets`: Check `~/keys/` privately before asking for credentials.
- 22 `devices`: Let the Node version manager set the path.
- 23 `mail`: Use signed-in mail or the authorized fallback. Follow Rule 26 and Guideline 20.
- 24 `paper-build`: Rebuild paper PDFs under Rule 35.
- 25 `veribench-runs`: Apply VeriBench saturation thresholds and [set names](skills/veribench-runs/references/vb-sets.md).

## Authorized sign-in and verification codes

For an authorized account task, read [Rule 34](skills/web-access/references/web.md#trigger-rule-34): verify account, session and current codes; keep credentials transient. Sign-in does not authorize unrelated transactions or messages.

## Machine Configs

Host routes: [catalog](CATALOG.md#machine-configs): [Mac](machine/mac.md), [SNAP](machine/snap.md), [Sherlock](machine/sherlock-agent-access.md), [FarmShare](machine/farmshare.md), [other agent clients](machine/agent-clis.md). Do not load unrelated hosts.

## Workflows

[Machine learning skills by task](skills/README.md#machine-learning-skills) · [Write a skill or add one every client loads](skills/README.md#write-a-skill)

The [workflow catalog](CATALOG.md#workflows) indexes procedures; [instruction maintenance](docs/instruction-audit/README.md) records size budgets and client compatibility.

## Writing

The [writing catalog](CATALOG.md#writing) routes paper, blog and announcement work. Keep each project’s or event’s artifacts together, not split by file type.

## Stanford Digital Repository (SDR)

Load [sdr-scholar-mirror](skills/sdr-scholar-mirror/SKILL.md) for public SDR uploads, revisions and missing Google Scholar links.

## Automatic jobs

Unattended Claude/Codex jobs (cron, launchd, queues, loops, tmux): load `automatic-jobs` and list each in the [manifest](automation/manifest.md).

## Abbreviations

`ac` = agents-config; `cc` = Claude Code. [Launcher/profile aliases](skills/worker-dispatch/references/launcher-aliases.md#abbreviations) are labels, not proof of account access or independent budget.

## Collaborators / Contact roster

Before addressing/assigning a person, resolve identity through [contacts](personal/contacts.md) and the [roster route](skills/collaborators/references/contact-roster.md#collaborators--contact-roster).

## SNAP

Watcher reauth, Slurm-gated access and required symlinks: load `snap-access`.
