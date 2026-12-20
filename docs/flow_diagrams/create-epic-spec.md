# create-epic-spec workflow

Run [create-epic-spec](../../skills/create-epic-spec/SKILL.md) explicitly with a Jira Epic ID. See the [usage guide](../../skills/create-epic-spec/README.md) for examples.

```mermaid
flowchart TD
    Start([Run create-epic-spec]) --> Key{One Epic ID supplied?}
    Key -->|No| Retry([Stop and ask for a Jira Epic ID])
    Key -->|Yes| Jira[Read the Epic through configured Jira access]
    Jira --> Valid{Readable Epic in the project?}
    Valid -->|No| Stop([Explain failure and stop])
    Valid -->|Yes| State[Check setup, spec, proposal branch and PR]
    State -->|Existing| Feedback[Reconcile team feedback and conflicts]
    State -->|New| Design
    Feedback --> Design[Check prior decisions and discuss design gaps]
    Design -->|Evidence needed| Research[Announce and delegate focused research]
    Research --> Design
    Design --> Draft{User agrees on draft?}
    Draft -->|No| Design
    Draft -->|Yes| Review[Send the same revision to two reviewers]
    Review --> Security[Security review]
    Review --> Logic[Logic review]
    Security & Logic --> Assess[Main agent resolves and verifies clear fixes]
    Assess --> Open{Anything unresolved?}
    Open -->|No| Material{Material changes still needing approval?}
    Open -->|Unclear or conflicting findings| Check[Propose a fix and ask affected reviewers for one focused check]
    Open -->|User decision needed| Ask[Explain trade-offs and wait for the user to decide]
    Check -->|Resolved| Apply[Apply resolution and verify affected scenarios]
    Check -->|Still unresolved| Ask
    Ask --> Apply
    Apply --> Material
    Material -->|Yes| Discuss{User agrees to changes?}
    Discuss -->|No| Design
    Discuss -->|Yes| Save
    Material -->|No| Save[Write and present the reviewed spec locally]
    Save --> File{User approves file?}
    File -->|Changes requested| Design
    File -->|Yes| Share{Ready to publish and share?}
    Share -->|No| Resolve[Ask what needs resolving]
    Resolve -->|Revise| Design
    Resolve -->|Stop| Local([Keep local proposal])
    Share -->|Yes| PR[Create or update and verify one PR]
    PR -->|Confirmed| History{Already announced in Slack?}
    History -->|No| New[Post one announcement in the approval channel]
    History -->|Same revision| Team
    History -->|New revision| Age{Original announcement older than one hour?}
    Age -->|No| Reply[Reply in thread only]
    Age -->|Yes| Broadcast[Reply in thread with Also send to channel]
    New & Reply & Broadcast --> Slack[Verify Slack delivery]
    Slack -->|Failed| RetrySlack[Report PR and offer Slack-only retry]
    RetrySlack -->|Retry| History
    Slack -->|Confirmed| Team[Team reviews the PR]
    Team -->|Changes requested| Feedback
    Team -->|User merges| Next([New session with implement-epic and the key])
```

**Resuming:** Check existing state before taking action. Preserve unrelated work. If the approved PR is already open and only Slack delivery is missing, resume there with permission. If the spec is merged, base any new proposal on the current merged spec.
