# implement-epic

Turn one Jira Epic into a verified PR ready for human review in the current repository. [View the workflow](../../docs/flow_diagrams/implement-epic.md).

## Run

Complete [setup](../../README.md#setup), including the approval branch, implementation branch pattern, write access and [harness requirements](../../README.md#epic-implementation-requirements). Keep the session open.

- Claude Code: `/drjr:implement-epic HOM-123`
- Pi: `/skill:implement-epic HOM-123`

A Jira issue URL on the configured site also works. Use a fresh session. The issue must be an Epic in the configured project with the `drjr-skills:epic` label. Invocation authorizes scoped Git pushes and PRs, Jira labels and comments, private Slack updates and the final channel announcement. The agent won't merge, deploy or monitor CI. Invocation covers the configured In Progress and Review transitions and optional merge handoff. Human waits stay In Progress; [discarding implementation](../_shared/jira-status.md#discard-an-implementation) requires a separate decision. A blocked Epic in Jira's In Progress category isn't proof an implementation has started.

## What instructions do subagents receive?

The [dispatch template](SKILL.md#dispatch-phase-agents) pairs [shared rules](agents/shared.md) with one role prompt: [implementation](agents/implementation.md), [validation](agents/validation.md), [review](agents/review.md), [verification](agents/verification.md), [investigation](agents/investigation.md) or [amendment](agents/amendment.md). Pstack workers, registered reviews and decision-record skills keep their own instructions.

The orchestrator checks the owner's worktree and native pstack loading before automatically authorizing engineering. Both harnesses require a separate trail reviewer.

- [Claude Code](harnesses/claude-code.md) uses the official plugin's read-and-follow instructions and native nested agents. If the plugin maps a non-Claude reviewer to the session model, the workflow discloses that same-vendor fallback.
- [Pi](harnesses/pi.md) requires an independent RPC owner, verified `/skill:poteto-mode` activation and actual cross-vendor review. Reading the skill alone isn't sufficient. See the [dispatch experiments](../../docs/research/poteto-mode-dispatch.md).

## Which spec will it use?

Implementation PRs target **Pull Requests → Approval branch** in `docs/agents/drjr.md`. There is no fallback. Normally the agent starts from that remote branch using the spec at `docs/specs/HOM-123.md` by default. If only an open proposal into that branch exists, it asks before starting from that PR. To authorize it up front:

```text
/skill:implement-epic HOM-123 The spec is currently in a PR and not approved by the team.
```

That choice includes the spec in the implementation PR for joint review. Once work starts, changes and feedback on the old proposal won't carry over. The agent closes the superseded proposal without merging once the draft contains the spec.

## What happens next?

The agent checks relevant changes since the spec's research baseline. Unrelated changes don't trigger a new spec review. Implementation follows mandatory prerequisites, not ID order. The PR ties verification evidence to the required outcomes, including testing decisions.

The agent creates a separate worktree and branch (default `HOM-123/implementation`), comments on the Epic and starts one private Slack thread. Expect progress every 30 minutes while work is active. The first independent completeness check precedes the draft PR. [Registered reviews](../create-review-skill/README.md) run against the draft; changes trigger another completeness check. Independent verification runs the spec's named skills (all project verification skills if none are named) and prescribed procedures. Gaps return to implementation.

If requirements need changing, work pauses. Review the linked amendment PR targeting the implementation branch. **Merge it to resume automatically** using the actual merged spec. No periodic reminders while waiting. If a redesign is needed, the agent preserves progress and stops.

After an interruption, invoke the same command and confirm it's safe to resume. The `drjr-skills:epic-started` label warns of a possible existing run; it isn't a lock. A stopped owner can leave workers running. The orchestrator checks for detached work before continuing; don't start a competing session. If the head changes after the PR becomes ready but before handoff finishes, the orchestrator restores the same PR to draft when authorized or asks for help. The new head must pass validation, reviews and verification again. On success, `drjr-skills:epic-review-ready` replaces it, the team receives the PR in the existing Slack approval channel and safe local worktrees are removed. Human review starts there.
