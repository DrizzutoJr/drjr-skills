# implement-epic workflow

Run [implement-epic](../../skills/implement-epic/SKILL.md) explicitly with one Jira Epic key or URL. See the [usage guide](../../skills/implement-epic/README.md). The orchestrator owns delivery in one repository; the implementation owner follows native pstack and delegates engineering to its workers. Use the active harness's [Claude Code](../../skills/implement-epic/harnesses/claude-code.md) or [Pi](../../skills/implement-epic/harnesses/pi.md) instructions throughout.

## Check and start

```mermaid
flowchart TD
    Start([Run implement-epic]) --> Eligible{Configured site, project, Epic label, repo scope and approval branch valid?}
    Eligible -->|No or unknown| Stop([Explain and stop without starting work])
    Eligible -->|Yes| State{Jira and implementation state?}
    State -->|Completed or merged| Report([Report existing PR])
    State -->|Review-ready label, partial handoff at verified head| Deliver([Verify receipts and finish missing actions only])
    State -->|Started or interrupted handoff needs renewed work| Ask{User confirms safe resume?}
    Ask -->|No| Stop
    Ask -->|Yes| Recover[Check access and reconcile branch, worktree, PRs and agents]
    Recover -->|Competing writer or ambiguous state| Stop
    Recover -->|Safe| Resume([Resume at outstanding amendment, first unproven step or missing publication])
    State -->|New| Spec{Spec on remote approval branch?}
    Spec -->|Yes| Base[Pin approval branch revision]
    Spec -->|No| Proposal{Open proposal into same branch authorized?}
    Proposal -->|Missing spec or declined| Stop
    Proposal -->|Ask if needed, then authorized| Pin[Pin proposal head]
    Base & Pin --> Baseline[Check relevant changes since the research baseline]
    Baseline -->|Unresolved conflict| Stop
    Baseline -->|Assumptions hold| Check{Owner, supervision, workers, review models and access available?}
    Check -->|No| Stop
    Check -->|Yes| Recheck{Still safe to start?}
    Recheck -->|State changed| State
    Recheck -->|Yes| Claim[Add epic-started and create isolated branch and worktree from pinned revision]
    Claim --> Status[Reconcile implementing after confirming ownership]
    Status --> Post[Comment on Epic and start private Slack thread]
    Post --> Run([Enter implementation loop])
```

## Implementation loop

```mermaid
flowchart TD
    Implement{Fresh read-only owner on which harness?}
    Implement -->|Claude Code| Claude[Background general-purpose agent reads official adapter and installed poteto-mode]
    Implement -->|Pi| Pi["Independent RPC session: /skill:poteto-mode + assignment"]
    Claude -->|Verify both reads| Active{Correct loading, worktree and assignment confirmed?}
    Pi -->|Verify expansion and persistent mode| Active
    Active -->|No or unknown| Stop([Withhold authorization and resolve blocker])
    Active -->|Yes| Go[Automatically authorize the same owner to implement and prepare verification]
    Go --> Result{Workers accounted for and stopped, independent trail review confirmed and candidate committed?}
    Result -->|No or unknown| Hold([Preserve work and reconcile before advancing])
    Result -->|Yes| Validate{Fresh read-only validation finds gaps?}
    Validate -->|Yes| Fix[Supply findings and evidence to next owner]
    Fix --> Implement
    Validate -->|No| Draft[Push validated revision and create or reuse one draft PR to approval branch]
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
    Ready --> Publish[Recheck head before each action: Jira labels, Review status, optional merge handoff, completion comment and Slack deliveries]
    Publish -->|Partial| Retry[Check receipts and retry only missing deliveries for the verified head]
    Retry -->|Same head| Publish
    Ready & Publish & Retry -->|Head changed| Recover{Can we restore and confirm the same PR in draft?}
    Recover -->|Unauthorized or unsafe| Pause([Stop delivery and ask for help])
    Recover -->|Yes| Reconcile[Restore started label if needed and reconcile new head]
    Reconcile --> Validate
    Publish -->|Confirmed| Done([Clean up safe owned worktrees and return links])
```

Use one session-bound 30-minute timer for progress checks and private updates. Inspect agent status without waking workers. Pi requires cross-vendor review. Claude Code permits its documented model fallback with disclosure, never self-review. Deliver results immediately. A blocked check is not a pass. At any stage, investigate blockers or repeated lack of progress rather than retrying blindly.

## Blockers and amendments

```mermaid
flowchart TD
    Blocked([Blocked or no progress]) --> Answer{Can orchestrator resolve directly?}
    Answer -->|Yes| Continue([Return answer to blocked agent])
    Answer -->|No| Investigate[Delegate focused investigation]
    Investigate -->|Resolved| Continue
    Investigate -->|Need human direction| Ask[Notify user and wait]
    Ask -->|Direction received| Answer
    Investigate -->|Spec must change| Pause[Pause all work cooperatively]
    Pause -->|Pi| Interrupt[Owner interrupts workers and checks process termination]
    Pause -->|Claude Code| Root[Root stops any remaining writer tasks by ID]
    Interrupt & Root --> Safe{Every writer and subprocess confirmed stopped?}
    Safe -->|No or unknown| Hold([Preserve work and reconcile detached workers])
    Safe -->|Yes| Save[Checkpoint, push and confirm before releasing workers]
    Save --> Feasible{Focused amendment preserves Epic intent?}
    Feasible -->|No| Redesign([Notify Jira and user, preserve work and stop for redesign])
    Feasible -->|Yes| Author[Fresh amendment agent edits spec only]
    Author --> PR[Orchestrator opens amendment PR into implementation branch]
    PR --> Notice[Notify Jira and user, suspend routine updates]
    Notice --> Wait{Amendment PR state?}
    Wait -->|Open, including edits| Wait
    Wait -->|Merged| Sync{Clean owned worktree at merged remote tip after fast-forward if needed?}
    Sync -->|No or unknown| Preserve([Preserve edits and reconcile before retrying])
    Sync -->|Yes| Pickup[Read actual merged spec and reassess affected work]
    Pickup --> Restart([Enter implementation loop with authoritative context])
    Wait -->|Closed unmerged| Rejected{Explanation resolves original blocker?}
    Rejected -->|Yes| Restart
    Rejected -->|No| Ask
```

A human wait has no approval deadline. Keep implementation ownership and status during pauses. [Discard](../../skills/_shared/jira-status.md#discard-an-implementation) requires an explicit choice and retirement of active work. Recover from interruptions using existing Git, GitHub, Jira, Slack and harness state; never start a second writer or recreate a confirmed PR.
