# Optional Jira Automation handoff

Use only when **Merge handoff** is `enabled`, the specific event appears in **Enabled rules** and the verified repository matches the one in `## Jira Automation` in the consuming `docs/agents/drjr.md`. Never install or enable rules from a delivery skill. Without automation, give the manual handoff below. If a previously enabled integration is stale, reconcile it before relying on it or superseding an armed revision.

## Invalidate before changing eligibility

Check for an earlier claim even if only the other event is enabled (for example, starting implementation after a spec-only rule). The issue property `drjrMerge` represents **one** eligible PR revision per issue across all repositories. Use only an authorized issue-property reader/writer on the verified site and issue ID (Jira Cloud `GET`/`PUT /rest/api/3/issue/{issueId}/properties/drjrMerge`). Verify the caller, issue, repository, current property and ownership before each write. A failed or ambiguous read isn't absence. Never overwrite another repository's claim, an unexpected revision or an unknown value. Properties are visible to Jira users; store no secrets or private evidence.

Before publishing a revision, recording a new blocker, taking over an open proposal, starting implementation, returning a PR to draft or discarding work, disable the matching previous handoff with `{"kind":"disabled"}` and verify by reading back. Skip an already disabled or confirmed absent property. If you can't safely invalidate an existing claim, pause the conflicting action and ask the administrator to disarm it. Never delay an emergency pause or preservation of work. A manual supersession or blocker also requires disarming the rule or property; don't assume a status change erased it.

## Arm one revision

The same publication approval or implementation invocation covers this configured action. Only arm **after** verifying the approved issue, exact open non-draft PR, repository on both sides, canonical key, branch pattern, approval branch, full head SHA, status and labels. Recheck all before writing, then verify the property and PR again. Never arm an amendment, fork or stale revision.

- `spec`: the current Epic proposal has passed review and is eligible to start **except for merge**. Require the Epic eligibility label, `needs-planning`, no blockers, no implementation activity or superseding proposal, and no started/review-ready labels. An unverified assumption needed at start prevents arming. Re-evaluate even on a publication retry.
- `implementation`: the verified implementation handoff has reached `in-review` at the exact SHA. For Epics require the review-ready label and no started label. Do not claim the merge is complete.

Write only `{"kind":"spec","url":"https://github.com/owner/repo/pull/123","head":"<full lowercase 40-hex PR head SHA>"}` or the same shape with `"kind":"implementation"`, substituting verified values. Reuse an exact match. The PR head is not the merge commit. Never fabricate a URL, rearm after merge, or arm if a rule was skipped during installation. If verification fails, disarm this run's claim when safe and report uncertainty. Jira and GitHub aren't atomic: check both sides for races, especially a merge during publication. Don't replay a missed event.

## Manual handoff

Report the PR, expected outcome and any unconfirmed delivery. Without a safe rule or when it misses an event, tell the human to verify the exact merged PR and current issue before moving it: approved spec with all start gates satisfied → `ready`; actual outstanding prerequisite → `blocked`; verified delivered implementation → `done` with the successful resolution. Never send active work backwards. Re-run `create-epic-spec` to reassess a dependency or a missed spec merge without rewriting an unchanged spec. No autonomous monitoring, merging or extra notifications.
