# plan-task

Use `plan-task` when an agent can implement the change directly and the team only needs to review the implementation PR. The result is a self-contained Jira Task with acceptance criteria and a way to verify the change. No separate specification is required.

Repeating one agreed change across many services can still be a Task. If the team needs to review the design first, use [`plan-epic`](../plan-epic/README.md) instead.

## Run the skill

[Install the suite](../../README.md#installation) and [configure the repository](../../docs/configuration.md) you're planning for. Start the skill explicitly with the command for your harness:

- Claude Code: `/drjr:plan-task`
- Codex: `$drjr:plan-task`
- Pi: `/skill:plan-task`

The examples below use Claude Code syntax. In Codex or Pi, replace the command and keep the rest of the prompt.

### Start a new Task

Explain what happens today, what should change and what should stay the same. Include the reason if you know it. You don't need to write the acceptance criteria yourself.

```text
/drjr:plan-task We keep development logs for 30 days, but engineers often
need logs from the previous release to investigate regressions. Increase
retention to 90 days in development. Leave staging and production alone.
```

### Refine an existing Task

A Jira key or URL is enough. Only Tasks in the configured project's **To Do** status category can be updated.

```text
/drjr:plan-task https://example.atlassian.net/browse/HOM-456
```

The skill reads the Task and relevant comments. If you provide only the reference, it summarizes its understanding and asks what to add, change or clarify. For example:

> HOM-456 proposes keeping development logs for 90 days. Should that include audit logs, or only application logs?

## What happens next

The skill checks Jira for overlapping work first. It then investigates the affected code, existing patterns and verification options. If the requirements are already clear, it can go straight to a draft.

Review the complete [Task draft](examples.md) and proposed Jira fields. Check that the acceptance criteria describe the result you want and that verification would demonstrate it. You can request changes before approving publication. The [Task template](template.md) shows what each section covers.

After publication, keep the Jira key and start a **new session** for implementation. The planned `implement-task` skill will use that key to begin work.
