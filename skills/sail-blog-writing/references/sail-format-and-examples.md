# SAIL blog format, templates, and examples

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/sail-blog-writing/references/sail-format-and-examples.md>

**TLDR:** Reference templates for `StanfordVL/sail-blog` (`source` branch): YAML front matter, topic category tags, `{% figure %}` CSS classes, Bigfoot pop-up footnotes, Google Doc conversion steps, and live SAIL exemplars.

## Jekyll front matter template (`_posts/YYYY-MM-DD-<slug>.md`)

Modeled directly on recent 2026 `StanfordVL/sail-blog` (`source` branch) posts (`2026-11-09-scholarcatalyst.md`, `2026-10-16-tracer.md`):

```yaml
---
layout: post
title: "Short, Memorable Title"
short-summary: "One-to-two-sentence card summary for the SAIL homepage and social previews."
summary: "One-to-two-sentence summary matching short-summary."
feature-img: "/assets/img/posts/YYYY-MM-DD-slug/feature.png"
thumbnail: "/assets/img/posts/YYYY-MM-DD-slug/thumbnail.png"
author: <a href="https://author1.example/">Author One</a>, <a href="https://author2.example/">Author Two</a>, and <a href="https://faculty.example/">SAIL Faculty</a>
tags: [nlp, ml, large language models, reasoning]
draft: True
---
```

Notes:
- Remove `draft: True` only when ready for publication on `StanfordVL/sail-blog`.
- Use `_posts/YYYY-MM-DD-<slug>.md` naming; the filename date sets the date shown on the SAIL homepage card.
- Always include both `feature-img` (wide preview image for X/Twitter cards) and `thumbnail` (smaller image shown beside the title on the SAIL blog homepage).

## Official topic tabs (`_data/post_categories.yml`)

A post appears under a homepage topic tab only if its `tags:` list includes at least one tag (case-insensitive) from that tab:

| Homepage tab | Slug (`?topic=`) | Accepted tags |
|---|---|---|
| Conferences | `conferences` | `conference` |
| Computer Vision | `vision` | `vision`, `computer vision` |
| Robotics | `robotics` | `robotics` |
| Natural Language Processing (NLP) | `nlp` | `nlp`, `natural language processing` |
| Machine Learning | `ml` | `ml`, `machine learning` |
| Reinforcement Learning | `rl` | `rl`, `reinforcement learning` |

Always include at least one matching category tag (e.g., `ml` or `nlp`); otherwise the post appears only under **All**.

## Figure embeds and CSS classes

Use SAIL's `{% figure %}` Liquid wrapper with relative `{{ site.baseurl }}/assets/img/posts/...` paths:

```liquid
{% figure %}
<img class="postimage" style="width:100%;display:block;margin:auto;" src="{{ site.baseurl }}/assets/img/posts/YYYY-MM-DD-slug/fig1.png"/>
<figcaption style="color:#777;">
Figure 1: Concise, takeaway-first caption explaining the visual for a broad ML reader.
</figcaption>
{% endfigure %}
```

Supported CSS width/layout classes from `StanfordVL/sail-blog`:
- `.postimage` (100% width), `.postimage_unpadded` (100% width, zero padding)
- `.postimage_75` (75%), `.postimage_50` (50%), `.postimage_25` (25%)
- `.postimagehalf` (49% side-by-side), `.postimagethird` (30% side-by-side), `.postimagequarter` (24% side-by-side)
- `.postfigurehalf` / `.postfigurethird` (paired `<figure>` + `<figcaption>` subfigures)

## Bigfoot pop-up citations

Use Markdown footnotes (`[^key]`), which SAIL renders as interactive Bigfoot pop-ups:

```markdown
Prior work showed that unfaithful reasoning can diverge from what drives final answers[^turpin2023].

[^turpin2023]: Turpin, M., Michael, J., Perez, E., & Bowman, S. R. (2023). Language models don't always say what they think: Unfaithful explanations in chain-of-thought prompting. In NeurIPS 2023. arXiv:2305.04388.
```

