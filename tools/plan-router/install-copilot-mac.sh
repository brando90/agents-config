#!/bin/bash
# Run once on each Mac. The only credential store is that Mac's Copilot CLI.
set -eu
umask 077
src="$(cd "$(dirname "$0")" && pwd)"
bin="$HOME/.local/bin"
base="$HOME/.local/share/copilot-rr"
export PATH="$bin:/opt/homebrew/bin:/usr/local/bin:$PATH"
mkdir -p "$bin" "$base"
for file in copilot-rr copilot-su plan-rr; do
    if [[ -e "$bin/$file" || -L "$bin/$file" ]]; then
        if [[ "$file" == plan-rr ]] && cmp -s "$src/plan-rr.py" "$bin/$file"; then continue; fi
        if [[ -L "$bin/$file" ]] || ! cmp -s "$base/$file" "$bin/$file"; then
            echo "Preserving existing $bin/$file. Review the diff before installing." >&2
            exit 1
        fi
    fi
done
if ! command -v copilot >/dev/null; then
    npm install --prefix "$HOME/.local" -g @github/copilot
fi
if [[ ! -x "$base/venv/bin/python3" ]]; then
    python3 -m venv "$base/venv"
fi
"$base/venv/bin/python3" -m pip install --disable-pip-version-check --quiet pexpect==4.9.0
{
    echo "#!$base/venv/bin/python3"
    tail -n +2 "$src/copilot-rr.py"
} > "$base/copilot-rr"
cat > "$base/copilot-su" <<'WRAPPER'
#!/bin/sh
exec env -u GH_TOKEN -u GITHUB_TOKEN -u COPILOT_GITHUB_TOKEN copilot "$@"
WRAPPER
cp "$src/plan-rr.py" "$base/plan-rr"
for file in copilot-rr copilot-su plan-rr; do
    if ! cmp -s "$base/$file" "$bin/$file"; then install -m 700 "$base/$file" "$bin/$file"; fi
done
"$bin/copilot-su" --version
echo 'Use copilot-su login --web-flow on this Mac if needed. Verify the plan and billing before enrollment.'
