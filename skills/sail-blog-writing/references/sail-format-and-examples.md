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

## Google Doc -> `StanfordVL/sail-blog` conversion checklist

1. Finalize the draft in Google Docs with two SAIL editor passes (put citations in Docs footnotes).
2. Fork `StanfordVL/sail-blog` and check out the **`source`** branch (never commit posts only to `master`, which is overwritten on deploy).
3. Export the Google Doc as a zipped Web Page (`File -> Download -> Web Page (.html, zipped)`), convert HTML to Markdown, clean line wraps while keeping list newlines, and convert footnotes to `[^key]`.
4. Place `_posts/YYYY-MM-DD-<slug>.md` and `assets/img/posts/YYYY-MM-DD-<slug>/` (including `feature-img` and `thumbnail`), preview with `bundle install && ./scripts/serve_jekyll`, and open a PR to `StanfordVL/sail-blog:source`.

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
