# Local review and publication

Refresh the [existing work checks](../_shared/existing-work.md) before saving locally, immediately before publishing and before any delivery or retry. If implementation has taken over or the proposal is no longer current, pause rather than saving, pushing or announcing a stale spec.

## Save the reviewed proposal

1. Compare the target path, branches, working tree and any open PR with the starting point. Verify path safety on the target branch even for a new file. Pause for unexpected changes, unrelated staged work, unsafe switches or branch collisions. Never discard work, reset a branch or force-push.
2. Use the existing proposal branch for revisions or create the configured branch from the current base for a new proposal. Check the destination again after switching. Resolve only agreed spec conflicts, preserving both sides' intent. If incorporating base changes requires a merge, explain the operation and get permission first. Stop on unrelated conflicts. If a resolution changes meaning, return to design and review.
3. Create missing directories and write the agreed Markdown to `<Directory>/<EPIC_ID>.md`. Update an existing spec in place. Reread the file, check for conflict markers and compare it with the reviewed version. Present the path, branch and final spec to the user. Highlight changes and wait for explicit approval of the file. If they request changes, revise and present it again. Stop here for local-only work.

## Ask separately about sharing

For an existing PR, check Jira comments and Slack history independently for the revision being shared. Identify completed steps and preview only pending actions. Disclose any delivery blockers before asking for approval. Use placeholders for the PR and spec links until their URLs are available.

