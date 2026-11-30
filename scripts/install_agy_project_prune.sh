#!/usr/bin/env bash
# install_agy_project_prune.sh — Weekly Sunday 04:00 AM launchd backstop to
# reversibly archive empty/duplicate `agy --new-project` CLI ghost projects.
#
# Usage:
#   bash ~/agents-config/scripts/install_agy_project_prune.sh
#   bash ~/agents-config/scripts/install_agy_project_prune.sh --run-now
#   bash ~/agents-config/scripts/install_agy_project_prune.sh --uninstall
set -euo pipefail

label="com.brando.agy-project-prune"
plist="$HOME/Library/LaunchAgents/$label.plist"
pruner="$HOME/agents-config/scripts/prune_agy_ghost_projects.py"
uid="$(id -u)"

if [[ $# -gt 1 ]]; then
  echo "Usage: bash ~/agents-config/scripts/install_agy_project_prune.sh [--run-now | --uninstall]" >&2
  exit 2
fi

case "${1:-}" in
  "")
    ;;
  --run-now)
    ;;
  --uninstall)
    launchctl bootout "gui/$uid/$label" 2>/dev/null || true
    rm -f "$plist"
    echo "uninstalled $label"
    exit 0
    ;;
  -h|--help)
    echo "Usage: bash ~/agents-config/scripts/install_agy_project_prune.sh [--run-now | --uninstall]"
    exit 0
    ;;
  *)
    echo "Unknown argument: $1" >&2
    echo "Usage: bash ~/agents-config/scripts/install_agy_project_prune.sh [--run-now | --uninstall]" >&2
    exit 2
    ;;
esac

# Prefer system /usr/bin/python3 (>= 3.9) so launchd does not depend on a movable virtualenv.
python3_bin=""
for candidate in "/usr/bin/python3" "/opt/homebrew/bin/python3" "/usr/local/bin/python3" "$(command -v python3 || true)"; do
  if [[ -n "$candidate" && -x "$candidate" ]] && "$candidate" -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 9) else 1)' 2>/dev/null; then
    python3_bin="$candidate"
    break
  fi
done

if [[ -z "$python3_bin" ]]; then
  echo "missing python3 >= 3.9 interpreter" >&2
  exit 1
fi

if [[ ! -f "$pruner" ]]; then
  echo "missing pruner script: $pruner" >&2
  exit 1
fi

chmod +x "$pruner"
mkdir -p "$HOME/Library/LaunchAgents" "$HOME/Library/Logs" "$HOME/.local/state/agy-project-prune/archive"

cat > "$plist" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>$label</string>
  <key>ProgramArguments</key>
  <array>
    <string>$python3_bin</string>
    <string>$pruner</string>
    <string>--apply</string>
    <string>--min-age-hours</string>
    <string>24</string>
    <string>--purge-archive-days</string>
    <string>90</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Weekday</key>
    <integer>0</integer>
    <key>Hour</key>
    <integer>4</integer>
    <key>Minute</key>
    <integer>0</integer>
  </dict>
  <key>RunAtLoad</key>
  <false/>
  <key>ProcessType</key>
  <string>Background</string>
  <key>StandardOutPath</key>
  <string>$HOME/Library/Logs/agy_project_prune.stdout.log</string>
  <key>StandardErrorPath</key>
  <string>$HOME/Library/Logs/agy_project_prune.stderr.log</string>
</dict>
</plist>
EOF

plutil -lint "$plist"
launchctl bootout "gui/$uid/$label" 2>/dev/null || true
launchctl bootstrap "gui/$uid" "$plist"

if [[ "${1:-}" == "--run-now" ]]; then
  launchctl kickstart -k "gui/$uid/$label"
fi

echo "installed $label (every Sunday at 04:00 local time via $python3_bin)"
launchctl print "gui/$uid/$label" 2>/dev/null | grep -E "state = |runs =|last exit code" | head -5 || true
echo "dry-run check: $python3_bin $pruner --dry-run"
echo "log: $HOME/Library/Logs/agy_project_prune.log"
