# <EPIC_ID>: <short description>

Link the Jira Epic. Replace the guidance below with the agreed design. Write a self-contained spec, not a transcript or a sequence of coding tasks.

## Goal and scope

Explain the current problem, who benefits, the observable change and what stays out of scope. Account for each Epic outcome.

## Behavior

Walk through the main flow and important alternatives. For each consequential edge case, state the starting conditions, action and observable result. Identify who can do what, including denial and recovery where relevant.

## Design and decisions

Anchor the change in the affected components or repository paths. Explain responsibilities, interfaces, data flow, state transitions and invariants where they matter. Distinguish current behavior from proposed behavior. Give reasons for consequential choices and relevant alternatives ruled out. Include applicable decision references with the constraints they impose.

## Dependencies and safeguards

Identify prerequisites, cross-system ownership, security and privacy requirements. Cover compatibility, migration, rollout, monitoring and rollback only where they affect safe delivery. State what happens when dependencies fail.

## Acceptance and verification

For every outcome, specify independently checkable criteria and how to prove each one. Include meaningful failures and regressions. Name confirmed verification skills and their coverage, or describe the action, expected result and evidence to capture. These are planned checks, not test results.

## Left to implementation

List only meaningful choices `implement-epic` can make within the agreed constraints. Omit this section if empty. Return unresolved requirements to the user rather than burying them here.

## Sources

Pair each contributing stable reference with what it establishes. Include the substance needed to implement the design without access to private conversations. Keep sensitive details out of the spec.
