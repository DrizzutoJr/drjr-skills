---
name: plan-task
description: Plan or refine a self-contained Jira Task that an agent can implement and verify without a separate spec. Explicit invocation only.
disable-model-invocation: true
---

# Plan a Task

Turn a request or an existing Task into the complete requirements for an independent implementation agent. Use this path for maintenance, updates and limited additions when **review of the implementation PR is sufficient**. Related changes can travel together, including one change repeated across many services.

1. Read [the shared workflow](../_shared/planning.md) and [interview method](../_shared/grilling.md) relative to this skill file. Follow workflow steps 1–3 for type **Task**. If a shared file is missing, stop rather than bypassing its checks.
2. Apply the readiness test below. Use it to find missing decisions, not as a script. If the design needs team review before implementation, suggest `plan-epic` and let the user decide.
3. Read [the Task template](template.md) and follow workflow steps 4–6. Add `drjr-skills:task`. The next skill is `implement-task`, in a **new session**. Consult [examples](examples.md) only if the level of detail is unclear.

## Ready for implementation

Could a fresh agent implement and verify the change using just the issue and repository, without a spec, the planning conversation or another substantive requirements question?

- Establish the current and desired behavior, why it matters, what must stay unchanged, and relevant edge cases or dependencies.
- Include enough verified technical context to remove ambiguity. Let the implementer choose routine steps. Specify an approach or sequence only when it matters for correctness, safety or an explicit decision.
- Require at least one independently verifiable acceptance criterion. Resolve every decision that affects the criteria before proposing publication. Make sure Verification covers the criteria, including important regressions.

If an essential answer is missing, recommend one and ask. Don't hide uncertainty in a vague checkbox or defer a requirement to implementation.
