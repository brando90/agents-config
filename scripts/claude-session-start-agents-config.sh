#!/usr/bin/env bash
# SessionStart hook for Claude Code profiles (~/.claude, ~/.claude-vals, ~/.claude-su).
# Refreshes ~/agents-config (throttled, offline-safe) and prints a concise mandatory
# startup reminder so even short Q&A sessions in T3 Code never skip ~/agents-config/INDEX_RULES.md.
set -uo pipefail

AC_DIR="${HOME}/agents-config"
REFRESH_SCRIPT="${AC_DIR}/scripts/refresh-agents-config.sh"
INDEX_FILE="${AC_DIR}/INDEX_RULES.md"

cat >/dev/null || true

refresh_note=""
if [ -x "${REFRESH_SCRIPT}" ] || [ -f "${REFRESH_SCRIPT}" ]; then
  refresh_note="$(bash "${REFRESH_SCRIPT}" 2>/dev/null || true)"
fi

if [ -n "${refresh_note}" ]; then
  echo "${refresh_note}"
fi

unpushed="$(python3 "${AC_DIR}/scripts/unpushed_work.py" --budget 8 2>/dev/null || true)"
if [ -n "${unpushed}" ]; then
  echo "WORK ON THIS MACHINE ONLY (Hard Rule 2): push it, or tell Brando why it can't go, before new work:"
  echo "${unpushed}"
fi

if [ -f "${INDEX_FILE}" ]; then
  cat <<'EOF'
MANDATORY SESSION-START CHECK (~/agents-config)
Before the first reply, even to a short question, read ~/agents-config/INDEX_RULES.md.
Follow all Hard Rules. Read their details and matching triggers before acting.
Trigger Rule 27: Per prompt, start once before tools with **TLDR-start:** [proj: task] and the request. No intermediate recaps.
Hard Rule 10: Expand acronyms and symbols on first use. Guideline Rule 17: Anchor paths.
Trigger Rule 54: Give full experiment folder names and paper titles.
Trigger Rule 79: Check spelling (Miranda). Trigger Rule 41: Grade next steps [p N/10].
Hard Rule 4: End only the final message with **TLDR-end:** [proj: task] and the outcome.
EOF
else
  echo "MANDATORY SESSION-START CHECK (~/agents-config): ~/agents-config/INDEX_RULES.md is missing; clone https://github.com/brando90/agents-config.git to ~/agents-config and read INDEX_RULES.md before answering."
fi
