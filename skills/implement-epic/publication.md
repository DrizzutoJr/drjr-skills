# Publish one Epic implementation

The orchestrator owns these actions. Use the templates below with verified identities, UTC times, clickable audience-safe links and actual revisions. Adapt markup to the target service; disable unwanted mentions and unfurls. Replace placeholders; omit absent optional lines. Don't expose private thread links, credentials, raw transcripts or decision contents. Preserve unrelated edits, labels and comments. Report lifecycle delivery separately. [Pauses](blockers.md#jira-status) do not change status.

**Before every write**, confirm the target repository, branch, Epic and recipient as applicable. Check the relevant service for this implementation, event and revision using existing PRs, paginated Jira comments or Slack history. Never use a failed read as evidence of absence. Verify the result by returned IDs, links and remote state. Reuse confirmed deliveries. If delivery is uncertain, reconcile before retrying; if still uncertain, report the blocker rather than risk duplication. Keep independent delivery outcomes separate. Don't roll back successful actions or repeat engineering work for a delivery failure.

## Commencement

Post one Jira comment and use the same message as the root of a private Slack conversation thread with the initiating user. Include the source PR when applicable and link the spec at the **pinned commit**.

> 🚀 **Epic implementation started — {key and title}**\
> **Started:** {time} by {initiator}\
> **Repository:** {repo link} · **Epic:** {issue link}\
> **Source:** {source branch and SHA link} · **Implementation:** {branch link}\
> **Specification:** {spec link} · {Merged | Unmerged — authorized by initiator, proposal PR link}

## Private thread

One active thread per implementation and user. Find the root by Epic, repository and implementation branch; reply using its parent timestamp. Reuse it on confirmed resume. For a different user or confirmed missing root, start a private resumption thread for the current user without forwarding private history. Append the resumption notice on Jira too. Use the configured Slack sender, verify the recipient, parent and delivery, and suppress link previews.

- **Resume:** 🔄 **Implementation resumed — {key}** · {time} by {user} · {branch or PR link} · {next step}
- **Progress:** {phase} · {elapsed} — **Completed:** {change since last report or no change}. **Now:** {active work}. **Remaining:** {next milestone}. **Blockers:** {none or issue and action needed}.
- **Draft:** 🔍 **{draft PR link} opened** — Automated reviews starting for {key}.
- **Amendment merged:** ✅ **{amendment PR link} merged** — Resuming {key} against {spec revision link}.

Send important events immediately, not individual tool logs. Use the progress format for milestones. Report observed progress or inactivity honestly, without invented percentages or estimates. For **amendment requests and completion**, also surface the reply in the DM conversation using native broadcast where supported. If unavailable, use one authorized direct notice linking to the reply. Never duplicate a successful broadcast. No routine progress messages while waiting on a person.

## Blockers

Post to the Epic and private thread for amendments, rejected changes needing direction or fundamental blockers. Use links appropriate to the audience.

> ⚠️ **{Specification amendment required | Direction needed | Specification redesign required} — {key}**\
> **Requirement:** {reference and outcome}\
> **Blocker:** {obstacle and evidence}\
> **Proposed change:** {resolution and impact}\
> **Action needed:** {review and merge amendment PR link | decision needed | revisit spec}\
> **Implementation:** {paused | stopped with checkpoint link}

## Implementation PR

Push the clean validated commit without overwriting remote changes. Target the configured approval branch. Match existing PRs by repository, exact head branch, base and Epic. Stop if the base has changed or conflicts with an existing PR. Create only if absent. Require an open **draft** at that SHA; resolve any conflict, unexpected closure or ambiguous creation before proceeding. Announce the draft privately once. Keep it a draft through all remediation. Always use this drjr template rather than repository templates; update it in place for handoff.

**Title:** `(epic)<EPIC_ID> : <short outcome>`

```markdown
## Summary
{What changed and why}

## Jira Epic
[{key}]({issue URL})

## Specification
[{filename}]({spec URL on the implementation branch})
{If consolidated: This PR includes the unmerged spec from {proposal link}. Review both the specification and implementation.}

## Key changes
{Changes by functional area}

## Implementation decisions
{Consequential choices, reasons and stable references}

## Testing
{Tests added or changed and confirmed outcomes; distinguish anything not yet run. Disclose any model fallback, requested vs actual, without claiming cross-vendor review.}

## Verification
{Group by procedure ID. For each required outcome include its requirement ID, observed result and audience-safe evidence reference or pending status. Use section references for legacy specs.}

## Review focus
{Specific risks, trade-offs and areas needing human attention}
```

