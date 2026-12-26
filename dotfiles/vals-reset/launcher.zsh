# Use the Vals-only quota check in the interactive project terminal.
codexd-vals() {
  if [[ "$PWD" == "$HOME/correlation-is-not-trust" && -t 0 && -t 1 ]]; then
    env -u OPENAI_API_KEY -u OPENAI_BASE_URL -u CODEX_API_KEY CODEX_HOME="$HOME/.codex-vals" \
      /usr/local/bin/python3 -I "$HOME/.local/share/vals-codex-reset/recover.py" --launch "$@"
  else
    env -u OPENAI_API_KEY -u OPENAI_BASE_URL -u CODEX_API_KEY CODEX_HOME="$HOME/.codex-vals" \
      codex --sandbox danger-full-access --ask-for-approval never \
        -c 'model="gpt-6.3-astra"' -c 'model_reasoning_effort="ultra"' "$@"
  fi
}
codexdvals() { codexd-vals "$@"; }
