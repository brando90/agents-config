#!/usr/bin/env python3
"""Compare a public paper page with its Stanford Digital Repository PDF."""

from __future__ import annotations

import re
import sys
from hashlib import sha256
from html.parser import HTMLParser
from http.client import HTTPException, HTTPResponse
from typing import cast
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, urlopen


class Paper(HTMLParser):
    def __init__(self, page: str) -> None:
        super().__init__()
        self.page: str = page
        self.links: set[str] = set()
        self.tags: dict[str, list[str]] = {}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        fields = dict(attrs)
        if tag == "a" and (href := fields.get("href")):
            self.links.add(urljoin(self.page, href))
        if tag == "meta" and (name := fields.get("name")):
            value = (fields.get("content") or "").strip()
            self.tags.setdefault(name.lower(), []).append(value)

    def field(self, name: str) -> str:
        values = self.tags.get("citation_" + name, [])
        if not values or not all(values) or (name != "author" and len(values) != 1):
            raise SystemExit(f"Check citation_{name}: {values}")
        return values[0]


def fetch(url: str) -> bytes:
    request = Request(url, headers={"User-Agent": "SDR-Mirror-Check/1.0"})
    try:
        with cast(HTTPResponse, urlopen(request, timeout=25)) as response:
            if response.status != 200:
                raise SystemExit(f"HTTP {response.status} at {url}")
            return response.read()
    except (OSError, HTTPException) as error:
        raise SystemExit(f"Could not verify {url}: {error}") from error


def pdf_hash(url: str) -> str:
    data = fetch(url)
    if not data.startswith(b"%PDF-"):
        raise SystemExit(f"Expected PDF at {url}")
    return sha256(data).hexdigest()


def check(page: str, source: str, recording: str = "") -> None:
    match = re.fullmatch(
        r"https://stacks\.stanford\.edu/file/(?:druid:)?([a-z]{2}\d{3}[a-z]{2}\d{4})/.+",
        source,
    )
    if not match:
        raise SystemExit("Supply the direct stacks.stanford.edu PDF URL.")
    druid = match[1]
    doi = f"10.25740/{druid}"
    paper = Paper(page)
    paper.feed(fetch(page).decode("utf-8"))
    paper.close()
    for field in ("title", "author", "publication_date"):
        _ = paper.field(field)
    if paper.field("doi").lower() != doi:
        raise SystemExit(f"Expected citation_doi {doi}")
    pdf = paper.field("pdf_url")
    location = urlsplit(pdf)
    if (
        location.scheme != "https"
        or location.netloc != urlsplit(page).netloc
        or urljoin(pdf, ".") != urljoin(page, ".")
    ):
        raise SystemExit("citation_pdf_url must be beside the canonical abstract.")
    for link in (
        pdf,
        f"https://purl.stanford.edu/{druid}",
        f"https://doi.org/{doi}",
        recording,
    ):
        if link and link not in paper.links:
            raise SystemExit(f"Missing anchor for {link}")
    expected, actual = pdf_hash(source), pdf_hash(pdf)
    if expected != actual:
        raise SystemExit(f"PDF mismatch: SDR {expected}, mirror {actual}")
    print(f"{paper.field('title')}\n{pdf}\nMatching SHA-256 {actual}")


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        raise SystemExit("Usage: check_mirror.py PAPER_PAGE SDR_PDF [RECORDING_URL]")
    check(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) == 4 else "")
