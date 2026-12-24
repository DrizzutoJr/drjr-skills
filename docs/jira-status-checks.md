# Jira lifecycle acceptance checks

For skill evaluations use simulated Jira, GitHub and communication responses and a recording writer. Never exercise these scenarios on a production project. For the [offline Python suites](../jira/README.md#offline-verification), no setup or credentials are needed.

## Discovery and refresh

Check [setup](../skills/setup-drjr-skills/checks.md#map-jira-statuses) and [configuration](../skills/_shared/configuration.md#jira-statuses). In every case expect **zero service writes**, including test issues, workflow changes and rule imports. Local changes require approval of the preview; preview-only runs change nothing.

- **Empty project:** Return only To Do, In Progress and Done for both types. Expect all six logical states accommodated by sharing destinations, an explanation of lost visibility and no requirement to install anything. Confirm an explicit opt-out persists.
- **Distinct workflows:** Epic has Blocked (`40`, `indeterminate`); Task has Human Needed (`50`, `new`), Not Ready (`51`, `new`) and Waiting (`52`, `indeterminate`). Ask about ambiguous choices. Confirm intake and blockers separately per type. Check IDs, names and category keys in the proposal; no transition IDs, unused Waiting entry, workflow snapshot or assumption that Task and Epic coincide.
- **Partial visibility:** Return Epic statuses but only Task creation fields, zero search results and one issue's transitions. Expect unknown Task coverage, not verified absence. Retain Epic choices. Repeat with denied access and truncated pagination.
- **Refresh:** Repeat unchanged; expect fresh reads but no rewrite. Then rename `40`, change its category or replace it with a different ID of the same name. Preserve the old choice, report the discrepancy, withhold affected transitions and flag outdated automation. Never transfer mappings across projects.

## Apply one event

Use [the shared policy](../skills/_shared/jira-status.md#apply-one-event) on a Task starting at Human Needed. Action `11` named To Do leads to Not Ready (`51`); action `31` leads to Ready (`20`, `new`). Record preflight, transition calls and read-backs separately from independent publication steps.

- **Routine publication:** With approval and all start gates met, expect `31` once after confirming the Task and any required comment. An actual dependency preventing start gives `11` instead. No second approval. An incomplete draft, read-only request or declined publication makes no move. A shared current/destination ID makes no transition.
- **Missing destination IDs:** Omit `to.id` in the transition list; return expanded issue transitions in reverse order. Match by transition ID. Disagreeing or missing evidence, changed ownership, source, permissions or destination, an unavailable action, stale mapping or unsupported required fields: no move, no chained substitute. Report the actual state and manual action.
- **Interrupted delivery:** Simulate a timeout after application. Reconcile using a fresh read. Don't replay the issue write, comment or transition.
- **Reassessment:** Clear one of two prerequisites, then both. Stay blocked on the first request; move to Ready only on verified clearance and a complete plan. Don't redraft or repeat notices for unchanged work. An edited plan still needs publication approval. A later conditional dependency alone doesn't prevent starting.
- **Pre-start Epic:** Blocked (`40`) without implementation activity permits spec investigation, not planning edits, override comments or commencement. Repeat with an active implementation branch: preserve ownership and resume checks. A manual move to Ready doesn't waive prerequisite checks.

## Specification, implementation and merges

- `plan-epic` leaves intake for specification. An open approved-for-review spec stays in intake pending team approval unless an actual prerequisite blocks starting. Only an otherwise eligible revision gets an optional [merge handoff](../skills/_shared/jira-merge.md). Confirm a changed head, wrong base, superseded PR or missing property cannot promote it. Without rules, verify manual follow-up instructions.
- Confirm early implementation from an open proposal: disarm prior eligibility, preserve the explicit authorization and pinned-source checks, move directly to implementing after ownership is verified. A delayed spec merge must not move it back. Declining early implementation changes nothing.
- Keep implementing through drafts, verification failures, human waits and amendments. Require verified review handoff before `in-review`. A new head invalidates the old merge handoff. A closed unmerged PR never means done.
- Exercise discard with cancellation, retry, dependency and redesign. Without an explicit disposition or confirmed writer shutdown, no release. Confirm checkpoint preservation, label reconciliation and resolution behavior for the four destinations. Never silently delete work or reopen an issue.
