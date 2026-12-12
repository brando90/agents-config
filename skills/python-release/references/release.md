# Publish ultimate-utils to PyPI

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/python-release/references/release.md>

**TLDR:** Full rule text for the `python-release` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Trigger Rule 11

**Publish ultimate-utils to PyPI.**

_Trigger: QA passes on `~/ultimate-utils/` and changes are pushed to `master`._

1. Increment the patch `version` in `~/ultimate-utils/pyproject.toml`
   (for example, `0.10.3` → `0.10.4`).
2. Commit and push the version bump to `master`.
3. Build, check and upload with `cd ~/ultimate-utils && bash scripts/publish_to_pypi.sh`.
   The script authenticates with `~/keys/push-pypi-all.txt`. Users upgrade with
   `pip install ultimate-utils --upgrade`.
