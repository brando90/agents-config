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

unpushed="$(python3 "${AC_DIR}/scripts/unpushed_work.py" --budget 8 2>/dev/null || true)"

python3 - "${INDEX_FILE}" "${refresh_note}" "${unpushed}" <<'PY'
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
        "Read the index below even for short questions. Apply all Hard Rules to every reply.",
        "Before acting, read Hard Rule details and matching triggers under ~/agents-config/.",
        "Trigger Rule 27: Per prompt, start once before tools with **TLDR-start:** [proj: task] and the request. No intermediate recaps.",
        "Hard Rule 10: Expand acronyms and symbols on first use. Hard Rule 11: Verify numbers and precision.",
        "Guideline Rule 17: Anchor paths. Trigger Rule 54: Give full experiment folder names and paper titles with arXiv/submission ID.",
        "Trigger Rule 79: Check spelling (Miranda). Trigger Rule 41: Grade next steps [p N/10].",
        "Hard Rule 4: End only the final message with **TLDR-end:** [proj: task] and the outcome.",
    ]
    if refresh_note:
        header.append(f"Refresh notice: {refresh_note}")
    unpushed = sys.argv[3].strip()
    if unpushed:
        header.append("WORK ON THIS MACHINE ONLY (Hard Rule 2): push it, or tell Brando why it can't go, before new work:")
        header.append(unpushed)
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
