# add-external-resource

During [setup](../setup-drjr-skills/README.md), each yes to the resource prompt runs this skill for one source, then returns you to setup. You can also register a source directly or accept an offer after another task.

## Mention a resource during a task

> Summarize the decision in the #platform-engineering thread about log retention.

The agent gives you the summary first, then asks whether to add the thread to this repository's research sources. You can say “Yes, check it for changes to log retention” or decline. A mention alone never authorizes registration.

## Register a resource directly

- Claude Code: `/drjr:add-external-resource`
- Codex: `$drjr:add-external-resource`
- Pi: `/skill:add-external-resource`

For example, register a Slack channel with different rules for Epics and Tasks:

```text
/drjr:add-external-resource Add #platform-engineering on Slack for shared
infrastructure decisions. Check it for every Epic and only for Tasks
that affect shared services. Read replies for changes to the decision.
```

Or start with a specific location:

```text
/drjr:add-external-resource https://docs.example.com/identity/
```

## What happens next

[View the add-external-resource workflow diagram](../../docs/flow_diagrams/add-external-resource.md)

A direct request or a “yes” starts registration without another confirmation.

1. The agent checks for duplicates and verifies read access to the specific resource. If it already read that resource in this session, it reuses the result. If it can't confirm access, it leaves the file unchanged.
2. It asks for missing details, such as when to consult the source. For the link above, you might answer, “Check for sign-in or provisioning changes. Match the deployed version.”
3. It saves the [Research Sources entry](../../docs/configuration.md) in `docs/agents/drjr.md` and reports what it added. Changing an existing entry requires separate approval.
