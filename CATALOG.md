# Documentation catalog

**Doc link:** <https://github.com/brando90/agents-config/blob/main/CATALOG.md>

**TLDR:** Match your task to a guide. Read [mandatory rules](INDEX_RULES.md) first; every skill is in the [skills index](skills/README.md).

## Machine Configs

Choose the host you are using. Inspect current hardware with `uname -m` or `nvidia-smi`.

| Task | Read |
|---|---|
| Set up a Mac | [Mac defaults and agent board](machine/mac.md) · [Trusted apps](machine/macos-ai-apps/ai_agent_automatable_setup_codex_clauded.md) · [Manual permissions](machine/macos-ai-apps/manual_macos_permissions_checklist_ai_apps.md) |
| Diagnose a hot Mac or prevent sleep | [Chrome processes](machine/macos-chrome-zombie-leak.md) · [Closed lid](machine/mac-never-sleep-lid.md) |
| Use agent clients | [Install and sign in](machine/agent-clis.md) · [Mac setup record](archive/machine-proofs/mac-pi-herdr-10-22-2026.md) · [Pi and Herdr](skills/pi-local-herdr/SKILL.md) |
| Use connected services | [Eight Sleep](plugins/eight-sleep/README.md) · [Toggl Track](machine/toggl.md) |
| Connect to the Stanford Network Analysis Project (SNAP) | [Access and recovery](machine/snap.md) · [Nodes](machine/snap-nodes.md) · [First setup](machine/snap-init.md) |
| Choose a SNAP host | [ampere1](machine/ampere1.md) · [mercury1](machine/mercury1.md) · [mercury2](machine/mercury2.md) · [skampere1](machine/skampere1.md) · [skampere2](machine/skampere2.md) |
| Run a local open-weight model on SNAP | [Pi setup](machine/pi-local-agent.md) |
| Use another Stanford cluster | [Sherlock](machine/sherlock.md) · [Sherlock agent access](machine/sherlock-agent-access.md) · [FarmShare](machine/farmshare.md) · [Marlowe](machine/marlowe.md) |

## Workflows

