---
name: python-release
description: Use when a reviewed ultimate-utils change reaches master and needs a version bump, build and PyPI upload.
---

# Publish ultimate-utils to PyPI

1. **After QA passes on your `ultimate-utils` checkout (see your `python-release` settings) and the changes are pushed to `master`,** increment the patch `version` in its `pyproject.toml` (for example `0.10.3` to `0.10.4`).
2. **Commit and push the version bump to `master`.**
3. **Then, from that checkout, run `bash scripts/publish_to_pypi.sh`** to build, check and upload. The script authenticates with the PyPI token file in your `python-release` settings. Users then upgrade with `pip install ultimate-utils --upgrade`.

## Rules of engagement

- **Authorized:** the version bump, the push to `master` and the PyPI upload, once QA has passed and the changes are on `master`.
- **Ask only when:** the rule names no case.
- **Ends when:** `scripts/publish_to_pypi.sh` has built, checked and uploaded the new version.

**Rule aliases:** [Trigger Rule 11](references/release.md#trigger-rule-11)
