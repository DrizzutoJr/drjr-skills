# create-review-skill workflow

[Skill](../../skills/create-review-skill/SKILL.md) · [Usage](../../skills/create-review-skill/README.md)

```mermaid
flowchart TD
    Start([Run create-review-skill]) --> Ready{Project configured?}
    Ready -->|No| Stop([Explain missing setup and stop])
    Ready -->|Yes| Inspect[Read registry and investigate reviewer]
    Inspect --> Draft[Draft or revise one review and resolution procedure]
    Draft --> PR{Suitable existing PR?}
    PR -->|Yes| Check[Check retrieval, completion and findings without remediation]
    Check -->|Incorrect instructions| Draft
    Check -->|Verified| Preview
    Check -->|Blocked| Pending
    PR -->|No| Pending[Record validation pending and return steps]
    Pending --> Preview[Show skill, helpers and registry order]
    Preview -->|Declined or preview only| Done([Stop without writing])
    Preview -->|Approved| Save[Save skill and verify before registering once]
    Save --> Report([Report order, evidence and remaining validation])
```
