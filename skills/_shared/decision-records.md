# Decision records

## Keep records out of the caller

During planning, specification and implementation, automatically use [lookup-decision-records](../lookup-decision-records/SKILL.md) for a concrete question before committing to an approach. Repeat for new constraints, not for facts already established. Respect the calling workflow's research gates.

Only dedicated decision subagents may search, read, write or verify records. Exclude the store from ordinary searches, diffs, linked-document reads and research assignments. Use the returned answer and cite the stable reference; never follow it inline. Pass only the relevant constraint and reference into issues, specs and handoffs. If isolation is unavailable, report the blocker rather than doing the work in the main session.

## Resolve one store

Read `## Decision Records` in the consuming repository's `docs/agents/drjr.md`. Only if the section is absent, use `docs/decisions` relative to that repository root. An empty section means setup deferred the choice; treat the store as unresolved. For `Access: Local`, resolve `Location` inside that root, checking symlinks. For external access, use only the specified `Location` and the named system's directions. Missing or read-only `Write` instructions block external creation, not lookup. If the store is ambiguous, invalid or inaccessible, report an incomplete lookup and skip record writes. This blocks record access, not planning. Never fall back to another store.

## What earns a record?

Automatically use [create-decision-record](../create-decision-record/SKILL.md) only when **all three** are true:

1. **Settled and durable:** a real choice has been made that future work beyond this issue must respect.
2. **Consequential:** reversing or unknowingly violating it would cost meaningful rework, break a commitment or create material risk.
3. **Non-obvious rationale:** a plausible alternative was rejected for a reason future readers couldn't readily recover from code, tests or ordinary project documentation.

For example, deciding which system owns customer consent when sources disagree can qualify. Wiring another endpoint to the agreed owner doesn't. Product semantics, operational policy and team practices count as much as architecture. Skip proposals, routine fixes, temporary workarounds, task checklists and restatements of existing rules. When in doubt, leave it in the issue or spec.
