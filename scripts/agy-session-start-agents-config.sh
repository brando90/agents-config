#!/usr/bin/env bash
# SessionStart hook for Antigravity (both T3 Code isolated --gemini-dir and ~/.gemini/config).
# Refreshes ~/agents-config (throttled, offline-safe) and injects ~/agents-config/INDEX_RULES.md
# into the session systemMessage so no session can ever skip global rules on Turn 1.
set -uo pipefail

AC_DIR="${HOME}/agents-config"
REFRESH_SCRIPT="${AC_DIR}/scripts/refresh-agents-config.sh"
INDEX_FILE="${AC_DIR}/INDEX_RULES.md"

# Consume stdin so the hook protocol stays clean.
cat >/dev/null || true

refresh_note=""
if [ -x "${REFRESH_SCRIPT}" ] || [ -f "${REFRESH_SCRIPT}" ]; then
  refresh_note="$(bash "${REFRESH_SCRIPT}" 2>/dev/null || true)"
fi

python3 - "${INDEX_FILE}" "${refresh_note}" <<'PY'
import json
import sys
from pathlib import Path

index_path = Path(sys.argv[1])
refresh_note = sys.argv[2].strip()

if not index_path.is_file():
    msg = (
        "MANDATORY SESSION-START RULE (agents-config): "
        "~/agents-config/INDEX_RULES.md was not found locally. "
        "Clone https://github.com/brando90/agents-config.git to ~/agents-config "
        "(or read https://raw.githubusercontent.com/brando90/agents-config/main/INDEX_RULES.md) "
        "before answering."
    )
else:
    header = [
        "MANDATORY SESSION-START POLICY (~/agents-config/INDEX_RULES.md):",
        "Follow ALL Hard Rules on EVERY response (including short questions): "
        "Hard Rule 4 (closing **TLDR-end:** [proj: task] + Trigger Rule 41 graded [p N/10] next steps), "
        "Hard Rule 10 (expand every acronym/symbol on first use in every response), "
        "Hard Rule 11 (measured numbers/precision), Trigger Rule 27 (plain direct first sentence, never TLDR-start), "
        "Trigger Rule 54 (full experiment folder name + full paper title with arXiv/submission ID), "
        "Trigger Rule 79 (spell-check; surname Miranda), Guideline Rule 17 (anchored paths).",
        "Before taking any action whose Trigger Rule applies below, read its linked detail file under ~/agents-config/.",
    ]
    if refresh_note:
        header.append(f"Refresh notice: {refresh_note}")
    msg = "\n".join(header) + "\n\n" + index_path.read_text(encoding="utf-8")

print(json.dumps({
    "injectSteps": [
        {
            "systemMessage": {
                "systemMessage": msg,
            }
        }
    ]
}))
PY
