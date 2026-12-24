# create-epic-spec workflow

Run [create-epic-spec](../../skills/create-epic-spec/SKILL.md) explicitly with a Jira Epic ID. See the [usage guide](../../skills/create-epic-spec/README.md) for examples.

```mermaid
flowchart TD
    Start([Run create-epic-spec]) --> Key{One Epic ID supplied?}
    Key -->|No| Retry([Stop and ask for a Jira Epic ID])
    Key -->|Yes| Site{Bare key or verified Jira site?}
    Site -->|No| Stop
    Site -->|Yes| Jira[Read the Epic through configured Jira access]
    Jira --> Valid{Readable Epic in the project?}
    Valid -->|No| Stop([Explain failure and stop])
    Valid -->|Yes| Check[Check setup, labels, branches, worktrees, specs and PRs]
    Check -->|Implementation owns the spec| Stop
    Check -->|Conflict or uncertain| Pause[Resolve with the user or retry missing checks]
    Pause -->|Resolved or retry| Check
    Check -->|Clear| State[Identify the current spec and proposal on the configured base]
    State -->|Existing| Feedback[Reconcile team feedback and conflicts]
    State -->|New| Research
    Feedback --> Research[Check decisions, announce and delegate feasibility and related Jira research]
    Research --> Baseline[Record repository revisions inspected]
    Baseline -->|Inspection leaves a design question| Experiment[Announce and run a bounded isolated experiment if safe]
    Experiment --> Findings
    Baseline --> Findings[Separate evidence, assumptions, dependencies and blockers]
    Findings --> Design[Discuss viable options and resolve design gaps]
    Design -->|New evidence needed| Research
    Design --> Seams[Agree which interfaces and outcomes to test]
    Seams --> Coverage{Missing verification coverage?}
    Coverage -->|Yes| Choice{Ask how to verify the gap}
    Choice -->|Create or extend| Prereq[Plan verification prerequisites and live proof]
    Choice -->|No reusable tooling| Process[Agree on a repeatable check]
    Coverage -->|No| Order
    Prereq & Process --> Order[Check stable IDs, order stories by dependencies and map every required outcome to proof]
    Order --> AssessReadiness[State implementation readiness and prerequisites]
    AssessReadiness --> Draft{User agrees on draft?}
    Draft -->|No| Resolve
    Draft -->|Yes| Review[Same draft and evidence, fixed prompts, read-only repository access]
    Review --> Security[Security review]
    Review --> Logic[Logic review including order and verification coverage]
    Review --> Ready[Implementation-readiness review]
    Security & Logic & Ready --> Reports{All three reviews complete?}
    Reports -->|No| Missing[Resolve missing evidence and resume incomplete work or pause]
    Missing -->|Resumed| Reports
    Reports -->|Yes| Assess[Main agent resolves and verifies clear fixes]
    Assess --> Open{Anything unresolved?}
    Open -->|No| Material{Material changes still needing approval?}
    Open -->|Unclear or conflicting findings| FollowUp[Propose a fix and ask affected reviewers for one focused check]
    Open -->|User decision needed| Ask[Explain trade-offs and wait for the user to decide]
    FollowUp -->|Resolved| Apply[Apply resolution and verify affected scenarios]
    FollowUp -->|Still unresolved| Ask
    Ask --> Apply
    Apply --> Material
    Material -->|Yes| Discuss{User agrees to changes?}
    Discuss -->|No| Resolve
    Discuss -->|Yes| Save
    Material -->|No| Save[Write and present the reviewed spec locally]
    Save --> File{User approves file?}
    File -->|No| Resolve
    File -->|Yes| Share{Approve PR, Epic status, merge handoff and notices?}
    Share -->|No| Resolve[Ask what needs resolving if unclear]
    Resolve -->|Revise| Design
    Resolve -->|Stop| Local([Stop without publishing])
    Share -->|Yes| PR[Create or update and verify one PR]
    PR -->|Open and ready for review| Sync[Reconcile intake or blocker and optional merge handoff]
    Sync --> Posted{This PR revision recorded on the Epic?}
    Posted -->|Missing initial publication| Raised[Append PR raised comment]
    Posted -->|Missing revision| Updated[Append new comment with change summary]
    Raised & Updated --> Comment[Verify Jira comment for this publication]
    Posted -->|Already recorded| History{Already announced in Slack?}
    Posted -->|Unknown| JiraRetry[Report blocker and offer Jira-only retry]
    Comment -->|Confirmed| History
    Comment -->|Failed or uncertain| JiraRetry
    JiraRetry -->|Continue approved Slack delivery| History
    History -->|No| New[Post one announcement in the approval channel]
    History -->|Same revision| Team
    History -->|New revision| Age{Original announcement older than one hour?}
    Age -->|No| Reply[Reply in thread only]
    Age -->|Yes| Broadcast[Reply in thread with Also send to channel]
    New & Reply & Broadcast --> Slack[Verify Slack delivery]
    Slack -->|Failed| RetrySlack[Report PR and offer Slack-only retry]
    RetrySlack -->|Retry| History
    Slack -->|Confirmed| Team[Team reviews the PR]
    Team -->|Changes requested| Check
    Team -->|User merges| Eligible{Epic label confirmed and spec merged or authorized for the approval branch?}
    Team -->|User requests early implementation| Takeover[Explain consolidated spec and implementation review]
    Takeover --> Eligible
    Eligible -->|No or unknown| Explain([Explain unmet prerequisites without changing labels or base])
    Eligible -->|Yes| CanStart{Can implementation start?}
    CanStart -->|Blocked or start prerequisites unmet| Explain
    CanStart -->|Yes, preserving any later prerequisites| Next([New Claude Code or Pi session with implement-epic and the key])
```

**Implementation:** [implement-epic](implement-epic.md) uses the merged spec or an authorized proposal. Once implementation starts, the implementation branch owns further spec changes.

**Resuming:** Recheck [existing work](../../skills/_shared/existing-work.md) before saving, publishing or sending notifications. Preserve unrelated work. For a confirmed ready PR, check Jira and Slack independently. Retry only the missing delivery with permission. If the spec is merged, base any new proposal on the current merged spec.
