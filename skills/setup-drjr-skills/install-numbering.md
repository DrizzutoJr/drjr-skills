# Install decision numbering in the consuming repository

Use the bundled templates relative to **this file**, not the consuming repository. Copy only these files to the consuming repository root:

- [decision-records.yml](../../github/decision-records/decision-records.yml) → `.github/workflows/decision-records.yml`
- [renumber-decisions.py](../../github/decision-records/scripts/renumber-decisions.py) → `.github/scripts/renumber-decisions.py`

1. Check both templates and destinations before writing. Reject symlinks or paths outside the repository for either destination. If a template is unavailable, report the blocker and point to the [manual instructions](../../github/decision-records/README.md#install). Don't fetch or regenerate templates.
2. Set `env.DECISION_DIR` to the configured local repository-relative directory as a literal YAML string. Use `env.MODE: auto-fix` with `permissions.contents: write` or `env.MODE: check-only` with `permissions.contents: read`. Preserve the script byte-for-byte. Don't open decision records or run the workflow.
3. The mode choice authorizes creating missing files. Skip identical files. If an existing file differs, preserve customizations, show the proposed diff and get explicit approval **before changing either file**. If declined, leave both untouched. Recheck for concurrent edits and obtain fresh approval if the proposal changes.
4. Create missing parents and apply only the approved changes. Verify both files against the proposal. Report paths, mode and directory or any partial failure. Don't stage, commit, push or change GitHub settings. Remind the user to merge the installation and [configure the required check](../../github/decision-records/README.md#protect-against-concurrent-merges).
