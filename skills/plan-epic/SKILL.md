---
name: plan-epic
description: Plan or refine a Jira Epic with a human before drafting a team-reviewed specification. Explicit invocation only.
disable-model-invocation: true
---

# Plan an Epic

Turn an idea or an existing Epic into direction a fresh agent and human can use to draft a specification together. Use this path when the **design needs team review before implementation**, including for maintenance. An Epic is not a collection of Tasks.

1. Read [the shared workflow](../_shared/planning.md) and [interview method](../_shared/grilling.md) relative to this skill file. Follow workflow steps 1–3 for type **Epic**. If a shared file is missing, stop rather than bypassing its checks.
2. Apply the readiness test below. Use it to decide what to investigate or ask, not as a script. If implementation PR review is sufficient, suggest `plan-task` and let the user decide.
3. Read [the Epic template](template.md) and follow workflow steps 4–6. Add `drjr-skills:epic`. The next skill is `create-epic-spec`, in a **new session**. Consult [examples](examples.md) only if the level of detail is unclear.

## Ready for specification

Could someone outside the project understand the initiative from Summary and Why? Could the next agent start the spec conversation without rediscovering the following?

- The problem or opportunity, who benefits and what becomes possible.
- The agreed direction, scope boundaries, constraints, dependencies and significant decisions, including the reasons that matter.
- Observable outcomes and an initial way to verify them.

Resolve ambiguity that could change the initiative. Preserve technical constraints already agreed, but leave open implementation choices, sequencing, test design and detailed acceptance criteria to the specification. Identify a deferred design question only if the spec author needs it. `create-epic-spec` may refine Verification as the design develops. Stop at the Jira handoff; don't draft the spec or file child issues.
