# plan-task

Use `plan-task` when the work can begin without a team discussion about the approach. It creates a self-contained Jira Task that `implement-task` can use to make and verify the change without a separate specification or access to your planning conversation.

If the planner recommends [an Epic](../plan-epic/README.md), you can still choose a Task. Explain why review can wait for the implementation PR. You'll see your reason as a proposed Jira comment before publication. This isn't a review exclusion.

## Run the skill

- Claude Code: `/drjr:plan-task`
- Pi: `/skill:plan-task`

The examples below use Claude Code syntax. In Pi, replace the command and keep the rest of the prompt.

### Start a new Task

Explain what happens today, what should change and what should stay the same. Include the reason if you know it. You don't need to write the acceptance criteria yourself.

```text
/drjr:plan-task We keep development logs for 30 days, but engineers often
need logs from the previous release to investigate regressions. Increase
retention to 90 days in development. Leave staging and production alone.
```

### Refine an existing Task

A Jira key or URL is enough. Only Tasks in the configured project's **To Do** status category can have their planning fields updated. Publication includes the mapped Ready or Not Ready outcome. To [reassess](../_shared/planning.md#handle-a-blocker) without replanning, give the Task key and evidence that a prerequisite has cleared. A pre-start block in In Progress still prevents planning edits.

```text
/drjr:plan-task https://example.atlassian.net/browse/HOM-456
```

If you provide only the key or URL, the skill reads the Task and its comments, then asks:

> What would you like to change?

You can also describe the change alongside the key or URL.

## Implementation PR reviews

All [registered reviews](../create-review-skill/README.md) apply by default. To skip one for this Task, give its name and a short reason, e.g. “Skip review-local because the local reviewer is offline.” Check the **Review Exclusions** section in the draft. Other Tasks and project settings are unaffected.

## What happens next

[View the plan-task workflow diagram](../../docs/flow_diagrams/plan-task.md)

The skill checks Jira for overlap first, then looks for [existing work](../_shared/existing-work.md) before planning or publishing. Conflicting labels, an existing spec or an open proposal can change the next step. If implementation is underway or already delivered, the skill points you to that work instead of replanning it, even if Jira still says **To Do**.

Once any overlap is resolved, the skill investigates the affected code, existing patterns and verification options. If the requirements are already clear, it can go straight to a draft.

Review the complete [Task draft](examples.md) and proposed Jira fields. Check each acceptance criterion's ID, pass and fail conditions and evidence. **Open Details** lists only implementation choices you delegate. Settle product, security and user-visible behavior now. You can request changes before approving publication. The [Task template](template.md) shows what each section covers.

A [decision lookup](../lookup-decision-records/README.md) runs automatically during research. After publication, the planner asks separately before [recording a lasting choice](../create-decision-record/README.md). Declining leaves the published Task intact.

Keep the Jira key. Once start prerequisites are satisfied, start a **new session** for implementation. The planned `implement-task` skill will use that key to begin work.
