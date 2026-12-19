# lookup-decision-records

Ask a question in ordinary language:

> If our customer database and email platform disagree, which consent status should the newsletter sender use?

A dedicated read-only subagent searches the [configured store](../setup-drjr-skills/README.md#where-should-decisions-live). It returns the applicable rule, why it matters and where to find it in at most 150 words. If records disagree, it checks for explicit replacements and flags unresolved conflicts. It distinguishes “nothing matched” from “couldn't check.”

Both planners run this lookup automatically after Jira discovery. The calling session doesn't open records, even for follow-up questions. Without isolated subagents, lookup stops instead of importing the records into the conversation.

[View the lookup workflow](../../docs/flow_diagrams/lookup-decision-records.md)
