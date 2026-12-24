# Establish feasibility before choosing the design

Tell the user what you're checking, why and where. Reuse current evidence and delegate focused, read-only investigations in parallel. On revisions, refresh affected findings, including changed policies, base revisions and in-flight work.

## Trace the change

Trace a successful operation and a consequential failure through the existing architecture. Identify which components own the data, which interfaces cross trust boundaries and which contracts must remain compatible. Consider each area below; investigate only as far as it could change the design, scope, sequence or proof. Don't turn irrelevant areas into questions for the user or boilerplate in the spec.

- **Connectivity:** Which callers must reach which services from development, CI, staging and production? Check applicable routing, ingress/egress policies and restrictions. A connection from a developer laptop doesn't prove access from a workload.
- **Authentication and authorization:** Which human or service identities authenticate, how, and who grants the required permissions? Check both allowed and denied paths. Protocol support doesn't establish an enabled grant.
- **Test infrastructure and hardware:** Which environments, devices, capacity, fixtures and test accounts are available to the people or runners doing the tests? Identify what a substitute cannot demonstrate.
- **External services:** Check required contracts, enabled features, limits and failure behavior against the version and configuration in use. Distinguish provider support from local availability.
- **Deployment:** Check permitted targets, approvals, compatibility windows, rollout order and recovery restrictions. Identify anything that must happen outside the implementation PR.
- **Ownership:** Trace interfaces to their producers and consumers. Identify required changes in other repositories or projects, responsible teams, handoffs and ordering. Discovering a dependency doesn't authorize work outside this repository.
- **Verification tooling:** Inspect what existing tests, skills and repeatable processes can actually detect, their prerequisites and where they can run. Feed gaps into [verification planning](verification.md).

## Look beyond the target Epic

Delegate a search of the configured Jira project for **other** unfinished work across issue types using affected capabilities, components, interfaces and alternate terms. Have the investigator inspect plausible matches and authorized development links, including branches and PRs; status alone can lag. Follow leads in other projects or repositories only through authorized research sources. This complements the target Epic's existing-work checks; it doesn't change the target.

Report the search scope and matches, no matches or incomplete coverage. For material overlaps, cite the key, status and evidence of what's changing. Explain conflicts, duplicate work, prerequisites or sequencing. A proposed change isn't an available capability. Surface conflicts before committing to an approach.

## Decide with the user

If inspection leaves a design-changing question, consider a [bounded, isolated experiment](../_shared/research/orchestration.md#spec-only-feasibility-checks). Otherwise stop when more research is unlikely to change the decision. Apply the coordinator's access and conflict rules; missing access establishes neither availability nor absence.

Show what the evidence supports **in each relevant environment**, where it stops and what that changes. For example, if policy forbids direct access, rule out a direct integration and compare permitted alternatives with the user. Resolve consequential choices with the user. Carry the findings into [Feasibility and Constraints](template.md#feasibility-and-constraints), story order and verification. Reassess readiness when the design, evidence or prerequisites change.
