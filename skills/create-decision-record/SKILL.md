---
name: create-decision-record
description: >-
  Automatically capture a settled, consequential project choice with a non-obvious trade-off during planning, specification or implementation. Ask before recording in interactive work; record qualifying implementation decisions unattended. Delegate all record access.
---

# Create a decision record

Before asking the user, follow the [shared question guidance](../_shared/questions.md).

1. Apply the [decision threshold, isolation and store rules](../_shared/decision-records.md). Stop silently for routine or unresolved choices. Respect the caller's write gates, draft-only mode and any explicit refusal.
2. Use [lookup-decision-records](../lookup-decision-records/SKILL.md) to check whether this choice is already covered, reusing a conclusive answer for the same scope. Cite an existing equivalent instead of proposing a duplicate. If lookup was incomplete or the store is read-only, report the gap and skip the write. Only replace a prior rule when the new choice explicitly overturns it; otherwise flag conflicts without writing.
3. **Planning, specification or other interactive work:** briefly state the choice, why it matters, destination and any replacement. Ask “Should I create a decision record for this?” and wait for an explicit yes. Approval of a plan, spec or Jira write is separate. Skip on refusal; ask again if the choice changes. **Unattended implementation:** record qualifying choices actually made within the approved scope without prompting. Don't turn an unresolved requirement into policy.
4. For each authorized choice, one at a time, start a fresh isolated writer subagent. Limit writes to the selected store. Pass the absolute path to [writer.md](writer.md) without loading it yourself. Instruct it to follow that file and return only the result. Supply the store and authorized directions (including repository root for local writes), choice, scope, decision date (today for a new choice), rationale, alternative, consequences and applicable references. Never send credentials, full configuration or conversation.
5. Report the confirmed path or link, existing match, or specific blocker. Don't read the file, retry uncertain writes blindly or claim a blocked record was saved. Keep this result separate from the outcome of the calling task.