| Task | Read |
|---|---|
| Investigate a failed operation | [Diagnosis and recovery](skills/broad-investigation/references/broad-investigation.md) · [Desktop and cloud connectors](skills/connector-tandem/references/codex-connector-tandem.md) · [Reuse a working host](skills/verified-host-bootstrap/references/verified-host-bootstrap.md) |
| Configure accounts | [Separate client profiles](skills/cli-accounts/references/multi-account-agent-clis.md) · [Subscription choice](skills/model-budget/references/subscription-plan-routing.md) · [Valkyrie](skills/valkyrie/references/valkyrie.md) |
| Share state and recover sessions | [Agent sync and Drive](skills/shared-state/references/agent-sync-workflow.md) · [Claude profiles](skills/claude-app-session-sync/SKILL.md) · [Cross-machine proposal](skills/cross-machine-projects/references/cross-machine-projects.md) |
| Handle a payment, bill, fine, citation, refund or time-sensitive personal request | [Never drop payments or time-sensitive requests](skills/time-sensitive-requests/SKILL.md) |
| Set up a repository | [Project instructions](skills/repo-init/references/repo-init.md) · [Skills every client loads](skills/README.md#share-skills-with-every-client) · [Fork and upstream](skills/fork-sync/SKILL.md) · [Research layout](skills/expt-folders/references/research-repo-layout.md) |
| Isolate parallel work | [Worktrees](skills/repo-worktrees/references/git-worktrees.md) · [Cleanup](skills/repo-leftovers/references/checkout-cleanup.md) |
| Dispatch agents | [Budget, handoff and recovery](skills/worker-dispatch/references/reliable-agent-dispatch.md) · [Local and remote launchers](skills/snap-access/references/remote-job-dispatch.md) · [Legacy wrapper](workflows/smart-job-agent-prompt.md) · [Required SNAP paths](skills/snap-access/references/snap.md#snap-required-symlinks-every-node) |
| Check changes | [Review tiers and acceptance](skills/qa-tiers/references/qa-correctness.md) · [Rule 97](skills/mega-qa/references/four-reviewer-gate.md#trigger-rule-97) · [Mega QA](skills/mega-qa/SKILL.md) · [Structural checks](skills/qa-tiers/references/qa-structural.md) |
| Start or continue research | [Experiment and result requirements](skills/expt-results/references/expts-and-results.md) · [Folder dates](skills/experiment-dates/SKILL.md) · [Model and judge selection](skills/model-budget/references/model-and-agent-selection.md) |
| Design an evaluation | [Research practice](skills/ml-research-practice/SKILL.md) · [Source material](skills/ml-research-practice/references/source-cs229/README.md) · [VeriBench sets](skills/veribench-runs/references/vb-sets.md) |
| Train a model or assess a judge | [Training recipe](skills/ml-training-recipe/SKILL.md) · [Judge recipe](skills/llm-judge-recipe/SKILL.md) |
| Report a result | [Statistics and uncertainty](skills/verdict-evidence/references/statistics-reporting.md) · [Separate daily decks](skills/daily-research-slides/SKILL.md) |
| Capture “Q go” screenshots | [Question packet](skills/question-screenshot-ingest/SKILL.md) |
| Launch a paper or dataset | [Launch workflow](skills/research-launch-stack/references/research-launch-stack.md) · [Launch skill](skills/research-launch-stack/SKILL.md) |
| Publish or revise an SDR deposit, or fix its Scholar link | [SDR Google Scholar mirror](skills/sdr-scholar-mirror/SKILL.md) |
| Find music | [Jazz play-alongs](archive/non-agent/jazz-playalongs/README.md) |

**Before dispatch**, verify `~/dfs` on every SNAP node and follow Rule 48.
Use direct jobs for remote work. For local sessions use `scripts/deploy_cc.sh`.
For job status, inspect both the watcher queue and detached processes on the
source and peer nodes, including tmux, nohup and graphics processor jobs.
When changing smart mode, edit the [legacy prompt](workflows/smart-job-agent-prompt.md) first and propagate it.

## Writing

| Task | Read |
|---|---|
| Write for Brando | [Evidence, voice and handoffs](skills/assistant/SKILL.md) |
| Plan a paper | [Research writing](skills/ml-research-writing/SKILL.md) · [Eight paper structures](skills/ml-research-writing/references/paper-archetypes.md) |
| Name a contribution | [Paper titles](skills/paper-title-writing/SKILL.md) · [Examples](skills/paper-title-writing/references/examples.md) · [Terminology](skills/scientific-terminology/SKILL.md) · [Abstract](skills/write-abstract/SKILL.md) |
| Draft the opening | [Abstract](skills/write-abstract/SKILL.md) · [Introduction](skills/write-intro/SKILL.md) |
| Review a paper or its terms | [Paper review](skills/review-paper/SKILL.md) · [Scientific terminology](skills/scientific-terminology/SKILL.md) |
| Prepare a talk | [Defense and conference talks](skills/phd-defense-slides/SKILL.md) · [Daily updates](skills/daily-research-slides/SKILL.md) |
| Plan a Stanford defense | [Stanford defense](skills/phd-defense-stanford/SKILL.md) · [Evidence and inference](skills/phd-defense-stanford/references/evidence-vs-inference.md) |
| Prepare five backup slides | [Backup and summary slides](skills/backup-summary-slides/SKILL.md) · [Talk style](skills/phd-defense-slides/SKILL.md) · [Daily decks](skills/daily-research-slides/SKILL.md) |
| Design a poster | [Conference posters](skills/write-poster/SKILL.md) |
| Show a derivation | [Typeset proof or derivation](skills/write-derivation-pdf/SKILL.md) |
| Teach a method | [Explanation style](skills/technical-explainer-style/SKILL.md) · [Interactive lesson](skills/interactive-html-explainer/SKILL.md) |
| Draft a Stanford AI Lab post | [Lab blog](skills/sail-blog-writing/SKILL.md) · [Examples](skills/sail-blog-writing/references/sail-format-and-examples.md) · [Lab format](skills/sail-blog-writing/references/blog-posts.md) |
| Write a personal post | [Checklist](skills/write-blog-post/references/blog-rules.md) · [Voice](skills/write-blog-post/references/blog-voice.md) · [Personal blog](skills/write-blog-post/SKILL.md) |
| Announce a paper | [Thread on X](skills/write-tweet-thread/SKILL.md) · [Format](skills/write-tweet-thread/references/tweprints.md) · [LinkedIn](skills/write-linkedin-post/SKILL.md) |

Keep each project or event’s scripts, images, documents and publicity together
in its canonical folder, such as `events/<event-name>/`. Avoid separate top-level
folders by file type.
