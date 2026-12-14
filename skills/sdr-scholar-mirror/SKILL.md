---
name: sdr-scholar-mirror
description: Use when publishing or revising a Stanford Digital Repository (SDR) deposit, sharing a purl.stanford.edu link, or adding or fixing an SDR entry on Google Scholar.
---

# Check Stanford deposits and Google Scholar links

Verify what readers can open after each upload, revision or link repair.

**Protect unpublished work.** Never cross-post double-blind, anonymous,
embargoed or private work.

**For a link repair**, use the existing records. Skip new deposits. Check
the [public entry](#check-the-public-scholar-entry) and [live copies](#verify-live-copies).

## Publish or update a public deposit

1. **Verify the SDR record.** Enable public viewing and download for a public
   release. Prefer a single PDF document without a bundled archive. For a
   revision, keep the existing record. Save its permanent URL (PURL), DOI and
   direct PDF link. Download the public PDF and match its SHA-256 digest
   against the approved export before copying it elsewhere.
2. **Mirror the public work on Zenodo** unless posting to arXiv. Use the same
   PDF, title, authors and date. Link the SDR DOI under Related identifiers
   with `isIdenticalTo` only for identical versions. On revision, check the
   existing mirror and distinguish earlier editions.
3. **Publish the abstract on Stanford CS.** In `~/brandomiranda/`, use the
   paper layout in `papers/<slug>/index.md`. Link it from the publications
   list. Put the same PDF beside the page. Link the download, PURL, DOI,
   recording and other public versions where applicable. Push to `main`
   and check the [live copies](#verify-live-copies) after deployment.
4. **Check Scholar** for an existing entry on each release. Edit the profile
   only when requested. Report any skipped mirror and why.

## Check the public Scholar entry

1. **Match the work.** Confirm the profile owner, title, authors, date, DOI
   and work type. Keep slides and the dissertation separate. Search Scholar
   by title and author. If adding a missing work, prefer an exact match in
   **Add articles**. Use manual entry only if needed. Reuse the existing
   citation for repairs. Avoid duplicates, deletions and speculative merges.
2. **Test as a visitor.** Signed out, open the public profile sorted by date.
   Click the title, then look for an outgoing link on **View article**.
   Follow it to the correct record or full text. A saved URL, a profile row
   that opens the detail page and a successful HTTP response alone do not
   establish that readers can click through.
3. **Repair a missing link.** If **Public Access** offers **Provide link**
   or **Update link** for this work, supply the public full text and check
   its verification status. Preserve the actual funding information. For a
   manual **Website** entry, set **URL** to the stable SDR PURL. Save and
   retest signed out. If Scholar hides it, keep the source name and append
   the PURL once in **Source**, replacing any stale address. For example,
   `Stanford Digital Repository · https://purl.stanford.edu/<record-id>`.
   Keep titles, authors, dates and journal fields intact.
4. **Repeat the visitor test.** Check the list and detail page after reload.
   For plain text, copy the displayed address and open it. Report **clickable**,
   **visible text only**, **missing** or **unverified** with a working direct
   link. If sign-in or a challenge blocks inspection, report the unchecked
   view. Report search indexing separately. Google controls indexing and
   link display. See [Scholar Profiles help](https://scholar.google.com/intl/en/scholar/citations.html).

## Verify live copies

Check the public record, DOI, other public versions and Stanford CS page
without signing in. Compare title, date and one `citation_author` per author
with the source. Follow every download and recording link. Recheck after
deployment if an old file still loads. Report the tested URLs and any mismatch.

Run [check_mirror.py](scripts/check_mirror.py) with the canonical Stanford CS
page, the live SDR PDF and, for a talk, the recording URL. It checks the
links, [Scholar metadata](https://scholar.google.com/intl/en/scholar/inclusion.html)
and matching PDF bytes. The public Scholar check still needs a browser.

```sh
python3 ~/agents-config/skills/sdr-scholar-mirror/scripts/check_mirror.py \
  "$paper_page" "$sdr_pdf" "$recording_url"
```
