# plan-epic

Use `plan-epic` when your team needs to agree on an approach before work begins. The Jira Epic captures what you want to accomplish and why, so you and an agent can write a specification for the team to review.

If review can wait for the implementation PR, consider [a Task](../plan-task/README.md). The planner uses [repository guidance and the decision at stake](../_shared/planning.md#decide-when-the-team-should-review) to recommend a path. You choose.

## Run the skill

- Claude Code: `/drjr:plan-epic`
- Pi: `/skill:plan-epic`

The examples below use Claude Code syntax. In Pi, replace the command and keep the rest of the prompt.

### Start a new Epic

Describe the problem, who it affects and what you'd like to change. Mention constraints you already know. You don't need to write a Jira title or settle the technical design first.

```text
/drjr:plan-epic We need employees to sign in with their company username
and password. After their first successful sign-in, create an application
account if they don't already have one. Today an administrator has to
set up each account by hand, which delays onboarding.
```

### Refine an existing Epic

A Jira key or URL is enough. Only Epics in the configured project's **To Do** status category can have their planning fields updated. Publication normally leaves the Epic in the mapped intake state (Human Needed). Use `create-epic-spec` to reassess Epic blockers. A pre-start block in In Progress still prevents planning edits.

```text
/drjr:plan-epic HOM-123
```

If you provide only the key or URL, the skill reads the Epic and its comments, then asks:

> What would you like to change?

You can also describe the change alongside the key or URL.

## What happens next

[View the plan-epic workflow diagram](../../docs/flow_diagrams/plan-epic.md)

The skill checks Jira for overlap first, then looks for [existing work](../_shared/existing-work.md) before planning or publishing. Conflicting labels, an existing spec or an open proposal can change the next step. If implementation is underway or already delivered, the skill points you to that work instead of replanning it, even if Jira still says **To Do**.

Once any overlap is resolved, the skill investigates current capabilities, constraints and relevant discussions. It asks about decisions that affect the initiative and leaves detailed design for the specification.

Review the complete [Epic draft](examples.md) and proposed Jira fields. You can request changes before approving publication. The [Epic template](template.md) shows what each section covers.

A [decision lookup](../lookup-decision-records/README.md) runs automatically during research. After publication, the planner asks separately before [recording a lasting choice](../create-decision-record/README.md). Declining leaves the published Epic intact.

Keep the Jira key and start a **new session** with [`create-epic-spec`](../create-epic-spec/README.md) and that key to begin the design conversation.
