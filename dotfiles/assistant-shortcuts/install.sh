#!/bin/bash
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)"
bundle="$HOME/Applications/Assistant Shortcuts.app"
agent="$HOME/Library/LaunchAgents/com.brando.assistant-shortcuts.plist"
binary="$bundle/Contents/MacOS/AssistantShortcuts"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
mkdir -p "$work/Assistant Shortcuts.app/Contents/MacOS" "$(dirname "$bundle")" "$(dirname "$agent")"
swiftc -O "$src/main.swift" "$src/ClaudeChat.swift" "$src/GrokQueue.swift" "$src/GeminiSteer.swift" -o "$work/Assistant Shortcuts.app/Contents/MacOS/AssistantShortcuts"
"$work/Assistant Shortcuts.app/Contents/MacOS/AssistantShortcuts" --self-test
cat > "$work/Assistant Shortcuts.app/Contents/Info.plist" <<'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0"><dict>
<key>CFBundleIdentifier</key><string>com.brando.assistant-shortcuts</string>
<key>CFBundleName</key><string>Assistant Shortcuts</string>
<key>CFBundleDisplayName</key><string>Assistant Shortcuts</string>
<key>CFBundleExecutable</key><string>AssistantShortcuts</string>
<key>CFBundlePackageType</key><string>APPL</string>
<key>CFBundleVersion</key><string>1</string>
<key>LSUIElement</key><true/>
</dict></plist>
PLIST
"$src/sign-local.sh" "$work/Assistant Shortcuts.app"
codesign --verify --strict "$work/Assistant Shortcuts.app"
if [[ -e "$bundle" ]]; then
  existing=$(/usr/libexec/PlistBuddy -c 'Print :CFBundleIdentifier' "$bundle/Contents/Info.plist")
  [[ "$existing" == com.brando.assistant-shortcuts ]]
fi
domain="gui/$(id -u)"
plutil -create xml1 "$work/agent.plist"
plutil -insert Label -string com.brando.assistant-shortcuts "$work/agent.plist"
plutil -insert ProgramArguments -json '[]' "$work/agent.plist"
plutil -insert ProgramArguments.0 -string "$binary" "$work/agent.plist"
plutil -insert RunAtLoad -bool true "$work/agent.plist"
plutil -insert KeepAlive -json '{"SuccessfulExit":false}' "$work/agent.plist"
# Leave a running queue in place if this build and its login item are current.
cdhash() { codesign -dv --verbose=3 "$1" 2>&1 | sed -n 's/^CDHash=//p'; }
if launchctl print "$domain/com.brando.assistant-shortcuts" >/dev/null 2>&1; then
  if [[ -d "$bundle" ]] && cmp -s "$work/agent.plist" "$agent" &&
     codesign --verify --strict "$bundle" && [[ "$(cdhash "$bundle")" == "$(cdhash "$work/Assistant Shortcuts.app")" ]]; then
    echo "This build is already running."
    exit 0
  fi
  launchctl bootout "$domain/com.brando.assistant-shortcuts"
fi
ditto "$work/Assistant Shortcuts.app" "$bundle"
install -m 644 "$work/agent.plist" "$agent"
# launchd can briefly return EIO while unloading the previous instance.
for attempt in 1 2 3 4 5; do
  if launchctl bootstrap "$domain" "$agent" 2>"$work/bootstrap.err"; then
    exit 0
  else
    status=$?
  fi
  if [[ $status != 5 || $attempt == 5 ]]; then
    cat "$work/bootstrap.err" >&2
    exit "$status"
  fi
  sleep 0.5
done
