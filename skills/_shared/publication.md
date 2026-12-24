# Publish one approved Jira issue

Enter only after the target, duplicate and existing work checks have succeeded. Use the invoking skill's type, label and next skill. No Jira writes before approval.

## Prepare metadata

- **Assignee:** Try to identify the authenticated Jira user. Propose them for a new or unassigned issue if known. If someone else is assigned, explicitly ask whether to keep the assignee or reassign to the current user. Never silently transfer ownership. If identity can't be verified, omit assignment and disclose that in the preview.
- **Labels:** Add the skill's label once and preserve every existing label. Prefer an additive operation.
- **Due date:** Only add or update for an explicit, unambiguous user-supplied date. Never solicit, infer or clear a due date. Omit the field when unchanged.
- Leave other fields, existing comments, attachments and relationships untouched. If the integration requires unsupported changes, explain the blocker rather than guessing.
- **Task override only:** For a [new override reason](planning.md#decide-when-the-team-should-review), check comment access and preview “Task instead of Epic — {engineer's reason for deferring alignment to implementation PR review}”. Include posting it in the approval request. If posting isn't permitted, ask the engineer to add it themselves once the Task exists.

## Approve the complete draft

Show the proposed action, project, type, target key if updating, title, full rendered description, assignee, labels and due date or unchanged state. Highlight material changes on updates. Ask explicitly whether to **create or update this issue in Jira**. Wait. Agreement on a recommendation isn't publication approval. If the proposal changes, show it in full again and obtain approval for the revised version.

## Write and confirm

Immediately before creating or updating, refresh the [existing work checks](existing-work.md) using fresh read-only investigators for discovery. For updates, re-fetch the target directly and recheck eligibility, including project, type, labels and `To Do` status category (`new`). Stop if ineligible or uncertain. Reconcile concurrent changes that affect the proposal and get fresh approval. Use conditional writes when supported. Apply only approved changes; preserve unrelated edits and never replace all metadata.

Confirm the saved fields with Jira. On failure, keep the draft in chat, distinguish confirmed changes from remaining work and offer a retry. If the result is uncertain, look up the target or search for a possible creation before retrying. If still uncertain, stop rather than risk a duplicate. Don't report success or hand off without confirmation.

For an approved override, confirm the issue first. Before each attempt, check relevant comments for the same rationale and scope. Reuse a confirmed match; don't post if delivery is uncertain.

Immediately before posting an override comment, **including every retry**, re-fetch the Task and [recheck eligibility](planning.md#identify-the-project-and-target): configured project, exact Task type, compatible labels and `To Do` category (`new`). If ineligible or uncertain, stop without posting. If the scope or rationale changed, get fresh approval. Otherwise append once and verify the saved comment.

Report the confirmed issue key and any pending comment separately. Retry **only** the comment, never the issue write. Don't hand off until confirmed.

## Check for lasting decisions

After confirming the Jira write and before handoff, apply the [decision threshold](decision-records.md#what-earns-a-record) to choices settled during planning. Skip any choice whose duplicate check remains incomplete, without prompting or delaying handoff. For each remaining qualifying choice, automatically run [create-decision-record](../create-decision-record/SKILL.md) with the confirmed issue reference. Ask for separate approval through that skill, even if no interview was needed. Don't prompt for routine work or existing decisions. A declined or blocked record doesn't undo publication or require another Jira write.

## Hand off and stop

Apply [reusable feedback](planning.md#remember-reusable-feedback) if applicable. Return the confirmed linked key and title. Tell the user to start a **new session** with the next skill and key. Use the current harness syntax: Claude Code `/drjr:<skill> KEY` or Pi `/skill:<skill> KEY`. If the skill isn't installed, identify it as the intended next step, not an available command. Never run it yourself.
