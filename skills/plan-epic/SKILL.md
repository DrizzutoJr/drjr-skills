---
name: plan-epic
description: Plan or refine a Jira Epic with a human before drafting a team-reviewed specification. Explicit invocation only.
disable-model-invocation: true
---

# Plan an Epic

Before asking the user, follow the [shared question guidance](../_shared/questions.md).

Turn an idea or an existing Epic into direction a fresh agent and human can use to draft a specification together. Use this path when the **team needs to agree on the approach before work begins**, including for maintenance. An Epic is not a collection of Tasks.

Read references relative to this file only when you reach their step. Stop if a required reference is missing. Stay read-only until publication approval. Epic planning hands off for specification, never directly for implementation.

1. **Start:** Follow [prerequisite and target checks](../_shared/planning.md) for **Epic**. Apply the shared review timing and override rules. Offer `plan-task` if implementation PR review would suffice.
2. **Research:** [Coordinate isolated investigators](../_shared/research/orchestration.md). Complete Jira discovery and resolve overlap first. Then delegate the [existing work checks](../_shared/existing-work.md) for creates and updates. Resolve conflicts before broader research. Automatically use `lookup-decision-records` as directed there and investigate the problem broadly: current capabilities, stakeholder needs, historical decisions, dependencies, risks and comparable approaches in configured sources. Leave detailed design to the spec.
3. **Agree:** Apply the readiness test privately. Only if decisions remain, use the [interview method](../_shared/grilling.md). Delegate new research as needed.
4. **Draft:** Once outcomes are clear, [plan verification](../_shared/verification.md) and fill the [Epic template](template.md). Consult [examples](examples.md) only if the level of detail is unclear. For draft-only work, show the issue in chat and stop.
5. **Publish:** After checks pass and the draft is ready, follow [publication and decision recording](../_shared/publication.md) with `drjr-skills:epic`. Ask before creating any qualifying record. Hand off to `create-epic-spec` in a new session.

## Ready for specification

Could someone outside the project understand the initiative from Summary and Why? Could the next agent start the spec conversation without rediscovering the following?

- The problem or opportunity, who benefits and what becomes possible.
- The agreed direction, scope boundaries, constraints, dependencies and significant decisions, including the reasons that matter.
- Observable outcomes and an initial way to verify them.

Resolve ambiguity that could change the initiative. Preserve technical constraints already agreed, but leave open implementation choices, sequencing, test design and detailed acceptance criteria to the specification. Identify a deferred design question only if the spec author needs it. `create-epic-spec` may refine Verification as the design develops. Stop at the Jira handoff; don't draft the spec or file child issues.
