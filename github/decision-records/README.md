# Decision record numbering for GitHub pull requests

This optional workflow keeps new decision record numbers unique without changing published records. It uses Git and Python 3 on a GitHub-hosted Ubuntu runner. It doesn't require drjr-skills, an AI model, or a separate service.

If two branches choose `0006`, the first one merged keeps the number. When the other PR runs against that updated base, the workflow can rename `0006-use-redis.md` to `0007-use-redis.md` and bump a following `0007-cache-policy.md` to `0008-cache-policy.md` in one commit. Dates and relative order are preserved. **Human or agent reviewers decide whether the choices themselves conflict.**

## Install

Install in the repository **that stores the records**. For a shared external GitHub repository, install there, not in each consuming repository. The files in this folder are templates; they don't run here.

**Guided installation:** If you're running [setup-drjr-skills](../../skills/setup-drjr-skills/README.md#optional-github-workflow) in the repository that stores the records, choose `auto-fix` or `check-only` after the research source questions. Setup prepares both files using the configured directory. Review them and continue at step 3.

**Manual installation:**

1. Start a branch in the target repository. From its root, copy both files from a local checkout of `drjr-skills`:

   ```sh
   source_dir=/path/to/drjr-skills/github/decision-records
   mkdir -p .github/workflows .github/scripts
   cp "$source_dir/decision-records.yml" .github/workflows/decision-records.yml
   cp "$source_dir/scripts/renumber-decisions.py" .github/scripts/renumber-decisions.py
   ```

2. Edit `.github/workflows/decision-records.yml` before committing:

   - **`DECISION_DIR`** defaults to `docs/decisions`. Set it to the repository-relative directory containing the records, not a URL. The workflow doesn't read `docs/agents/drjr.md`.
   - **`MODE: auto-fix`** (default) commits safe fixes to same-repository PR branches. Keep `permissions: contents: write` in the workflow. The repository must allow GitHub Actions and permit the workflow token to push to those branches. No changes to default repository-wide token permissions are needed.
   - **`MODE: check-only`** reports the required renames and fails the check without editing. Change `contents: write` to `contents: read` too. Use this for protected source branches or if bot commits aren't allowed.

3. Commit both files and open an installation PR:

   ```sh
   git add .github/workflows/decision-records.yml .github/scripts/renumber-decisions.py
   git commit -m "Check decision record numbering on pull requests"
   git push -u origin HEAD
   ```

   Merge the installation separately from new decisions. The workflow runs the script from the **base commit**, not the PR's copy. On first installation it skips the check until both files are on the base branch. To upgrade, review and copy both files again, preserving your settings.

4. Verify on a test PR. Add a new file with an existing number and a different slug. Under **Actions → Decision records**, check the proposed rename. In auto-fix mode, expect one `Renumber new decision records` commit on the PR branch. Pull that commit before making more changes. Close the test PR without merging it.

## Protect against concurrent merges

A merge into the base branch **doesn't rerun every open PR**. Without a freshness requirement, two individually passing PRs could still merge with the same number.

After the first run, in **Settings → Rules → Rulesets** (or branch protection), target each destination branch and require the **Decision record numbering** status check. Choose one of these approaches:

- **Require branches to be up to date before merging.** Update a stale PR branch to trigger a new comparison against the latest base.
- **Use a merge queue.** The `merge_group` check validates the proposed group without pushing. If two queued PRs collide, update the affected PR against the newly merged base and requeue it.

The workflow runs without a path filter so required checks can complete on unrelated PRs. Fork PRs, Dependabot PRs and merge groups always use check-only behavior.

**Bot commits and CI:** A push made with the default `GITHUB_TOKEN` may not trigger other workflows on the new commit. It can also dismiss prior approvals. If your rules require fresh checks on every pushed commit, prefer `check-only` and push the fix yourself, or configure an approved GitHub App token for trusted PRs. The workflow never force-pushes. If a concurrent update rejects the push, rerun against the latest head.

## What gets changed

- Only numbered Markdown files directly inside `DECISION_DIR` are considered (`0001-short-description.md`, at least four digits). The workflow compares the PR head with its merge base to identify additions, then checks them against the actual destination branch, not a hardcoded `main`.
- Renumbering starts above both the highest published number and the preceding PR record. Later PR records move up only as needed to preserve order. Ties within a PR use filename order. Existing gaps aren't filled and published records aren't renumbered.
- The script updates unambiguous full filenames and local links in added or modified `.md` and `.mdx` files. Relative Markdown links resolve from the referring file, so links to same-named siblings outside the store stay unchanged. It doesn't rewrite bare numbers, source code or external systems. Check other references during review.
- Resolve ambiguous references, exact filename collisions, or numbering conflicts combined with edits to published decisions manually. GitHub may not start a `pull_request` workflow at all when the branches have a Git merge conflict. Resolve that conflict first; keep the published file and give the new one an unused number.

## Run locally

Run from the target repository root on the PR branch, with the proposed changes **committed**. Use the PR's actual base branch and configured directory. A shallow clone needs enough history for `git merge-base`.

```sh
git fetch origin
python3 .github/scripts/renumber-decisions.py --base origin/main --directory docs/decisions
```

The default is a read-only check. A nonzero exit means there are conflicts or the check couldn't complete. To stage a safe correction with a clean working tree:

```sh
python3 .github/scripts/renumber-decisions.py --base origin/main --directory docs/decisions --fix
git diff --cached
# If the changes are correct:
git commit -m "Renumber new decision records"
git push
```

The local script never commits or pushes. To run the tests from the `drjr-skills` checkout, use `python3 -B -m unittest discover -s github/decision-records/tests -v`.
