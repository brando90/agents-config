# TLDR: Converts the raw YouTube transcript-panel copy (transcript_youtube_panel_raw.txt) into a readable, timestamp-linked transcript.md without changing any spoken text.
"""Convert the YouTube transcript-panel paste into transcript.md.

Each raw line looks like ``3:453 minutes, 45 secondsCool. Okay.``: the clock
timestamp, the same timestamp spelled out, then the caption text. The script
strips only the spelled-out duplicate, verifies it matches the clock timestamp
exactly, and writes ``[3:45](link) Cool. Okay.``. Panel chrome ("Transcript",
"Search transcript", "Sync to video time") is dropped. Any other line that
does not parse aborts the run, so no caption text can be lost silently.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "transcript_youtube_panel_raw.txt"
OUT = HERE / "transcript.md"
VIDEO = "https://www.youtube.com/watch?v=sl55buSIJPA"
CHROME = {"Transcript", "Search transcript", "Sync to video time", ""}
CLOCK = re.compile(r"^(?:(\d+):)?(\d{1,2}):(\d{2})")


def spelled(h: int, m: int, s: int) -> str:
    """The panel's spelled-out form, e.g. '1 hour, 1 minute, 3 seconds'."""
    parts = []
    for n, unit in ((h, "hour"), (m, "minute"), (s, "second")):
        if n:
            parts.append(f"{n} {unit}{'' if n == 1 else 's'}")
    return ", ".join(parts)


def main() -> int:
    rows = []
    for lineno, line in enumerate(RAW.read_text(encoding="utf-8").splitlines(), 1):
        if line.strip() in CHROME:
            continue
        m = CLOCK.match(line)
        if not m:
            sys.exit(f"line {lineno}: no clock timestamp: {line[:80]!r}")
        h = int(m.group(1) or 0)
        mm, ss = int(m.group(2)), int(m.group(3))
        rest = line[m.end():]
        dup = spelled(h, mm, ss)
        if not rest.startswith(dup):
            sys.exit(f"line {lineno}: expected spelled timestamp {dup!r}, got {rest[:40]!r}")
        text = rest[len(dup):]
        clock = f"{h}:{mm:02d}:{ss:02d}" if h else f"{mm}:{ss:02d}"
        rows.append((h * 3600 + mm * 60 + ss, clock, text))
    body = [f"[{clock}]({VIDEO}&t={secs}s) {text}  " for secs, clock, text in rows]
    header = OUT.read_text(encoding="utf-8").split("<!-- BEGIN TRANSCRIPT -->")[0] if OUT.exists() else ""
    if not header:
        sys.exit("transcript.md header missing; restore it before regenerating")
    OUT.write_text(header + "<!-- BEGIN TRANSCRIPT -->\n\n" + "\n".join(body) + "\n\n<!-- END TRANSCRIPT -->\n", encoding="utf-8")
    raw_text = "".join(t for _, _, t in rows)
    print(f"wrote {len(rows)} caption lines ({rows[0][1]}–{rows[-1][1]}), {len(raw_text.split())} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