For an unmerged source, verify that the draft contains the authorized spec including any merged amendments and links to the right proposal. Check only the proposal's identity and administrative state. If still open, comment once, then close **without merging** and confirm closure. Don't sync its later revisions, read feedback or delete its branch. If already closed, don't reopen it.

> The specification for {Epic link} is included in {implementation PR link}. This proposal is superseded. Please review the specification and implementation together there.

## Hand off

For the confirmed verified SHA, complete these actions in order. Recheck the open PR's identity, base, head and expected draft or ready state before the ready transition and each delivery. On an unexpected change, stop delivery and [recover the interrupted handoff](#recover-an-interrupted-handoff). Never certify another revision.

1. Refresh the description. Mark the same draft ready for human review and confirm its state and verified SHA. Don't wait for CI.
2. In one Jira label update where possible, remove `drjr-skills:epic-started` and add `drjr-skills:epic-review-ready`. Preserve `drjr-skills:epic` and all other labels. Confirm the result.
3. [Apply `in-review`](../_shared/jira-status.md#apply-one-event) under invocation authority. On confirmation, [arm the implementation merge handoff](../_shared/jira-merge.md#arm-one-revision) if configured. Report any manual follow-up at exit. Append the **completion** comment to Jira.
4. Publish one **announcement** in the configured Slack approval channel using [shared Slack delivery](../_shared/slack.md). Only the implementation PR goes there, never progress or amendment requests. Invocation authorizes this template and destination; no additional preview or approval.
5. Send **completion** in the private thread with DM visibility.
6. Remove only workflow-owned worktrees confirmed clean, fully preserved remotely and no longer used by any agent. Keep the remote implementation branch and PR. Leave unsafe or ambiguous worktrees intact and report them. Return the Epic and PR links, confirmed delivery, any model fallback and outstanding cleanup. End before human review.

**Completion**

> ✅ **Implementation complete — {key and title}** · {time}\
> **Ready for human review:** {PR link} · {verified SHA link}\
> **Epic:** {issue link} · **Specification:** {spec link}

**Announcement**

> 👀 **Epic PR ready for review — {key and title}**\
> {short outcome and review focus; flag an included unapproved specification}\
> **PR:** {PR link} · **Spec:** {spec link} · **Epic:** {issue link}

## Recover an interrupted handoff

Apply only until the final completion notice is confirmed, including on pickup. If only cleanup remains, check cleanup safety without reopening work. Confirm the same open PR, repository, branches and last verified SHA. If ownership, prior delivery or current state is uncertain, or someone else changed PR state, preserve work and ask for direction.

- **Same verified head:** resume at the first unconfirmed action. If already ready, check receipts and finish only missing deliveries and safe cleanup. Don't repeat engineering for a delivery failure.
- **Head changed before handoff finished:** report the partial delivery and both SHAs. Stop announcements and cleanup. [Invalidate the obsolete handoff](../_shared/jira-merge.md#invalidate-before-changing-eligibility) before changing review state. If this run marked the PR ready and it is still ready, convert that same PR back to draft when authorized. Confirm draft state and current head before proceeding. If conversion is unavailable, unauthorized or unsafe, request human intervention and wait. Never open a replacement PR.
- **Changed head confirmed in draft:** restore `drjr-skills:epic-started` in place of `drjr-skills:epic-review-ready` if this run advanced the labels. Preserve other labels and confirm the result. For a return from human review to `implementing`, confirm the exceptional regression with the user and [reconcile status](../_shared/jira-status.md#apply-one-event). Reconcile the owned checkout with the new head without discarding work. Require a clean matching HEAD and unchanged authoritative spec; stop on unexpected spec edits. Resume at [validation](SKILL.md#3-validate-and-open-one-draft), then repeat exact-head reviews and verification before marking ready again. Reconcile prior deliveries; don't duplicate the channel announcement or treat an old SHA's completion as proof for the new one.
