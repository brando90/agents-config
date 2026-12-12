# Lean toolchain

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/proof-lean-numeric/references/lean-toolchain.md>

**TLDR:** Full rule text for the `proof-lean-numeric` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 20

**Compile with the project's pinned Lean toolchain.** Do this for compilation, type
checking, proof verification or Lean tests, including in restricted and Anthropic
cloud sandboxes.

1. Check `lean-toolchain` first (for example,
   `~/veribench/veribench_dataset/lean_src/lean-toolchain`). If missing, search
   `.github/workflows/*.yml` for `leanprover/lean4:v` or `elan toolchain install`.
2. Install the pin via elan.

   ```bash
   curl https://elan.lean-lang.org/elan-init.sh -sSf | sh -s -- -y && export PATH="$HOME/.elan/bin:$PATH" && elan toolchain install <pinned> && elan default <pinned>
   ```

3. Run `lake build` or `lake env lean <file>` and report the actual output.
