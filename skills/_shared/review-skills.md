# Implementation PR reviews

## Registry

The consuming repository's `docs/agents/drjr.md` is the source of truth. Under `## Review Skills`, use a numbered Markdown list like this:

```markdown
## Review Skills

1. [review-hosted](../../.agents/skills/review-hosted/SKILL.md) — Collect and resolve the hosted review.
2. [review-local](../../.agents/skills/review-local/SKILL.md) — Run the local reviewer and resolve findings.
```

Each link's name must match its directory and skill frontmatter. Resolve links relative to the configuration file, not the installed drjr package. Only accept the corresponding repository-local `.agents/skills/review-<name>/SKILL.md`. A duplicate, unsafe or broken registration needs correction, not a silent skip.

For **Epic and Task implementation PRs**, use all registered skills except the approved [review exclusions](#review-exclusions), in document order, one at a time, after opening the PR. Each skill owns its review through resolution. Pass the current PR and head to the next skill only after the preceding one passes or confirms it does not apply. After a fix changes the head, resume at the earliest review missing a result for the new revision. Reuse confirmed results for that exact revision. Stop and report repeated conflicting fixes rather than cycling indefinitely. No section, no entries or no remaining reviews means skip this step without a warning. This list does not govern spec PRs, independent spec reviewers, CI or verification.

## Review exclusions

During `plan-task` or `create-epic-spec`, default to all registered reviews. Don't ask about exclusions routinely. Only when the user asks to skip reviews or the existing draft has exclusions:

- Match each request to a unique registered name. For ambiguous, missing or stale names, show the relevant entries and ask. For “skip all”, confirm the expanded names; never write a wildcard.
- Require a short reason from the user for each exclusion, including existing ones. If any reason is missing, ask and wait before finalizing the draft. Never infer a reason.
- In `## Review Exclusions`, use one bullet per review: `- review-local — Documentation-only change.` Preserve existing exclusions and reasons unless the user changes them. Omit the section when empty.
- Show exclusions in the normal draft approval. They apply only to this Task or Epic implementation. Never change the registry, infer exemptions from scope or copy the list of included reviews into the draft.
