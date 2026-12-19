# create-decision-record

A decision record answers a future reader's question: **why did we choose this over a plausible alternative?** It can cover product behavior, operations, team practice or technical design. The [three-part test](../_shared/decision-records.md#what-earns-a-record) keeps ordinary changes in the issue or spec.

For example, choosing to honor a customer's opt-out even if a faster cache still says “subscribed” can warrant a record. Updating a second sender to follow that rule doesn't.

No command is required. After confirming a Jira write, the planner asks separately before recording a qualifying decision. Specification work also requires confirmation. Unattended implementation records new qualifying choices without prompting. An isolated writer checks for duplicates and returns a path, not the document.

Records follow a [short template](template.md) and use at most 200 words. The first file is `0001-<short-description>.md`. Each new record takes the next number and includes the decision date. If branches pick the same number, renumber the unpublished record and keep its original date. To change a decision, create a new record that links to the one it replaces.

[View the creation workflow](../../docs/flow_diagrams/create-decision-record.md)
