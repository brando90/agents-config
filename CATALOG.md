# Documentation catalog

**Doc link:** <https://github.com/brando90/agents-config/blob/main/CATALOG.md>

**TLDR:** Match your task to a guide. Read [mandatory rules](INDEX_RULES.md) first.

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
| Investigate a failed operation | [Diagnosis and recovery](workflows/broad-investigation.md) · [Desktop and cloud connectors](workflows/codex-connector-tandem.md) · [Reuse a working host](workflows/verified-host-bootstrap.md) |
| Configure accounts | [Separate client profiles](workflows/multi-account-agent-clis.md) · [Subscription choice](workflows/subscription-plan-routing.md) · [Valkyrie](workflows/valkyrie.md) |
| Share state and recover sessions | [Agent sync and Drive](workflows/agent-sync.md) · [Claude profiles](skills/claude-app-session-sync/SKILL.md) · [Cross-machine proposal](workflows/cross-machine-projects.md) |
| Set up a repository | [Project instructions](workflows/repo-init.md) · [Skills every client loads](skills/README.md#share-skills-with-every-client) · [Fork and upstream](skills/fork-sync/SKILL.md) · [Research layout](workflows/research-repo-layout.md) |
| Isolate parallel work | [Worktrees](workflows/git-worktrees.md) · [Cleanup](workflows/checkout-cleanup.md) |
| Dispatch agents | [Budget, handoff and recovery](workflows/reliable-agent-dispatch.md) · [Local and remote launchers](workflows/remote-job-dispatch.md) · [Legacy wrapper](workflows/smart-job-agent-prompt.md) · [Required SNAP paths](rules/hosts.md#snap-required-symlinks-every-node) |
| Check changes | [Review tiers and acceptance](workflows/qa-correctness.md) · [Rule 97](rules/safety-and-models.md#trigger-rule-97) · [Mega QA](skills/mega-qa/SKILL.md) · [Structural checks](workflows/qa-structural.md) |
| Start or continue research | [Experiment and result requirements](workflows/expts-and-results.md) · [Folder dates](skills/experiment-dates/SKILL.md) · [Model and judge selection](workflows/model-and-agent-selection.md) |
| Design an evaluation | [Research practice](skills/ml-research-practice/SKILL.md) · [Original guide](workflows/ml-research-practice.md) · [Source material](skills/ml-research-practice/references/source-cs229/README.md) · [VeriBench sets](workflows/vb-sets.md) |
| Train a model or assess a judge | [Training recipe](skills/ml-training-recipe/SKILL.md) · [Training guide](workflows/ml-training-recipe.md) · [Judge recipe](skills/llm-judge-recipe/SKILL.md) · [Judge guide](workflows/llm-judge-recipe.md) |
| Report a result | [Statistics and uncertainty](workflows/statistics-reporting.md) · [Separate daily decks](skills/daily-research-slides/SKILL.md) · [Slide guide](workflows/daily-research-slides.md) |
| Capture “Q go” screenshots | [Question packet](skills/question-screenshot-ingest/SKILL.md) · [Original guide](workflows/question-screenshot-ingest.md) |
| Launch a paper or dataset | [Launch workflow](workflows/research-launch-stack.md) · [Launch skill](skills/research-launch-stack/SKILL.md) |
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
| Plan a paper | [Research writing](skills/ml-research-writing/SKILL.md) · [Original guide](writing/ml_research/ml_research_writing.md) · [Eight paper structures](writing/ml_research/paper-archetypes.md) |
| Name a contribution | [Paper titles](skills/paper-title-writing/SKILL.md) · [Examples](skills/paper-title-writing/references/examples.md) · [Terminology](skills/scientific-terminology/SKILL.md) · [Abstract](skills/write-abstract/SKILL.md) |
| Draft the opening | [Abstract](skills/write-abstract/SKILL.md) · [Abstract guide](writing/ml_research/write-abstract.md) · [Introduction](skills/write-intro/SKILL.md) · [Introduction guide](writing/ml_research/write-intro.md) |
| Review a paper or its terms | [Paper review](skills/review-paper/SKILL.md) · [Scientific terminology](skills/scientific-terminology/SKILL.md) |
| Prepare a talk | [Defense and conference talks](skills/phd-defense-slides/SKILL.md) · [Daily updates](skills/daily-research-slides/SKILL.md) · [Daily slide guide](workflows/daily-research-slides.md) |
| Plan a Stanford defense | [Stanford defense](skills/phd-defense-stanford/SKILL.md) · [Evidence and inference](skills/phd-defense-stanford/references/evidence-vs-inference.md) |
| Prepare five backup slides | [Backup and summary slides](skills/backup-summary-slides/SKILL.md) · [Talk style](skills/phd-defense-slides/SKILL.md) · [Daily decks](skills/daily-research-slides/SKILL.md) · [Daily workflow](workflows/daily-research-slides.md) |
| Design a poster | [Conference posters](skills/write-poster/SKILL.md) · [Original guide](writing/ml_research/write-poster.md) |
| Show a derivation | [Typeset proof or derivation](skills/write-derivation-pdf/SKILL.md) · [Delivery guide](writing/ml_research/write-derivation-pdf.md) |
| Teach a method | [Explanation style](skills/technical-explainer-style/SKILL.md) · [Original guide](writing/explanations/technical-explainer-style.md) · [Interactive lesson](skills/interactive-html-explainer/SKILL.md) · [HTML guide](writing/explanations/interactive-html-explainer.md) |
| Draft a Stanford AI Lab post | [Lab blog](skills/sail-blog-writing/SKILL.md) · [Examples](skills/sail-blog-writing/references/sail-format-and-examples.md) · [Original guide](writing/ml_research/write-sail-blog-post.md) · [Lab format](workflows/blog-posts.md) |
| Write a personal post | [Checklist](writing/blog/rules.md) · [Voice](writing/blog/blog_writing.md) · [Personal blog](skills/write-blog-post/SKILL.md) · [Original guide](writing/blog/write-blog-post.md) |
| Announce a paper | [Thread on X](skills/write-tweet-thread/SKILL.md) · [Thread guide](writing/ml_research/write-tweet-thread.md) · [Format](workflows/tweprints.md) · [LinkedIn](skills/write-linkedin-post/SKILL.md) · [Post guide](writing/ml_research/write-linkedin-post.md) |

Keep each project or event’s scripts, images, documents and publicity together
in its canonical folder, such as `events/<event-name>/`. Avoid separate top-level
folders by file type.
