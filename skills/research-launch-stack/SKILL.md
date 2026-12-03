---
name: research-launch-stack
description: Use when preparing publicity for a research paper, dataset, benchmark or project, pairing a tweprint with a website, drafting a launch blog, gathering launch links and assets, or making a Kesh-style project page like HourVideo, Grafting or GPIC.
---

<a id="research-launch-stack"></a>

# Prepare a research launch

Turn the paper’s claim and strongest visual evidence into a project page, a
tweprint (a short X thread about the paper), a launch brief and a record of
the links and assets. Include a blog draft when requested.

<a id="quick-start"></a>

## Find the source for the hook

Read the target repository's instructions. Check the README, release status,
paper source, figures and existing website and blog. For a LaTeX paper, start
with `00_abstract.tex`, `01_introduction.tex`, the evaluation and results
sections, figure references and the compiled PDF.

Write the one-page brief before drafting public copy. Name the audience, the
artifact and the concrete problem it addresses. Tie each headline claim and
number to a source file. Mark an unresolved fact `TODO(source needed): ...`.
Use the [launch examples and bundle paths](references/kesh-style-launch.md)
to choose a hook, a first-screen visual and links people can follow.

<a id="operating-rules"></a>

## Draft the requested package

Keep the repository's project-page framework and visual language unless the
site is clearly a placeholder. Follow Kesh’s sequence of claim, evidence and
artifact links. Write original copy and use the project’s own visuals. Save
third-party links in `links.md` and keep source and permission notes in the
asset manifest. Copying third-party wording, HTML, CSS, screenshots or media
is outside this workflow. Raw downloads need explicit permission to commit.

Use the [thread skill](../write-tweet-thread/SKILL.md) ([plain Markdown guide](../../writing/ml_research/write-tweet-thread.md)) for the
tweprint. Keep the thread, site and optional blog consistent with the launch
brief. Follow the [verification checklist](references/kesh-style-launch.md#verification-checklist)
before committing. Prepare drafts for review. Posting to X, deploying the site
or otherwise publishing externally requires final user authorization.

<a id="veribench-pilot"></a>

## Start the VeriBench pilot

For the first VeriBench launch test, record the source paper path, launch
goals, reference links, output checklist and exact prompt for a future agent
in `~/veribench/experiments/<NN>_<name>/` before building the bundle.
The paper is in `~/veribench/paper_latex/NeurIPS_2026_VeriBench` and the
pilot blog and project site are in `~/veribench-blog`.
