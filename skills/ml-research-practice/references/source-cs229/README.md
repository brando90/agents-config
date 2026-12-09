# Source material for the CS229 research-practice guide

**TLDR:** Rylan Schaeffer's CS229 lecture on ML advice (02-19-2025) is the source of the [expect-then-verify guide](../guide.md). This folder holds the lecture transcript, the verbatim YouTube copy it was built from, the script that rebuilds it, and a slide-by-slide index of the deck.

| File | What it is |
|---|---|
| [`transcript.md`](transcript.md) | The lecture transcript, 3:45 to 1:28:47. Every line links to its moment in the video. It has a section map and a list of automatic-caption errors. |
| [`transcript_youtube_panel_raw.txt`](transcript_youtube_panel_raw.txt) | The verbatim copy from YouTube's transcript panel (Brando, 09-29-2026). YouTube blocks cloud-hosted agents from fetching captions. |
| [`make_transcript_md.py`](make_transcript_md.py) | Rebuilds `transcript.md` from the raw copy. It strips only the panel's spelled-out timestamps and interface labels, and aborts on any line it cannot parse. |
| [`slide_index.md`](slide_index.md) | Index of the 84-slide deck: each lesson's cited papers and posts with links, its moment in the talk, the guide step it supports, and the lessons that appear only in the slides. |

**Slides are not copied.** The deck PDF (84 pages, 5.0 MB) and Google Slides' text export are Rylan's material, so this public repository links the [deck](https://docs.google.com/presentation/d/1kTg6SSm4TRbogwz18_CtanJftYsj8Khx6W8UJQbQgYI/edit?usp=sharing) and does not host them. The [slide index](slide_index.md) says where the private copies are and gives their SHA-256 hashes.

## Check the transcript

Rebuild it from a scratch copy so this folder stays unchanged. Run from this folder:

```bash
tmp=$(mktemp -d)
cp transcript.md transcript_youtube_panel_raw.txt make_transcript_md.py "$tmp"
python3 -I "$tmp/make_transcript_md.py"
cmp "$tmp/transcript.md" transcript.md && echo identical
rm -rf "$tmp"
```

The script prints `wrote 622 caption lines (3:45–1:28:47), 15906 words`, then `cmp` prints `identical`.

## History

As of 12-09-2026: Brando asked for the guide on 09-29-2026 and it was written in `brando90/veribench` from that project's own mistakes (pull requests 402 and 403). It moved to agents-config on 10-26-2026. The raw copy and the rebuild script were copied here from that staging copy on 12-09-2026, byte for byte.
