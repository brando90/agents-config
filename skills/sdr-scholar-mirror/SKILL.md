---
name: sdr-scholar-mirror
description: Mirrors public Stanford Digital Repository (SDR) deposits on Zenodo and the owner's Stanford site with Google Scholar meta tags. Use when depositing a paper, report or memo to SDR (`sdr.stanford.edu` / `purl.stanford.edu`), sharing a `purl.stanford.edu` link, or making an SDR deposit appear on Google Scholar.
---

# Mirror public SDR deposits for Google Scholar

`purl.stanford.edu/robots.txt` currently blocks crawlers and PURL landing pages
omit `<meta name="citation_pdf_url">`, so SDR-only deposits (for example
`https://purl.stanford.edu/nw314gc8770`) rarely appear on Google Scholar on
their own.

**Hard exception:** Never cross-post double-blind, anonymous, embargoed, or
private manuscripts. Keep them off Zenodo and `cs.stanford.edu` until public.

1. **Finish the SDR deposit.** Set world view and download access. Prefer a
   single Portable Document Format (PDF) `document` deposit when possible; avoid
   bundling `.zip` archives on the same record when Scholar indexing is a goal.
   Record the Digital Object Identifier (DOI) (`10.25740/<druid>`), Persistent
   Uniform Resource Locator (PURL) (`https://purl.stanford.edu/<druid>`), and
   direct `https://stacks.stanford.edu/file/druid:<druid>/<file>.pdf` link.
2. **Cross-post to Zenodo** *(skip if already posting to arXiv)*. Upload the
   identical PDF to `zenodo.org` with the exact same title, full author list,
   and date, and link `10.25740/<druid>` under *Related identifiers*
   (`isIdenticalTo`).
3. **Publish a crawlable landing page on `cs.stanford.edu/people/brando9/`.**
   In `~/brandomiranda/` (pushing to `main` deploys to
   `https://cs.stanford.edu/people/brando9/` within one minute via the
   `ilc.stanford.edu` mirror cron), add `papers/<slug>/index.html` and a
   same-domain PDF copy at `papers/<slug>/<file>.pdf`, and link it from the
   publications list. Include Highwire Press tags in `<head>` plus visible links
   to the SDR PURL, DOI, and Zenodo record:

   ```html
   <meta name="citation_title" content="Paper Title">
   <meta name="citation_author" content="Miranda, Brando">
   <meta name="citation_publication_date" content="2026/12/14">
   <meta name="citation_doi" content="10.25740/<druid>">
   <meta name="citation_pdf_url" content="https://cs.stanford.edu/people/brando9/papers/<slug>/<file>.pdf">
   ```

   Add one `citation_author` tag per author in `Last, First` order.
4. **Verify live URLs.** Confirm `HTTP 200` on the SDR PURL, Zenodo record,
   `cs.stanford.edu` landing page, and `citation_pdf_url` PDF, and confirm the
   `<meta name="citation_*">` tags appear in the live HTML. Report every live
   URL and flag any skipped mirror (for example arXiv-already or double-blind).