- **GitHub:** Show the repository, base, head, proposed PR title and body. For an existing PR, identify exactly what will change.
- **Jira:** Check the configured method for comment access without posting. Show the target Epic, [proposed comment](#comment-on-the-epic), [status outcome](#synchronize-the-epic) and any configured merge handoff. Include them in the sharing approval.
- **Slack:** Check the [delivery method](../_shared/slack.md#preview-the-delivery-method). Show the destination, message and intended assignee mention. Preview a thread reply and the one-hour rule only if a prior announcement exists. Otherwise preview the initial announcement.

For a new PR, ask:

> May I open the spec PR, post its link on `<EPIC_ID>` and announce it in `<approval channel>`?

For revisions, ask about updating the existing PR, adding a new Epic comment summarizing the changes and sharing the update in Slack. Wait for an explicit yes. If no, ask what needs resolving and pause. After resolving it, repeat the affected reviews, show the updated file and ask again. Respect a request to stop. Approval is specific to this version and these destinations; never infer it from earlier design or file approval.

## Publish one spec PR

Before superseding an armed proposal, [invalidate its merge handoff](../_shared/jira-merge.md#invalidate-before-changing-eligibility) under the sharing approval. After verifying the published revision and before delivering notices, [synchronize the Epic](#synchronize-the-epic).

Use the same branch-based spec link in the PR description and Slack announcement: `https://github.com/<head-owner>/<head-repo>/blob/<head-branch>/<spec-path>`. Use the PR’s actual source branch, not a commit SHA or the base branch, so the link follows revisions. Before announcing, verify the link opens the approved file.

Include the full list of review talking points across **Key decisions** and **Review focus**. Don’t cap the PR description or omit points to fit the Slack announcement.

- **Title:** `(spec)<Epic_ID> : <short description>` — for example, `(spec)HOM-123 : Introduce centralized sign-in for internal applications`. This is the PR title, not a Jira rename.
- **Summary:** Link the Epic and spec. Explain the proposed behavior, why it matters and the scope boundary. Make clear the PR adds a spec, not the implementation.
- **Key decisions:** Explain consequential choices and rationale, including trade-offs, implementation readiness, dependencies and risks. For revisions, call out what changed in response to review.
- **Review focus:** Give engineers specific questions or scenarios to check, including how success and regressions will be verified. Don't claim implementation tests ran.

Immediately before publishing, verify the approved file, target, base, remote head and PR state are still current. Reconcile changes and renew approval if needed. Stage and commit only the approved spec, skipping unchanged steps. Inspect the complete proposed PR file list and spec diff before pushing. Stop on unrelated changes. Push only the proposal branch. Create one ready-for-review PR or update the existing one, preserving unrelated description content and review history. Verify the URL, open state, head commit, base, title, body, changed files and resolution of spec conflicts before announcing.

If a step fails or its outcome is uncertain, report confirmed progress and the blocker. Check remote state by repository, head and Epic before retrying. Resume at the missing step; don't duplicate commits, PRs or announcements. Never announce an unconfirmed or draft PR.

## Synchronize the Epic

For an approved publication or explicit reassessment (never a draft or local save), refresh [existing work](../_shared/existing-work.md), the spec at the exact revision and all start gates. Stop on conflicting ownership. A real start prerequisite outstanding → `blocked`. If only human approval remains → `needs-planning`. Only a verified current approved spec on the configured branch with all start gates satisfied → `ready`. Don't promote an unmerged proposal, a still-blocked spec or an Epic missing its eligibility label. If a substantive reassessment requires edits, follow normal publication first.

[Invalidate obsolete eligibility](../_shared/jira-merge.md#invalidate-before-changing-eligibility) before a blocker or revised assessment. [Apply the routine event](../_shared/jira-status.md#apply-one-event). Only for a confirmed eligible open proposal, [arm the exact spec revision](../_shared/jira-merge.md#arm-one-revision) if configured. Report status and automation independently of the PR and notices. Include the [manual next step](../_shared/jira-merge.md#manual-handoff) if necessary.

## Comment on the Epic

Preserve the Epic's history. Once the approved spec is confirmed on an open, ready-for-review PR, **append a new comment** using the configured Jira method. Never replace an earlier comment. Choose the message by publication event, not by whether a Slack message or previous Jira comment exists.

**PR raised**

> The spec PR for {EPIC_ID} has been raised and is ready for review: {pr_url}

**Each approved spec revision published to the PR**

> The spec PR for {EPIC_ID} has been updated and is ready for review: {pr_url}
>
> Summary of Change: {What changed since the previous published spec and why, when known.}

When work is impeded, include the impact and what would clear it in the proposed PR body, Epic comment and Slack summary. Preview that wording for approval. Don't claim a Jira move without verification.

Use the canonical key and verified PR URL. Describe the change to the proposal, not a completed implementation. One approved publication counts once, even if it contains multiple commits. Local drafts, PR metadata edits and unchanged reruns aren't new revisions.

- **Check this revision.** Reconfirm the site and Epic. Check the Epic's comments, including paginated results and link targets, against the PR's publication history. Match the exact PR **and** publication using confirmed delivery records or the comment's timing and content relative to the published spec changes. An older comment with the same PR URL doesn't cover a new revision. If this publication is already recorded, return its comment link or ID without posting.
- **Confirm delivery.** Verify the comment ID or permalink, parent Epic, PR link and approved message for this revision. If history is incomplete, access is read-only or delivery is uncertain, report the blocker instead of guessing or resending. Offer a Jira-only retry after checking for delivery. Never recreate the PR or repeat Slack delivery to retry Jira.
- **Keep deliveries independent.** A Jira delivery failure doesn't block an independently approved Slack announcement for the confirmed PR. If the PR or Epic identity is in doubt, pause both until resolved.

## Announce and hand off

Follow [shared Slack delivery](../_shared/slack.md). Use the Slack `mrkdwn` templates below. Replace the braced fields and preserve the field order, spacing, emphasis, links and closing request.

### Initial announcement

```text
:eyeglasses: *Spec PR Raised : {EPIC_ID} - {short description}*

_PR :_ <{pr_url}|{pr_label}>
_Spec_: <{spec_url}|{spec_label}>
_Epic_: <{epic_url}|{epic_label}>
_Assignee_: {assignee}

*Summary*
{Short description of the Epic and its intended outcome.}

*Important Notes*
• {Decision, outcome or risk the team should pay attention to during review.}
:pray: Please review and merge or discuss/comment any findings so the spec can be updated.
```

### Update in the original thread

Reply once per approved revision. Skip unchanged revisions. Describe only what changed since the last review.

```text
:exclamation: *Spec PR Update : {EPIC_ID} - {short description}*

_PR :_ <{pr_url}|{pr_label}>
_Spec_: <{spec_url}|{spec_label}>
_Epic_: <{epic_url}|{epic_label}>
_Assignee_: {assignee}

*Summary of Change*
{Short description of the change.}

:pray: Please review and merge or discuss/comment any findings so the spec can be updated.
```

### Message details

- Use the canonical key and issue URL from Jira and the PR's short description. Link directly to the PR, the branch-based spec URL above and the Epic. Use readable URL labels without the scheme; shorten the spec path with an ellipsis while keeping the filename.
- For **Important Notes**, rank the PR’s talking points by their impact on the review. Include only the top five, most important first, one bullet per point. If fewer than five apply, include them all without padding.
- Mention the Jira Epic assignee as `<@SLACK_USER_ID>` only when their identity in the configured workspace is confirmed. Otherwise use their plain display name, or `Unassigned` for an unassigned Epic. Never guess a Slack ID or mention someone based on a name match alone.

For updates, compare the send time with the **original announcement's creation timestamp**, not its edit time or latest reply. Set `reply_broadcast=true` only when the elapsed time is **greater than 3,600 seconds**. At exactly one hour or less, use `reply_broadcast=false` (thread only). If the parent timestamp can't be confirmed, pause and ask for the original message link. Crossing the threshold alone never triggers another send.

Report the PR link, Jira comment link or ID and Slack outcome separately, identifying any pending delivery. Ask the user to review with the team and merge the PR when approved. They can bring feedback here or rerun `create-epic-spec` with the same key in a new session.

### Implementation handoff

Before recommending [implementation](../implement-epic/README.md), check the Epic's `drjr-skills:epic` label and compare the actual PR base with the configured [approval branch](../_shared/configuration.md#specs-and-pr-announcements). If the label is missing or unconfirmed, tell the user to confirm eligibility with the team and arrange labeling if appropriate. For a different base, explain that this spec must reach the configured approval branch first. Report unmet prerequisites instead of presenting the Epic as ready. Don't change labels, retarget the PR or block spec publication.

Distinguish approval for review from readiness to implement. Recheck [Jira blockers](../_shared/jira-status.md#interpret-the-mapping) and report any unresolved impediment instead of recommending a start. For a **Blocked** spec, explain what must change and revisit the spec instead of recommending a start. For **Conditionally ready**, identify which steps can proceed and the evidence required before each dependent step. If nothing can start yet, report the prerequisites and wait.

For an eligible Epic, recommend a new [supervised Claude Code or Pi session](../../README.md#epic-implementation-requirements) **after merge into the approval branch**. If the user explicitly wants early implementation from an open proposal into that branch, explain that implementation takes over spec review and later proposal edits won't carry over. Use the [current harness syntax](../_shared/publication.md#hand-off-and-stop) with `implement-epic` and the actual key only if installed. Never merge or start implementation.

For settled choices only, apply the [decision threshold](../_shared/decision-records.md#what-earns-a-record). Use `create-decision-record` with separate permission for qualifying choices, outside the spec PR. A proposal awaiting team agreement isn't a settled decision.
