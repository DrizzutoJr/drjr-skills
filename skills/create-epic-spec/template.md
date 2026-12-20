# <EPIC_ID>: <short description>

Link the Jira Epic. Replace the guidance below with the agreed design. Write for a reviewer and an implementer who didn't attend the design session.

## Problem Statement

Explain who is affected, what happens today, why it matters and where the current approach falls short.

## Solution

Describe the proposed behavior, how the parts interact and what changes for users. Explain significant boundaries, dependencies, failure paths, recovery and rollout constraints. Make the design understandable without the diagram.

If a diagram helps a reviewer follow the proposed design, end this section with a GitHub-compatible Mermaid diagram. Otherwise omit it.

## User Stories

Number the stories in suggested implementation order. Lead with prerequisites, including agreed verification work. Identify real dependencies; ordering alone doesn't make independent stories sequential. These are outcomes in this spec, not Jira issues or a coding checklist.

1. **US-1:** As a <role>, I want <capability> so that <outcome>.

## Implementation Decisions

Number consequential choices and agreed constraints. Include a brief rationale with **every** decision: what requirement, risk or trade-off explains the choice? One sentence is enough. Cite relevant prior decisions and leave routine implementation choices open.

1. **ID-1:** <Decision and rationale, including any ordering constraint.>

## Testing Decisions

Explain what tests the implementation should add or change, at which level and why. Cover fixtures, failure cases and regressions that matter. Distinguish tests to build from the proof below.

## Verification

List one bullet per verification skill or repeatable process. State what to do, what must happen and what evidence to retain. Under each, list the stories and decisions it verifies with a specific claim for each reference. Omit an empty subgroup.

- **<Skill or process> — <Existing, Create, Update or manual process>.** <Action, expected observation and evidence.>
  - **User Stories**
    - **US-1** — <Observable outcome this check proves.>
  - **Implementation Decisions**
    - **ID-1** — <Evidence that the decision was followed.>

## Out of Scope

- <Explicit exclusion or behavior that must remain unchanged.>

## Further Notes

Include useful context not covered above: repository paths, feasibility findings and limitations, supporting references and choices left to implementation. Cite sources alongside the facts they establish. Don't defer unresolved requirements here.
