# Task description

Use the headings below verbatim. Replace the guidance with issue content. The Jira title is a separate field.

## Summary

Describe the change and the affected behavior.

## Why

State the motivation or benefit.

## Context

Provide the background a fresh implementer needs: current behavior, relevant constraints, dependencies, decisions and edge cases. Include verified paths, symbols or reference implementations when useful. Scale the guidance to the work; avoid prescribing routine steps. For any prerequisite preventing start, state the affected work and how to verify clearance. Distinguish it from a later dependency.

## Acceptance Criteria

Give each observable condition a stable ID. Keep IDs on updates and maintain the [last issued number](../_shared/verification.md#stable-ids-across-revisions). Include at least one, covering preserved behavior where relevant.

**Last issued:** AC=<highest number>

- [ ] **AC-1:** <Required outcome>

## Verification

Name the verification skill or repeatable procedure, action and evidence to retain. Group shared steps but spell out both outcomes for every AC. Missing evidence is not a pass.

- **AC-1** — **Pass:** <observable result>. **Fail:** <observable violation>.

## Open Details

List implementation choices the engineer explicitly delegates and their limits. Never defer product, security, compatibility or externally visible behavior. If none, write “None beyond routine implementation choices.”

## Review Exclusions

Optional. Follow the [review exclusion rules](../_shared/review-skills.md#review-exclusions).

## Scope

### Included

Identify the affected surfaces and related changes that belong together.

### Excluded

Record agreed exclusions or adjacent improvements that should be left alone.

## Sources

List each source with a reference and the fact or decision it informed. Keep the requirements in this issue so the implementer doesn't need to reconstruct the conversation.
