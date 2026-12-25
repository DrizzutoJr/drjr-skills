---
name: plan-task
description: Plan or refine a self-contained Jira Task that an agent can implement and verify without a separate spec. Explicit invocation only.
disable-model-invocation: true
---

# Plan a Task

Before asking the user, follow the [shared question guidance](../_shared/questions.md).

Create or refine a self-contained Jira Task that `implement-task` can implement and verify without the planning conversation. Use this path when **team review can wait for the implementation PR**. Related changes can travel together, including one change repeated across many services.

Read references relative to this file only when you reach their step. Stop if a required reference is missing. Stay read-only until publication approval, except for [focused prerequisite reassessment](../_shared/planning.md#handle-a-blocker) on explicit request.

1. **Start:** Follow [prerequisite and target checks](../_shared/planning.md) for **Task**. Apply the shared review timing and override rules. Offer `plan-epic` for decisions worth reviewing before coding.
2. **Research:** [Coordinate isolated investigators](../_shared/research/orchestration.md). Complete Jira discovery and resolve overlap first. Then delegate the [existing work checks](../_shared/existing-work.md) for creates and updates. Resolve conflicts before broader research. Automatically use `lookup-decision-records` as directed there and keep research focused on the affected behavior, implementation patterns, constraints, dependencies, edge cases and verification coverage needed to establish acceptance criteria.
3. **Agree:** Apply the readiness test privately. Only if decisions remain, use the [interview method](../_shared/grilling.md). Delegate new research as needed.
4. **Draft:** Once acceptance criteria are clear, [plan verification](../_shared/verification.md) and fill the [Task template](template.md). For requested or existing exceptions apply [review exclusions](../_shared/review-skills.md#review-exclusions). Consult [examples](examples.md) only if the level of detail is unclear. For draft-only work, show the issue in chat and stop.
5. **Publish:** After checks pass and the draft is ready, follow [publication and decision recording](../_shared/publication.md) with `drjr-skills:task`. Ask before creating any qualifying record. Hand off to `implement-task` in a new session.

## Ready for implementation

Once any named start prerequisites are met, could a fresh agent implement and verify the change using just the issue and repository, without a spec, the planning conversation or another substantive requirements question? A complete plan can be published as `blocked`; missing decisions are not delegated by moving it there.

- Establish the current and desired behavior, why it matters, what must stay unchanged, and relevant edge cases or dependencies.
- Include enough verified technical context to remove ambiguity. Let the implementer choose routine steps. Specify an approach or sequence only when it matters for correctness, safety or an explicit decision.
- Require at least one independently verifiable acceptance criterion. Resolve every decision that affects the criteria before proposing publication. Map every criterion to a check with explicit pass and fail outcomes, including important regressions.
- Always fill **Open Details**. Delegate only choices the engineer deliberately leaves open. Before drafting, settle product requirements, security decisions, compatibility, externally observable behavior and any consequential choices that prompted an Epic recommendation. An override doesn't delegate these to implementation.

If an essential decision is missing, ask the user without proposing a requirement. Don't hide uncertainty in a vague checkbox or defer a requirement to implementation.
