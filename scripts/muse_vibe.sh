#!/usr/bin/env bash
# Check CLI startup. Only --install may add missing tools.
set -uo pipefail
mode=${1:---check}
if [[ $# -gt 1 || ( $mode != --install && $mode != --check ) ]]; then
  echo "Usage: $0 [--check|--install]" >&2
  exit 2
fi
here=$(cd "$(dirname "$0")" && pwd) || exit 1
local_bin="$HOME/.local/bin"
export MUSE_LOGIN=0 MUSE_NO_AUTO_UPDATE=1

check_client() {
  local name=$1 dest=$2 binary checked=0
  binary=$(type -P "$name") || binary="$dest/$name"
  if [[ ! -x "$binary" ]]; then
    if [[ -e "$binary" || -L "$binary" ]]; then
      echo "Refusing to replace existing path $binary" >&2
      return 1
    fi
    if [[ $mode != --install ]]; then
      echo "Missing $name. Use --install for missing clients." >&2
      return 1
    fi
    if [[ $name == muse ]]; then
      MUSE_INSTALL_DIR="$dest" bash "$here/install_muse_cli.sh" --install || return 1
      checked=1
    else
      if ! command -v uv >/dev/null; then
        echo "Install uv before installing Mistral Vibe." >&2
        return 1
      fi
      UV_TOOL_BIN_DIR="$dest" uv tool install --python 3.14 mistral-vibe || return 1
    fi
  fi
  echo "Checking $binary"
  if [[ $checked == 1 ]]; then
    test -x "$binary" || return 1
  elif [[ $name == muse ]]; then
    MUSE_INSTALL_DIR="$(dirname "$binary")" bash "$here/install_muse_cli.sh" --check || return 1
  else
    "$binary" --version || return 1
  fi
  if ! type -P "$name" >/dev/null; then
    echo "Add $(dirname "$binary") to PATH in the login shell." >&2
    return 1
  fi
}

status=0
check_client muse "${MUSE_INSTALL_DIR:-$local_bin}" || status=1
check_client vibe "${UV_TOOL_BIN_DIR:-$local_bin}" || status=1
echo "Startup checks only. Account access, billing and connectors require separate verification."
exit "$status"
