# <EPIC_ID>: <short description>

Link the Jira Epic. Replace the guidance below with the agreed design. Write for a reviewer and an implementer who didn't attend the design session.

## Problem Statement

Write from the affected person's perspective. What are they trying to do, what gets in their way today and what does that cost them? Keep the proposed fix out of the problem.

## Solution

Describe what people will be able to do and what they will observe, including important failures, recovery and rollout differences. Explain interactions only as needed to understand the change. Put technical commitments in Implementation Decisions. The prose should stand on its own.

If a diagram helps a reviewer follow the proposed design, end this section with a GitHub-compatible Mermaid diagram. Otherwise omit it.

## Feasibility and Constraints

State **Implementation readiness** and why. **Ready** means evidence supports the design and verification plan with no outstanding material assumptions or external prerequisites. **Conditionally ready** means the design is settled and specific prerequisites must be confirmed before named steps. **Blocked** means the design or proof depends on an unresolved obstacle with no agreed way forward. State what can proceed and what must wait. Review approval doesn't clear a blocker.

- **Confirmed capabilities and constraints:** Cite what each source or isolated experiment establishes, in which environment, and its limits. Include material architectural and operational restrictions.
- **Assumptions:** What remains unconfirmed, the consequence if false, and how and when to check it before relying on it.
- **External dependencies:** Name the service, team, repository or project, required outcome, owner if known and evidence needed before the affected story, verification or rollout. Cite relevant in-flight Jira work and its impact.
- **Unresolved blockers:** What's stopped, why, and what decision or evidence would unblock it. Distinguish incomplete investigation from no known blockers.

Keep this short. Say when a category has no material findings. Summarize the scope and limits of the related-work search rather than listing unrelated tickets.

## User Stories

Cover every distinct in-scope outcome across actors, including alternate paths, denials, recovery, migration and behavior that must be preserved where relevant. Give each story an actor, capability and benefit. Don't inflate the list with duplicate scenarios or coding tasks.

Number stories in suggested implementation order. Lead with prerequisites, including agreed verification work. Identify mandatory dependencies; independent stories can proceed in parallel. These aren't Jira issues.

1. **US-1:** As a <role>, I want <capability> so that <outcome>.

## Implementation Decisions

Record the agreed responsibilities of new or changed modules, their interfaces and interactions, schema or API contracts and architectural constraints where consequential. Explain **why** for every decision, citing applicable prior decisions. Leave routine implementation choices open.

Prescribe a mechanism only when alternatives would violate an agreed requirement, decision or constraint. Leave edit locations, private names and file or migration numbering to implementation unless themselves contractual. If a prototype clarified a contract, capture the precise rule (for example, a required field or state transition) in words or the Solution diagram. Leave experimental code out of the spec.

1. **ID-1:** <Decision and rationale, including any ordering constraint.>

## Testing Decisions

List the tests to add or change. Name the modules under test, which interfaces to exercise, at what level and why. Describe observable results and side effects, not private calls or internal structure. Include relevant fixtures, failures and regressions. Identify comparable project tests and what to reuse from them; don't invent a precedent. Keep the separate proof plan below.

## Verification

List one bullet per verification skill or repeatable process. State what to do, what must happen and what evidence to retain. Under each, list the stories and decisions it verifies with a specific claim for each reference. Omit an empty subgroup.

- **<Skill or process> — <Existing, Create, Update or manual process>.** <Action, expected observation and evidence.>
  - **User Stories**
    - **US-1** — <Observable outcome this check proves.>
  - **Implementation Decisions**
    - **ID-1** — <Evidence that the decision was followed.>

## Review Exclusions

Optional. Follow the [review exclusion rules](../_shared/review-skills.md#review-exclusions).

## Out of Scope

- <Explicit exclusion or behavior that must remain unchanged.>

## Further Notes

Include useful context not covered above: stable references and choices left to implementation. Keep source locations here as supporting evidence, not instructions about where to edit. Cite sources alongside the facts they establish. Don't defer unresolved requirements here.
