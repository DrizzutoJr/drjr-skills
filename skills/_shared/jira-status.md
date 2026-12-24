# Jira lifecycle

## Read the workflow

Use the approved Jira reader for the [verified site and project ID](configuration.md#resource-identity). Read statuses scoped to the project and each requested type:

- **Atlassian MCP v2:** Check `discover`, then `executeRead` with `name: "listJiraStatuses"`, the configured `cloudId` and `inputs: {mode: "project", projectKey: "<verified key>", issueType: "Epic"}`. Repeat with `"Task"`. Never substitute site-wide mode.
- **Jira Cloud REST or equivalent:** `GET /rest/api/3/project/{projectId}/statuses`, selecting the exact type ID from the grouped results.

Verify scope against the project and type metadata. Require status ID, name and `statusCategory.key`: `new` (To Do), `indeterminate` (In Progress) or `done` (Done). Follow pagination. Only a complete result can establish absence. A missing type, partial result, denied access or unsupported operation means **unknown** for that type. Board columns, site-wide statuses, issues, create metadata and one issue's transitions don't establish a workflow. If necessary, give the user the scoped read URL and ask for the relevant portions or another approved reader. Never create or move an issue for discovery.

## Interpret the mapping

Use `## Jira Statuses` from the consuming repository's `docs/agents/drjr.md` for this project and issue type. Choose the logical state from evidence, **then** look up its destination. Names below are examples, not lookups.

- `needs-planning` — Human Needed. Intake, incomplete requirements, Epic design or awaiting spec approval. `plan-epic` stops here; it cannot declare implementation readiness.
- `blocked` — Not Ready. Work is defined but a prerequisite prevents starting. Name the obstacle, affected work, evidence and what would clear it. Keep these in the plan/spec and approved communications even without Jira access. Don't use for ordinary review, future dependencies that don't prevent starting, a readiness rating alone or a tool outage.
- `ready` — Ready. An agent can start normally, with a complete published Task or the current approved Epic spec on the approval branch, required eligibility labels, no outstanding planning decision, no unresolved start dependency and no existing implementation. A later prerequisite can remain conditional. A human moving a card doesn't waive any checks.
- `implementing` — In Progress. A run owns implementation, including validation, remediation, verification, human waits and amendments. A paused or interrupted run is still owned. Never send it to a pre-start queue because an agent reports **Blocked**.
- `in-review` — Review. The exact verified implementation PR is ready for human review, not just a draft. Spec PRs never enter this state.
- `done` — Done. Verified delivery or explicitly cancelled work, distinguished by Resolution where supported. Neither opening a PR nor finishing engineering is delivery.

Several logical states can share a status. Use the issue, spec, actual prerequisites, labels, worktrees and PRs to distinguish them. A shared To Do status alone proves neither readiness nor a blocker. A pre-start block in `indeterminate` isn't commencement: retain planning edit restrictions, allow spec investigation after [existing work checks](existing-work.md) and never start engineering through an unresolved impediment. Conflicting evidence requires reconciliation, not a guessed move. Unmapped or opted-out projects keep their existing gates and manual status management.

## Reassess a prerequisite

On a focused `plan-task` or `create-epic-spec` request, verify the supplied evidence, every remaining start dependency, and current issue, plan/spec, approval and implementation state. Preserve unchanged decisions and review results for the same revision. If content must change, follow normal publication and review first. A removed blocker doesn't approve a proposal. For an unchanged, complete Task or approved spec, reconcile to `ready` only when all start gates pass. A current open spec goes back to `needs-planning` if only approval remains. Stay `blocked` if another prerequisite prevents starting; report unknowns without moving. Humans can also reconcile manually. Don't poll dependencies or start implementation.

## Apply one event

Only the lead agent acts, never setup, researchers or workers. Respect read-only, preview, draft-only and local-only limits. Configuration is not write permission. Require a permitted Jira transition method plus authorization for this event:

- **Routine:** Include the proposed outcome and reason in the existing planning or spec publication approval. Explicit reassessment requests authorize a status-only reconciliation. Implementation invocation covers commencement and verified review handoff. No second prompt for these events. The optional [merge rules](jira-merge.md) handle asynchronous merges, not the session.
- **Exceptional:** Require a separate explicit decision for an override, reopening, regression to earlier work, ambiguous disposition or [discard](#discard-an-implementation). Show valid choices, consequences and the exact proposed move; wait. Never substitute an alternative silently. Approval cannot waive safety, scope or permission checks.

1. Refresh the target by ID and key, configured site, project, type, labels, status, resolution, ownership and event evidence. Compare with the expected source and authorized outcome. Stop on competing work, a terminal source, unrecognized status or unexpected drift. For a new issue read Jira's actual initial status; don't assume the default or bundle a guessed transition into creation.
2. [Read the workflow](#read-the-workflow) again. Validate source and destination IDs, names and categories against the type map. If the destination is already current, **no transition** — report the logical result, preserving any required evidence or merge handoff. A missing, disabled, stale or ambiguous mapping never authorizes a move.
3. Read live transitions for this actor and issue, including required fields (v2: `executeRead` → `listJiraIssueTransitions`, `inputs: {issueIdOrKey: "<key>"}`). If destination IDs are omitted, also call `getJiraIssue` with `expand: "transitions"` and join by transition ID to recover `to.id`. Stop on disagreement. Compare destination **status IDs**, not action names: a transition called To Do could lead to Not Ready. Require one permitted direct route, caller availability (`isAvailable: true` or equivalent), satisfied conditions and no other edits except an explicitly agreed resolution. Check permissions where exposed. Never chain moves or edit the status field.
4. Immediately before acting, repeat the reads if interrupted, awaiting approval or evidence changed. Reassess any change. Execute the verified live transition ID once, then read the same issue back and verify status and applicable resolution. Reconcile uncertain results by reading, never blind retry. Never repeat issue creation, comments, engineering or PR delivery to repair a status.

If any check fails, leave status unchanged and report the actual state, intended state and manual action separately from confirmed work. Preserve independent deliveries. Don't advertise readiness when eligibility is uncertain. If an active merge handoff could act on obsolete evidence, [invalidate it first](jira-merge.md#invalidate-before-changing-eligibility).

## Discard an implementation

Only on explicit request. Confirm ownership, stop and account for all writers, checkpoint and preserve work, and reconcile open PRs, amendments, branches and lifecycle labels with the user. Obtain explicit approval for the exact disposition and any cleanup; never infer discard from a closed PR, missing worker or rejected amendment. Don't delete work, overwrite branches or restart automatically.

- Cancel → `done` with a cancellation resolution, never successful delivery.
- Retry from scratch with valid prerequisites → `ready`.
- A prerequisite prevents restarting → `blocked`, with evidence and resolution criteria.
- Requirements or spec need rework → `needs-planning`.

Invalidate any merge handoff first. Record the stopped run and checkpoint in approved communications. Require confirmed retirement of active ownership and review signals before releasing the issue. Preserve type labels. If safe retirement, required resolution or the destination can't be established, leave it for manual reconciliation. A future start must still resolve existing refs and PRs; never overwrite them.
