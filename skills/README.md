# Skills index

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/README.md>

**TLDR:** Every skill is a folder with a `SKILL.md`, and all of them live in this one folder. `config/pi/skills` is a link to it, so the Pi installer and the auto-sync service link every skill here into `~/.codex/skills`, `~/.claude/skills`, `~/.agents/skills` and `~/.gemini/config/skills`. A project skill lives in its repository's `.claude/skills/` with a link in `.agents/skills/`, so [every client loads it](#share-skills-with-every-client).

## Machine learning skills

Pick every row that applies. Read the linked skill before the corresponding step.
If your client does not list a skill, open its `SKILL.md` under `~/agents-config/skills/` directly.

| What are you doing? | Skills to read | Shared rules |
|---|---|---|
| Design an experiment, check a scorer or explain a surprising result | [Research practice](ml-research-practice/SKILL.md) · [Lecture sources](ml-research-practice/references/source-cs229/README.md) | [76](../rules/research.md#trigger-rule-76) |
| Train, fine-tune or tune against an evaluation | [Training recipe](ml-training-recipe/SKILL.md) · [Optional diagnostics](ml-training-recipe/references/checklist.md) | [98](../rules/research.md#trigger-rule-98) |
| Build or validate a large language model judge or reward model | [Judge recipe](llm-judge-recipe/SKILL.md) | [77](../rules/research.md#trigger-rule-77) |
| Write a paper or report | [Research writing](ml-research-writing/SKILL.md) · [Scientific terminology](scientific-terminology/SKILL.md) | [13](../rules/writing.md#trigger-rule-13), [85](../rules/writing.md#trigger-rule-85) |
| Review a paper | [Paper review](review-paper/SKILL.md) | [13](../rules/writing.md#trigger-rule-13) |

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
4. Update any paired writing or workflow guide with the same text. Rebase its
   relative links. Run `python3 scripts/check_instruction_docs.py` from the root.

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

## Skills

| Skill | What it does |
|---|---|
| [`assistant`](assistant/SKILL.md) | How Brando works: label what ran (Lean-checked or reading, DT or no DT, harness, model), suggest model + effort + harness, short results-first replies, no branches. Loaded by Trigger Rule 87; reviewed every Monday. |
| [`atlas`](atlas/SKILL.md) | macOS AppleScript control of the ChatGPT Atlas desktop app (tabs, bookmarks, history). |
| [`backup-summary-slides`](backup-summary-slides/SKILL.md) | Five-slide backup or standalone summary: takeaways, three backing results, and related work versus novelty; preserves the live deck and shares defense-style verification and synchronized delivery. |
| [`claude-app-session-sync`](claude-app-session-sync/SKILL.md) | Keep every Claude profile on the machine (any account, no hardcoded names) on the same agents-config (CLAUDE.md, skills, hooks) and list all their sessions in the Claude desktop app. |
| [`daily-research-slides`](daily-research-slides/SKILL.md) | Keep the Vals and Sanmi daily research decks separate and current. |
| [`experiment-dates`](experiment-dates/SKILL.md) | Apply, advance or backfill `_start_<DDMonYYYY>` and `_end_<DDMonYYYY>` lifecycle suffixes on experiment folders safely without breaking freeze hashes or cross-repo links. Loaded by Trigger Rule 88. |
| [`fork-sync`](fork-sync/SKILL.md) | Onboard and keep Brando's working forks in sync with read-only `upstream` (`no_push`), enforce pre-prompt experiment non-interference checks, preserve `README.md` order, and stamp `AGENTS.md` / `CLAUDE.md` + `.cursor/rules/*.mdc`. |
| [`interactive-html-explainer`](interactive-html-explainer/SKILL.md) | Build a one-page lesson with a diagram, equations and an interactive chart. |
| [`llm-judge-recipe`](llm-judge-recipe/SKILL.md) | Validate a model judge against human ratings and check for bias. |
| [`mega-qa`](mega-qa/SKILL.md) | High or mega QA (mega² QA): four independent frontier reviewers at top reasoning, each on a clean worktree of one commit, no GitHub writes. Loaded by Trigger Rule 97. Before a non-trivial merge, result, or paper claim, and when Brando says high QA or mega QA (12-07-2026). |
| [`mega-tech-report`](mega-tech-report/SKILL.md) | One `.tex` per research result in the paper folder's `mega_tech_report/`, built into one chronological `mega_tech_report.pdf` (Rule 93); script, preamble and result template. |
| [`ml-research-practice`](ml-research-practice/SKILL.md) | Predict metric values, trace one example and explain unexpected results. |
| [`ml-research-writing`](ml-research-writing/SKILL.md) | Match manuscript claims to evidence and apply the research writing conventions. |
| [`ml-training-recipe`](ml-training-recipe/SKILL.md) | Check the data, loss, scoring and training loop before tuning. Includes a no-update test for pretrained models. See Rule 98. |
| [`on-behalf-messages`](on-behalf-messages/SKILL.md) | Draft, revise or send a message as Brando. |
| [`paper-title-writing`](paper-title-writing/SKILL.md) | Falsifiable, single-clause, direct-active Machine Learning (ML) and Artificial Intelligence (AI) paper titles (`7–11` words, no-colon default, shock-vs.-nitpick calibration, caveated scope check, and progressive-disclosure case study). |
| [`phd-defense-slides`](phd-defense-slides/SKILL.md) | Doctoral-defense-style research talks: four-part narrative, Stanford template, three-slide batches, source and visual verification, Google Slides and synchronized repository artifacts. |
| [`phd-defense-stanford`](phd-defense-stanford/SKILL.md) | Stanford computer science doctoral defenses across papers. Includes a recurring contribution map, two restricted references and [slides 5 and 6 on evidence versus inference](phd-defense-stanford/references/evidence-vs-inference.md). |
| [`pi-local-herdr`](pi-local-herdr/SKILL.md) | Local Pi (Gemini and Ollama) and Herdr machine profiles. |
| [`proof-lean-numeric`](proof-lean-numeric/SKILL.md) | Prove a claim with a Lean build (exact file, axioms checked, no `sorry`) or a numerical run with invalid-result rules; label Lean-checked, numerically checked or reading only. Adapted from Pedro Cattori's `pr-proof` (12-07-2026). |
| [`question-screenshot-ingest`](question-screenshot-ingest/SKILL.md) | Turn a “Q go” screenshot into a numbered research question packet. |
| [`research-launch-stack`](research-launch-stack/SKILL.md) | Kesh-style paper launch bundle: project page, tweprint, blog draft, links, asset manifest. |
| [`review-paper`](review-paper/SKILL.md) | Paper review in Brando's words (moved here from `writing/ml_research/`). |
| [`sail-blog-writing`](sail-blog-writing/SKILL.md) | Stanford AI Lab (SAIL) blog skill: full explainers, teaser posts, roundup blurbs, editor pitch & co-author review flow. |
| [`sbsbz-cardinal-print-flyers`](sbsbz-cardinal-print-flyers/SKILL.md) | Stanford Bachata flyer printing. |
| [`sbsbz-financial-officer`](sbsbz-financial-officer/SKILL.md) | Stanford Bachata financial-officer duties and invoice checks. |
| [`scientific-terminology`](scientific-terminology/SKILL.md) | One term per concept in ML research writing; define once, reuse exactly, no stylistic synonyms. Loaded by Trigger Rule 85. |
| [`skill-write`](skill-write/SKILL.md) | Pedro Cattori’s guide to naming, describing and laying out a skill, with a link checker. Vendored, see below. |
| [`technical-explainer-style`](technical-explainer-style/SKILL.md) | Teach a method through claim sentences, definitions and examples. |
| [`write-abstract`](write-abstract/SKILL.md) | Turn a title and rough ideas into a one-paragraph abstract with alternate openings. |
| [`write-blog-post`](write-blog-post/SKILL.md) | Draft or revise a post in Brando’s personal voice. |
| [`write-derivation-pdf`](write-derivation-pdf/SKILL.md) | Typeset and verify a derivation with assumptions and limits. |
| [`write-for-humans`](write-for-humans/SKILL.md) | Pedro Cattori’s rules for Markdown a person can scan: overview first, bold starters, link instead of copying. Vendored, see below. |
| [`write-intro`](write-intro/SKILL.md) | Expand an abstract into an introduction with support for each claim. |
| [`write-linkedin-post`](write-linkedin-post/SKILL.md) | Draft a LinkedIn paper announcement with checked results and credits. |
| [`write-poster`](write-poster/SKILL.md) | Build and proof two conference poster layouts from a paper. |
| [`write-tweet-thread`](write-tweet-thread/SKILL.md) | Draft a numbered research thread and check each post’s length. |

Personal skills with private content go in the Git-ignored `config/pi/private-skills/` and are never committed.

**Vendored skills.** `skill-write` and `write-for-humans` are copied unchanged from
[pcattori/skills at `b8d862b`](https://github.com/pcattori/skills/tree/b8d862b7719f998380b486c75f0b68c4b90ff738/skills)
(12-07-2026), under the MIT License. Each folder keeps Pedro Cattori’s `LICENSE`.
To update them, copy both folders from a newer commit, change the hash here and
edit nothing but paths.

The old Pi copy of `pi-local-herdr` is kept in [`archive/pi-local-herdr-pi-copy-2026-10-27/`](../archive/pi-local-herdr-pi-copy-2026-10-27/); deleting it is part of Stage 3 and waits on Brando's word.

## Rolling this out to the hosts

No re-install is needed. `config/pi/skills` is a link to this folder, so live links (for example `~/.claude/skills/atlas` pointing at `~/agents-config/config/pi/skills/atlas`) keep resolving after `git pull` and are not rewritten. Enrolled hosts link the two skills that are new to the sync (`research-launch-stack`, `review-paper`) through the auto-sync service by themselves.

Order matters: pull on every enrolled host (the Mac and the SNAP shared checkout) at about the same time. A host that has not pulled yet receives the new skill files from the auto-sync hub into its old real `config/pi/skills/` folder, and its next `git pull` then stops with "config/pi/skills ... Aborting" (the refresh hook prints a warning). Recovery on that host:

```
git -C ~/agents-config status --short config/pi/skills
# move the listed files into ~/Desktop/skills-aside/ (they are copies of files that now live in skills/), then:
git -C ~/agents-config pull --ff-only
```

If the installer ever reports a duplicate skill name, run `ls -l ~/.claude/skills ~/.codex/skills ~/.agents/skills` and remove the stale copy it names.
