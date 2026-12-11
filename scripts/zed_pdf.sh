#!/usr/bin/env bash
# Open native PDF tabs in the side-by-side Zed fork; leave the standard zed command unchanged.
set -euo pipefail
app="/Applications/Zed with PDF Viewer.app"
if [[ ! -x "$app/Contents/MacOS/cli" ]]; then
  printf 'Missing %s. See agents-config/dotfiles/zed/pdf-viewer.md.\n' "$app" >&2
  exit 1
fi
exec "$app/Contents/MacOS/cli" --zed "$app" "$@"
