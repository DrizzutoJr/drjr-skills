# create-review-skill

Teach the project how to obtain a PR review, resolve the findings and check the result. This creates instructions for an existing reviewer. It doesn't install a review service or implement the Epic or Task.

Run [setup](../setup-drjr-skills/README.md) first. Then name a reviewer and explain anything the repository can't establish:

- Claude Code: `/drjr:create-review-skill`
- Pi: `/skill:create-review-skill`

For example:

```text
/drjr:create-review-skill Our hosted reviewer starts automatically on
each push. Use PR #42 to learn how to recognize a finished review.
```

```text
/drjr:create-review-skill Our second reviewer runs locally. Have an
isolated agent run it against the PR diff after review-hosted.
```

[See the workflow](../../docs/flow_diagrams/create-review-skill.md) and [generated skill structure](template.md).

## What changes

Approve the proposed `.agents/skills/review-<name>/SKILL.md`, any helpers and one entry under `## Review Skills` in `docs/agents/drjr.md`. The [list order](../_shared/review-skills.md) is the execution order. New entries go last unless you specify a position. Updating an existing skill preserves its position by default.

The generator checks an existing PR when possible without fixing it or posting to it. If there's no suitable PR, you can save the skill with validation pending. Return later, for example:

```text
/drjr:create-review-skill Validate review-hosted against PR #57.
```

## When reviews run

[implement-epic](../implement-epic/README.md) runs each registered review in its own subagent against a draft PR. Confirm that hosted services can review drafts before relying on them. Each review skill handles its own findings and returns status, revision, evidence and next actions. To exclude a review, give its name and a short reason in [plan-task](../plan-task/README.md) or [create-epic-spec](../create-epic-spec/README.md). This doesn't turn off verification, required checks or spec review. No registration is needed during setup.
