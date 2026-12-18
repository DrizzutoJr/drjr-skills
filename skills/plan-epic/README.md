# plan-epic

Use `plan-epic` when the team needs to review the design before implementation begins. The result is a Jira Epic that gives you and a fresh agent enough context to draft the specification together. It doesn't create child Tasks.

If reviewing the implementation PR is enough, use [`plan-task`](../plan-task/README.md) instead.

## Run the skill

[Install the suite](../../README.md#installation) and [configure the repository](../../docs/configuration.md) you're planning for. Start the skill explicitly with the command for your harness:

- Claude Code: `/drjr:plan-epic`
- Codex: `$drjr:plan-epic`
- Pi: `/skill:plan-epic`

The examples below use Claude Code syntax. In Codex or Pi, replace the command and keep the rest of the prompt.

### Start a new Epic

Describe the problem, who it affects and what you'd like to change. Mention constraints you already know. You don't need to write a Jira title or settle the technical design first.

```text
/drjr:plan-epic We need employees to sign in with their company username
and password. After their first successful sign-in, create an application
account if they don't already have one. Today an administrator has to
set up each account by hand, which delays onboarding.
```

### Refine an existing Epic

A Jira key or URL is enough. Only Epics in the configured project's **To Do** status category can be updated.

```text
/drjr:plan-epic HOM-123
```

The skill reads the Epic and relevant comments. If you provide only the reference, it summarizes its understanding and asks what to add, change or clarify. For example:

> HOM-123 covers new employees signing in for the first time. Should existing employees also be able to sign in with their company credentials?

## What happens next

The skill checks Jira for overlapping work first. It then investigates current capabilities, constraints and relevant discussions. It asks about decisions that affect the initiative and leaves detailed design for the specification.

Review the complete [Epic draft](examples.md) and proposed Jira fields. You can request changes before approving publication. The [Epic template](template.md) shows what each section covers.

After publication, keep the Jira key and start a **new session** for the specification. The planned `create-epic-spec` skill will use that key to begin the design conversation.
