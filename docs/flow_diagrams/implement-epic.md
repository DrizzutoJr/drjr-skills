# implement-epic workflow

Run [implement-epic](../../skills/implement-epic/SKILL.md) explicitly with one Jira Epic key or URL. See the [usage guide](../../skills/implement-epic/README.md). The orchestrator owns delivery in one repository; a separate `poteto-mode` owner delegates engineering work.

## Check and start

```mermaid
flowchart TD
    Start([Run implement-epic]) --> Eligible{Configured site, project, Epic label and repo scope valid?}
    Eligible -->|No or unknown| Stop([Explain and stop without starting work])
    Eligible -->|Yes| State{Jira and implementation state?}
    State -->|Review-ready or merged| Report([Report existing PR or finish missing delivery only])
    State -->|Started| Ask{User confirms safe resume?}
    Ask -->|No| Stop
    Ask -->|Yes| Recover[Check access and reconcile branch, worktree, PRs and agents]
    Recover -->|Competing writer or ambiguous state| Stop
    Recover -->|Safe| Resume([Resume at outstanding amendment, first unproven step or missing publication])
    State -->|New| Spec{Spec on remote main?}
    Spec -->|Yes| Main[Pin main revision]
    Spec -->|No| Proposal{Matching open proposal authorized?}
    Proposal -->|Missing spec or declined| Stop
    Proposal -->|Ask if needed, then authorized| Pin[Pin proposal head]
    Main & Pin --> Check{Tools, access, nested delegation and vendors available?}
    Check -->|No| Stop
    Check -->|Yes| Recheck{Still safe to start?}
    Recheck -->|State changed| State
    Recheck -->|Yes| Claim[Add epic-started and create isolated branch and worktree from pinned revision]
    Claim --> Post[Comment on Epic and start private Slack thread]
    Post --> Run([Enter implementation loop])
```

## Implementation loop

```mermaid
flowchart TD
    Implement[Fresh poteto-mode owner implements spec and prepares verification] --> Validate{Fresh read-only validation finds gaps?}
    Validate -->|Yes| Fix[Supply findings and evidence to next owner]
    Fix --> Implement
    Validate -->|No| Draft[Push validated revision and create or reuse one draft PR to main]
    Draft --> Consolidate[If proposal included, confirm spec and close superseded proposal]
    Consolidate --> Reviews[Run registered reviews in order, each in its own agent]
    Reviews -->|Head changed| Reviews
    Reviews -->|All current or none applicable| Changed{Head changed since validation?}
    Changed -->|Yes| Again{Fresh validation finds gaps?}
    Again -->|Yes| Fix
    Again -->|No| Verify
    Changed -->|No| Verify{Independent read-only verification passes?}
    Verify -->|No| Fix
    Verify -->|Yes| Current{Same verified head and spec?}
    Current -->|No| Validate
    Current -->|Yes| Ready[Refresh description and mark ready for review]
    Ready --> Publish[Swap Jira labels, comment, announce in Slack and complete private thread]
    Publish -->|Partial| Retry[Check receipts and retry only missing deliveries]
    Retry --> Publish
    Publish -->|Confirmed| Done([Clean up safe owned worktrees and return links])
```

Check outstanding work and update the private thread every 30 minutes. Deliver results immediately. A blocked check is not a pass. At any stage, investigate blockers or repeated lack of progress rather than retrying blindly.

## Blockers and amendments

```mermaid
flowchart TD
    Blocked([Blocked or no progress]) --> Answer{Can orchestrator resolve directly?}
    Answer -->|Yes| Continue([Return answer to blocked agent])
    Answer -->|No| Investigate[Delegate focused investigation]
    Investigate -->|Resolved| Continue
    Investigate -->|Need human direction| Ask[Notify user and wait]
    Ask -->|Direction received| Answer
    Investigate -->|Spec must change| Pause[Pause all work, checkpoint and push, release workers]
    Pause --> Feasible{Focused amendment preserves Epic intent?}
    Feasible -->|No| Redesign([Notify Jira and user, preserve work and stop for redesign])
    Feasible -->|Yes| Author[Fresh amendment agent edits spec only]
    Author --> PR[Orchestrator opens amendment PR into implementation branch]
    PR --> Notice[Notify Jira and user, suspend routine updates]
    Notice --> Wait{Amendment PR state?}
    Wait -->|Open, including edits| Wait
    Wait -->|Merged| Pickup[Read actual merged spec and reassess affected work]
    Pickup --> Restart([Resume implementation with new context])
    Wait -->|Closed unmerged| Rejected{Explanation resolves original blocker?}
    Rejected -->|Yes| Restart
    Rejected -->|No| Ask
```

A human wait has no approval deadline. Recover from interruptions using existing Git, GitHub, Jira, Slack and harness state; never start a second writer or recreate a confirmed PR.
