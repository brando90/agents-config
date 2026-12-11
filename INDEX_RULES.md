# INDEX_RULES.md — Global Rules & Doc Routing

**Doc link:** <https://github.com/brando90/agents-config/blob/main/INDEX_RULES.md>

**TLDR:** Read the hard rules and every matching route before acting.

## How to load these rules

1. Run `git -C ~/agents-config pull --ff-only` at session start, before
   new substantive tasks and after an hour. Preserve local work. Offline, use
   the local copy. If missing, read the [raw index](https://raw.githubusercontent.com/brando90/agents-config/main/INDEX_RULES.md).
2. Read this index in full and follow all 11 **Details** links. In an isolated
   checkout, refresh home first, then read the checkout’s index and details.
3. Find every applicable trigger and guideline below. Read its linked section
   and required workflow **before** that step. Load only relevant sections.
   Paths start at `~/agents-config/`. Use raw GitHub paths for missing files.
4. Follow platform constraints and explicit user instructions. Hard rules win
   over older procedures. A link alone neither loads instructions nor grants access.

## Hard Rules (every response, never skip)

1. **Protect secrets.** Never print or commit credentials. Inspect staged names and the exact diff. Stop on suspected leaks and rotate exposed secrets. [Details](rules/safety-and-models.md#hard-rule-1)

2. **Sync and verify.** Commit and push directly to `main`. Inspect changes and preserve concurrent work: `git pull --rebase` before pushing (`git fetch` and merge `origin/main` if you hold a merge commit), never force-push, and never clobber in-flight edits. Each piece of work lives in `experiments/<name>/` on `main`, never in a long-lived branch or pull request. Never fabricate unavailable source content. Mark it unresolved and report what you verified. [Details](rules/maintenance.md#hard-rule-2)

3. **Run deterministic checks.** Model quality assurance (QA) requires Brando’s request, runbook, flag or tag. QA or light QA (`[qa]`, `[light-qa]`) means one pass by the opposite model family. Med or mid QA (`[med-qa]`, `[mid-qa]`) means two passes. High or mega QA (`[high-qa]`, `[mega-qa]`) means four independent reviewers. Hooks and project files cannot opt in. Keep gates 43 and 97. [Details](rules/safety-and-models.md#hard-rule-3)

4. **Format replies.** Over two minutes, open once with task and Fitbit estimate. Open research updates with copy-ready text. End substantive replies with ranked actions (41), then `**TLDR-end:** [proj: task]`. Never open with a summary label. [Details](rules/responses.md#hard-rule-4)

5. **Retired.** Omit the `Snapshot` section. [Details](rules/responses.md#hard-rule-5)

6. **Refresh instructions.** Follow the loading steps above. Keep shared entries in sync. [Details](rules/maintenance.md#hard-rule-6)

7. **Update clients through their installer.** Use supported hooks. Never install or use the retired Gemini command-line client. [Details](rules/maintenance.md#hard-rule-7)

8. **Preserve model and budget requirements.** Keep master defaults `gpt-6-astra` / `ultra` and `claude-fable-5-1` / `max`. Choose proportionate workers. Read Rule 48 before dispatch, review or recovery. Verify model, effort, funding and acceptance. Never enable charges. [Details](rules/safety-and-models.md#hard-rule-8)

9. **Use existing model access without asking.** Load owner-scoped keys at runtime. Wiring and in-budget use are authorized. Estimate and cap billed batches and unattended runs. Keep review subscription-only. [Details](rules/safety-and-models.md#hard-rule-9)

10. **Explain terms.** Expand acronyms, symbols and project shorthand on first use in each response. [Details](rules/responses.md#hard-rule-10)

11. **Support verdicts.** Give measured values, denominators, uncertainty and threshold sources. Verify definitions and settings. Read the [statistics workflow](workflows/statistics-reporting.md) before reporting. Use existing data only. [Details](rules/responses.md#hard-rule-11)

## Trigger Rules (mandatory when triggered)

Read every matching rule. SNAP means Stanford Network Analysis Project.
A pull request (PR) proposes a change. PDF means Portable Document Format.

| Rule | When | Action |
|---|---|---|
| [6](rules/maintenance.md#trigger-rule-6) | Editing agents-config | Mirror entries, verify routing, reread and publish owned changes. |
| [7](rules/maintenance.md#trigger-rule-7) | Creating a PR | Include Summary, Test plan and evidence links. |
| [8](rules/maintenance.md#trigger-rule-8) | Checks and requested reviews pass | Commit and push. Stop on failed review or critical findings. |
| [9](rules/research.md#trigger-rule-9) | Launching graphics processing unit (GPU) work | Estimate, allocate with approval, verify and clean up. |
| [10](rules/safety-and-models.md#trigger-rule-10) | Super, extra careful, deep, final, pre-arXiv or pre-submission QA | Follow the three-stage chain. See 97 for mega QA. |
| [11](rules/maintenance.md#trigger-rule-11) | Reviewed ultimate-utils change on master | Bump, build and publish. |
| [12](rules/workers.md#trigger-rule-12) | New session, background work or monitor | Inspect workers. Remove only confirmed idle processes over 24 hours old. |
| [13](rules/writing.md#trigger-rule-13) | Paper work or validity questions | Read the research writing guide and preserve the evidence. |
| [14](rules/services.md#trigger-rule-14) | New verified results from any agent, any duration | Notify Brando in chat and by email once. Verify delivery. |
| [15](rules/responses.md#trigger-rule-15) | Substantive questions | Answer in chat. Email only on request. |
| [16](rules/responses.md#trigger-rule-16) | Documents or saved knowledge | Use headers, sync findings and keep daily audience decks separate. |
| [17](rules/maintenance.md#trigger-rule-17) | Authorized work | Complete and verify the full task. |
| [18](rules/maintenance.md#trigger-rule-18) | Appendix, results or polish branch | Check scope before landing. Preserve claim approvals. |
| [19](rules/maintenance.md#trigger-rule-19) | Temporary checkouts, branches or home files | Preserve unique work, remove completed copies and audit leftovers. |
| [20](rules/research.md#trigger-rule-20) | Lean proofs or type checks | Compile with the pinned toolchain. |
| [21](rules/writing.md#trigger-rule-21) | Paper introduction | Read the introduction and research writing guides. |
| [22](rules/writing.md#trigger-rule-22) | Paper abstract | Read both guides and preserve structural comments. |
| [23](rules/responses.md#trigger-rule-23) | Reader-facing writing | Remove internal course and lab shorthand. |
| [24](rules/responses.md#trigger-rule-24) | Readers outside the field | Explain ambiguous terms first. |
| [25](rules/writing.md#trigger-rule-25) | Personal blog | Use the personal writing guides and examples. |
| [26](rules/services.md#trigger-rule-26) | Email | Identify writer and sender in Brando-only mail. Use the message skill for others. BCC science only by default. Visible CC only on request. Get approval for ratings text. |
| [27](rules/responses.md#trigger-rule-27) | Answers | Open chat without a summary label. Use the required label in explainer documents and Rule 70 completion mail. |
| [28](rules/research.md#trigger-rule-28) | Attached images or transcripts | Preserve originals, provenance and project location. |
| [29](rules/writing.md#trigger-rule-29) | “Q go” with screenshots | Build, verify and publish the numbered question packet. |
| [30](rules/writing.md#trigger-rule-30) | Conference poster | Read the guides, compile and inspect. |
| [31](rules/writing.md#trigger-rule-31) | Lab blog | Draft in the paper repo and get coauthor approval before publishing. |
| [32](rules/writing.md#trigger-rule-32) | Research thread on X | Verify numbers, length, privacy and publication authority. |
| [33](rules/writing.md#trigger-rule-33) | LinkedIn announcement | Verify claims, credit and publication authority. |
| [34](rules/services.md#trigger-rule-34) | Browser, sign-in or form | Verify account, finish authorized steps and apply approval to the pending action. |
| [35](rules/writing.md#trigger-rule-35) | Semantic paper edits | Rebuild and commit current PDFs. Check references. |
| [36](rules/workers.md#trigger-rule-36) | Handoff or reusable prompt | Preserve schedules and separate recommendations from run facts. |
| [37](rules/research.md#trigger-rule-37) | Long or dispatched run | Maintain live `results.md` and sync findings from launch. |
| [38](rules/hosts.md#trigger-rule-38) | SNAP connection or launch | Check the official gateway before Cisco or Duo. Automatic reconnect is allowed. Respect the shared five-host cooldown and run health checks. |
| [39](rules/research.md#trigger-rule-39) | Starting, continuing or finishing experiments, or finding leftover branches or pull requests | Use numbered folders on `main`, never branches. Land leftovers, delete only after proof, keep every tag. Preserve evidence and index the work. |
| [40](rules/writing.md#trigger-rule-40) | Committing slides | Verify required exports and hash manifest. |
| [41](rules/responses.md#trigger-rule-41) | Substantive replies | Rank next steps `[p N/10]` and act on authorized 9s and 10s. |
| [42](rules/workers.md#trigger-rule-42) | Dispatch beyond short lookups | Name and verify sessions, isolate work, monitor and clean up. |
| [43](rules/safety-and-models.md#trigger-rule-43) | Benchmark references | Require strongest Claude and Codex acceptance for every change. |
| [44](rules/workers.md#trigger-rule-44) | Long work, limits or experiment exit | Save a dated, resumable checkpoint with verified continuation. |
| [45](rules/workers.md#trigger-rule-45) | Coordinating workers | Maintain one master checkpoint with owners, watches and commands. |
| [46](rules/hosts.md#trigger-rule-46) | Remote publication | Push the verified commit directly to `main`, record it and sync. |
| [47](rules/services.md#trigger-rule-47) | Another agent’s progress | Check the task. Separate activity, schedule and results. |
| [48](rules/workers.md#trigger-rule-48) | Dispatch, limits or “ac-scheduler” | Check capacity, bound recovery and keep one writer. Use [subscription routing](workflows/subscription-plan-routing.md) for heavy jobs. |
| [49](rules/research.md#trigger-rule-49) | Research repo layout | Keep one LaTeX folder. Check consumers before reorganizing the four content areas. |
| [50](rules/research.md#trigger-rule-50) | Uncertain research or design | Choose a decisive test and state the criterion first. |
| [51](rules/hosts.md#trigger-rule-51) | Launching, resuming or supervising agents | Verify full access, approval bypass and first useful action. Include exact SNAP pre-approval. |
| [52](rules/workers.md#trigger-rule-52) | Jobs on the board | Verify fresh run evidence, process health and board entry. |
| [53](rules/responses.md#trigger-rule-53) | Dates | Use `MM-DD-YYYY` in prose. Preserve frozen formats and see 88 for folders. |
| [54](rules/responses.md#trigger-rule-54) | Experiments or paper numbers | Give full folder names and paper titles. |
| [55](rules/hosts.md#trigger-rule-55) | Compute jobs | Prefer remote hosts. Bounded local CPU fallback needs no approval. Verify execution. |
| [56](rules/services.md#trigger-rule-56) | New day, planning or pasted tasks | Check weekly notes. Edit additively only on request. |
| [57](rules/workers.md#trigger-rule-57) | Uncertainty or approvals | Always proceed without asking. Pick the recommended option, record it and add no gates. |
| [58](rules/workers.md#trigger-rule-58) | Capacity or tool failure | Checkpoint and verify continuation on an eligible route. |
| [59](rules/services.md#trigger-rule-59) | Mac freezes or Chrome zombies | Diagnose and repair the parent process. |
| [60](rules/writing.md#trigger-rule-60) | Technical teaching | Use the explainer guide. |
| [61](rules/research.md#trigger-rule-61) | Solver or agent evaluation | Freeze and complete all declared cases within budget. Retain failures. |
| [62](rules/services.md#trigger-rule-62) | Connectors, host setup or tool errors | Verify capability and try alternatives. Never fabricate unavailable content. Mark it unresolved. |
| [63](rules/services.md#trigger-rule-63) | “Text me”, “ping me” or phone delivery | Use WhatsApp self-chat and verify delivery. |
| [64](rules/research.md#trigger-rule-64) | Explicit weekly update | Save full text, evidence and links newest first. Keep sealed data private. |
| [65](rules/services.md#trigger-rule-65) | Opening files in an editor | Open project and files together in a new Cursor window. |
| [66](rules/services.md#trigger-rule-66) | Meeting notes or Fathom link | Preserve the verbatim transcript before summary and actions. |
| [67](rules/workers.md#trigger-rule-67) | Worker or permission instructions | State only binding limits. |
| [68](rules/services.md#trigger-rule-68) | Creating or copying Google files | Check privacy exceptions. Use “Anyone with the link” as Viewer by default, Editor for forms readers fill in. |
| [69](rules/workers.md#trigger-rule-69) | Waiting for workers | Watch for completion, death, idle, limits and timeout. Recover failures. |
| [70](rules/services.md#trigger-rule-70) | Experiment, training, evaluation, cluster, background or long job | Email once at launch and once at completion. |
| [71](rules/services.md#trigger-rule-71) | Session, new task, shared state or assistant request | Read priorities, state and log. Check `SYNC.md` and inbox. Log once at finish. |
| [72](rules/services.md#trigger-rule-72) | Vals-paid run | Apply the cross-project gate and cost estimate before launch. |
| [73](rules/workers.md#trigger-rule-73) | Desktop session pins | Pin active or waiting sessions. Preserve Projects. |
| [74](rules/workers.md#trigger-rule-74) | Suggested next steps | Grade each and execute authorized priorities of 9 or 10. |
| [75](rules/workers.md#trigger-rule-75) | Compute blocked or queued | Check reachable alternatives and release idle hardware. |
| [76](rules/research.md#trigger-rule-76) | Experiment, scorer, parser or surprising result | Read the [research practice guide](workflows/ml-research-practice.md) before proceeding. |
| [77](rules/research.md#trigger-rule-77) | Building, selecting, validating or deploying a judge, grader or reward model, or claiming it agrees with humans | Read the [judge recipe](workflows/llm-judge-recipe.md) before scoring. |
| [78](rules/hosts.md#trigger-rule-78) | Slurm submission | Use the required mail recipient and event flags. |
| [79](rules/responses.md#trigger-rule-79) | Human-readable output | Spell-check text and verify names, including Miranda. |
| [80](rules/hosts.md#trigger-rule-80) | GPU allocation or mercury cleanup | Inspect both hosts, shard safely and protect active work. |
| [81](rules/maintenance.md#trigger-rule-81) | Verified work | Push directly to `main` after `git pull --rebase` (a merge commit: `git fetch` and merge `origin/main`). Use `experiments/<name>/`, not a long-lived branch or pull request. |
| [82](rules/research.md#trigger-rule-82) | Public VeriBench | Check the release on main and label reported numbers with its version. |
| [83](rules/research.md#trigger-rule-83) | Uncertain research, product or evaluation | Test the need and main risk first. Record the evidence. |
| [84](rules/research.md#trigger-rule-84) | Private or new VeriBench runs | Run internal-plus-reference first, derive internal scores and lead with the former. |
| [85](rules/writing.md#trigger-rule-85) | Machine learning writing or review | Load scientific terminology and use one term per concept. |
| [86](rules/workers.md#trigger-rule-86) | Claude app or claude.ai startup, Project or account changes, missing Projects | Pin every Project, sync sessions and report counts. |
| [87](rules/responses.md#trigger-rule-87) | Results, handoff or work in Brando’s name | Load the assistant skill and state what ran. |
| [88](rules/research.md#trigger-rule-88) | Experiment lifecycle | Use `_start_<DDMonYYYY>` and add `_end_<DDMonYYYY>` only on archive. |
| [89](rules/writing.md#trigger-rule-89) | Paper appendices and supplements | Check length and build both venue and preprint versions. |
| [90](rules/responses.md#trigger-rule-90) | Notes, documents, decks or logs | Date the title and body. Mark each update “As of”. |
| [91](rules/writing.md#trigger-rule-91) | Math, derivations or proofs for Brando | Typeset the full derivation, verify and deliver in GitHub and Drive. |
| [92](rules/research.md#trigger-rule-92) | Research result | Sync `results.md` and a dated Google Doc. Send both links. |
| [93](rules/research.md#trigger-rule-93) | Experiment numbering or completed results | Maintain one source per result and rebuild the technical report in the paper folder. |
| [94](rules/services.md#trigger-rule-94) | Adding, copying or moving events | Include Brando’s required guest addresses. Add others only on request. |
| [95](rules/services.md#trigger-rule-95) | Saving, receiving or looking for files for Brando | Use Agent Sync (human-readable) on Drive. Put only the link in agent-sync. Search both before reporting it missing. |
| [96](rules/services.md#trigger-rule-96) | Websites | Try a connector first, then the agent browser. Close personal tabs you opened. |
| [97](rules/safety-and-models.md#trigger-rule-97) | High or mega QA or non-trivial merge, research result or paper claim | Run four independent top-tier reviews. |
| [98](rules/research.md#trigger-rule-98) | Training, fine-tuning or tuning against an evaluation | Read the [training recipe](workflows/ml-training-recipe.md) first. |

## Guidelines (best practices)

- [14](rules/maintenance.md#guideline-rule-14) Complete authorized requests without asking twice.
- [15](rules/maintenance.md#guideline-rule-15) Read only the relevant references.
- [16](rules/maintenance.md#guideline-rule-16) Write all agent instructions in [pcattori style](docs/instruction-audit/README.md#write-agent-instructions). Preserve client formats and verify loading.
- [17](rules/responses.md#guideline-rule-17) Anchor file paths in prose and commands.
- [18](rules/maintenance.md#guideline-rule-18) Use `ls -la` for configuration and credential directories.
- [19](rules/research.md#guideline-rule-19) Choose models by relevant capability and total cost.
- [20](rules/responses.md#guideline-rule-20) Use [on-behalf-messages](skills/on-behalf-messages/SKILL.md) for correspondence. Send once per recipient per request. Keep only the latest draft sendable.
- [21](rules/maintenance.md#guideline-rule-21) Check `~/keys/` privately before asking for credentials.
- [22](rules/maintenance.md#guideline-rule-22) Let the Node version manager set the path.
- [23](rules/maintenance.md#guideline-rule-23) Use signed-in mail or the authorized fallback. Follow Rule 26 and Guideline 20.
- [24](rules/maintenance.md#guideline-rule-24) Rebuild paper PDFs under Rule 35.
- [25](rules/research.md#guideline-rule-25) Apply VeriBench saturation thresholds and [set names](workflows/vb-sets.md).

## Authorized sign-in and verification codes

For an authorized account task, read [Rule 34](rules/services.md#trigger-rule-34): verify account, existing session or matching saved login and current challenge codes; keep credentials transient. Sign-in does not authorize unrelated transactions or messages.

## Machine Configs

Host routes: [catalog](CATALOG.md#machine-configs): [Mac](machine/mac.md), [SNAP](machine/snap.md), [Sherlock](machine/sherlock-agent-access.md), [FarmShare](machine/farmshare.md), [other agent clients](machine/agent-clis.md). Do not load unrelated hosts.

## Workflows

[Machine learning skills by task](skills/README.md#machine-learning-skills) · [Write a skill or add one every client loads](skills/README.md#write-a-skill)

Use matching trigger links first. The [workflow catalog](CATALOG.md#workflows) indexes detailed procedures; [instruction maintenance](docs/instruction-audit/README.md) records the size budgets and client compatibility.

## Writing

The [writing catalog](CATALOG.md#writing) routes paper, blog and announcement work. Colocate all artifacts for a project/event; do not split them into top-level directories by file type.

## Automatic jobs

Unattended Claude/Codex jobs (cron, launchd, queues, loops, tmux): follow [automation rules](rules/automation.md) and list each in the [manifest](automation/manifest.md).

## Abbreviations

`ac` = agents-config; `cc` = Claude Code. [Launcher/profile aliases](rules/services.md#abbreviations) are labels, not proof of account access or independent budget.

## Collaborators / Contact roster

Before addressing/assigning a person, resolve identity through [contacts](personal/contacts.md) and the [roster route](rules/services.md#collaborators--contact-roster).

## SNAP watcher reauth & reboot persistence (2026-04)

[Watcher reference](rules/hosts.md#snap-watcher-reauth--reboot-persistence-2026-04).

## ⚠ SNAP Slurm-gated access (audited 2026-09-03)

[Allocation and access reference](rules/hosts.md#-snap-slurm-gated-access-audited-2026-09-03).

## SNAP Required Symlinks (every node)

[Required paths and verification](rules/hosts.md#snap-required-symlinks-every-node).
