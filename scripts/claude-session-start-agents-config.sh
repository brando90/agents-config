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

if [ -f "${INDEX_FILE}" ]; then
  cat <<'EOF'
MANDATORY SESSION-START CHECK (~/agents-config): Before answering the first user message (even a short question), read ~/agents-config/INDEX_RULES.md and follow every Hard Rule (Hard Rule 4: closing **TLDR-end:** [proj: task] + Trigger Rule 41 graded [p N/10] next steps; Hard Rule 10: expand every acronym/symbol on first use; Trigger Rule 27: plain direct first sentence, never TLDR-start; Trigger Rule 54: full experiment folder name + full paper title; Trigger Rule 79: spell-check, surname Miranda; Guideline Rule 17: anchored paths) and load any triggered detail rules before acting.
EOF
else
  echo "MANDATORY SESSION-START CHECK (~/agents-config): ~/agents-config/INDEX_RULES.md is missing; clone https://github.com/brando90/agents-config.git to ~/agents-config and read INDEX_RULES.md before answering."
fi