<a id="google-doc---stanfordvlsail-blog-conversion-checklist"></a>

## Convert the approved Google Doc

1. Finalize the draft in Google Docs with two SAIL editor passes (put citations in Docs footnotes).
2. Fork `StanfordVL/sail-blog` and check out the **`source`** branch (never commit posts only to `master`, which is overwritten on deploy).
3. Export the Google Doc as a zipped Web Page (`File -> Download -> Web Page (.html, zipped)`), convert HTML to Markdown, clean line wraps while keeping list newlines, and convert footnotes to `[^key]`.
4. Copy `new_post_template.md` to `_posts/YYYY-MM-DD-<slug>.md`. Place high-resolution PNGs or GIFs, the `feature-img` and the `thumbnail` in `assets/img/posts/YYYY-MM-DD-<slug>/`. Verify the tags against `_data/post_categories.yml`.
5. Preview with `bundle install && ./scripts/serve_jekyll`. Open a pull request to `StanfordVL/sail-blog:source` and notify the assigned editor.

## Reference exemplars and quality bar

- **Full explainer posts:** [Clover](https://ai.stanford.edu/blog/clover/) · [Fantastic Bugs](https://ai.stanford.edu/blog/fantastic-bugs/) · [TRACER (2026-10-16)](https://github.com/StanfordVL/sail-blog/blob/source/_posts/2026-10-16-tracer.md) · [ScholarCatalyst (2026-11-09)](https://github.com/StanfordVL/sail-blog/blob/source/_posts/2026-11-09-scholarcatalyst.md)
- **Short teaser post:** [Unintended Impacts of Alignment on Global Representation](https://ai.stanford.edu/blog/teaser-global/)

| Dimension | Weak | Strong |
|---|---|---|
| **TL;DR** | Copies the paper abstract verbatim | 2–3 crisp sentences a busy ML researcher grasps immediately, with links |
| **Opening** | Long literature survey | Concrete failure example or visual within the first 2 paragraphs |
| **Method** | Notation dump | Diagram-level walkthrough; "see our paper for details" for heavy notation |
| **Results** | Wall of raw tables | Takeaway sentence first, paired with the one figure or compact table that proves it |
| **Review loop** | Unreviewed post or direct `master` push | Co-author sign-off -> Google Doc SAIL editor passes -> `StanfordVL/sail-blog:source` PR |

## Address the pitch

Check the latest SAIL call or the `StanfordVL/sail-blog` repository for
current editors. The Fall 2026 call listed Leon, Nitya, Jessica, Max and
Joachim. Send from Brando’s signed-in account in his concise first-person
voice. Blind carbon copy only `brando.science@gmail.com` and add a visible
copy only on request. Use the greeting and closing block in the
[on-behalf messages skill](../../on-behalf-messages/SKILL.md).
Omit `TLDR-end:` and `Assistant:` lines.
[Email signature](../../../personal/email-signature.md) · [Mail rule](../../mail/references/mail.md#trigger-rule-26)

## Stage a draft without the paper repository

Stage the Markdown, HTML and images together in
`~/Documents/agent-reports/<MM-DD-YYYY>-<slug>-sail-blog/`. This avoids
creating a duplicate checkout or temporary files in the home directory.
[Checkout rule](../../repo-leftovers/references/leftovers.md#trigger-rule-19)

Mirror the packet to Google Drive in `Agent Sync (human-readable)/<slug>-sail-blog/`.
Share by link when the Drive API is available. Append a single line with
the Drive link to your side’s `log.md` in `brando90/agent-sync`. Keep the
artifacts in Drive. Attach the draft in an email to the lead author for early
feedback, and request the GitHub repository URL and access if it is private.
[Drive delivery](../../google-workspace/references/google.md#trigger-rule-95) · [Link access](../../google-workspace/references/google.md#trigger-rule-68)
