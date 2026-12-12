# Kesh-style launch reference

Use the examples to see how the same result is presented on a project page,
in a thread and in a visual. Save links to the originals.

## Reference links

| Project | Materials |
| --- | --- |
| Kesh | [Author profile](https://keshik6.github.io/) |
| HourVideo | [Project page](https://hourvideo.stanford.edu/), [teaser](https://keshik6.github.io/videos/hourvideo_teaser.mp4), [thread](https://x.com/keshigeyan/status/1863652813668225040) |
| Grafting | [Project page](https://grafting.stanford.edu/), [blog](https://www.liquid.ai/blog/exploring-diffusion-transformer-designs-via-grafting) |
| GPIC | [Project page](https://gpic.stanford.edu/), [thread](https://x.com/keshigeyan/status/2060398262591668315), [paper](https://arxiv.org/abs/2605.30341), [dataset](https://huggingface.co/datasets/stanford-vision-lab/gpic) |

<a id="launch-pattern"></a>

## Plan the reader’s first screen

Name the artifact and its category (benchmark, dataset, system, model or
method). Put a verified scale or result near the top, alongside the gap the
work addresses. A visitor should see the title, authors, affiliations, link
buttons and a real figure, video or interactive example on the first screen.

Give an “at a glance” summary before the details. Make the paper, code,
data, site, thread, blog and demo easy to reach. End with BibTeX,
acknowledgments, artifact links and reuse instructions.

## Output bundle

Adapt this layout to the target repo. For a GitHub Pages site the page
usually lives at `docs/index.html`. Use the existing post directory for an
optional blog draft if the repo already has one.

```text
launch/<MM_DD_YYYY>/
  launch_brief.md        title, hook, claims and numbers with source paths, audience,
                         release status, coauthor handles and outstanding questions
  links.md               paper, code, data, site, thread, blog, demos, videos,
                         figures and third-party launch examples
  asset_manifest.md      figure and video paths, generated screenshots, alt text,
                         provenance and license or permission
  blog_draft.md          optional
tweets/<MM_DD_YYYY>/
  <paper>_tweprint.txt   6–9 posts with media notes and source links
```

<a id="safety-checklist"></a>

## Verification checklist

- Check that each number and claim points to its source. Flag missing evidence
  with `TODO(source needed): ...`.
- Give new Markdown documents a title and a TLDR. Confirm `links.md` records
  every external source used.
- Count the characters in each post. Each must fit the 280-character limit.
- Confirm each image or video path in the manifest exists or is marked TODO.
  Check permission before committing any raw third-party download, including
  X/oEmbed responses and videos.
- If the website changed, render it locally at desktop and mobile sizes.
- Run `git diff --check` and the repo's deterministic checks before commit or
  push. Model review requires an explicit request under [Hard Rule 3](../../qa-tiers/references/qa-tiers.md#hard-rule-3).
  Obtain final authorization before posting, publishing or deploying.
