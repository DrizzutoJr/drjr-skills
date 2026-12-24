# plan-task workflow

In [plan-task](../../skills/plan-task/SKILL.md), create or refine a self-contained Jira Task that `implement-task` can implement and verify without the planning conversation. See the [usage guide](../../skills/plan-task/README.md) for examples.

```mermaid
flowchart TD
    Start(["Start: plan-task<br/>Check prerequisites"]) -->|New Task| Goal["Identify the requested change and why it matters"]
    Start -->|Existing Task| Read["Read the Task and check eligibility"]
    Read -->|Key or URL alone| Ask["Ask user: What would you like to change?"]
    Read -->|User specified the change| Search
    Ask -->|User answers| Search
    Goal --> Search["Research: Delegate Jira discovery first"]

    Search -->|Duplicates found| Choose["Ask user how to proceed"]
    Search -->|No duplicates found| Check
    Choose -->|User continues| Check["Check labels, specs, branches, worktrees and PRs"]
    Check -->|Implementation underway or delivered| Stop(["Point to existing work and stop"])
    Check -->|Spec, conflict or incomplete check| Pause["Show evidence and ask how to resolve it"]
    Pause -->|Scope changed| Search
    Pause -->|Clarified or retry| Check
    Check -->|Clear to plan| Sources["Select required and relevant sources<br/>from docs/agents/drjr.md"]
    Sources --> Dispatch["Delegate focused assignments<br/>to isolated, read-only subagents"]

    subgraph Initial["Run independent research in parallel"]
        Code["Inspect affected code<br/>and implementation patterns"]
        Dependencies["Check external dependencies<br/>against compatibility docs"]
        External["Check configured sources for<br/>requirements and edge cases"]
        Decisions["lookup-decision-records:<br/>Ask which prior choices constrain the Task"]
        Verification["Identify verification skills<br/>and gaps in coverage"]
    end
    Dispatch --> Code & Dependencies & External & Verification & Decisions
    Code & Dependencies & External & Verification & Decisions --> Findings["Synthesize findings and record<br/>what each source established"]

    Findings -->|Decision lookup incomplete| Gap["Note the gap and continue<br/>without assuming no match"]
    Gap --> Assess
    Findings -->|Other source inaccessible| Access["Report the gap and ask user<br/>how to proceed"]
    Findings -->|Conflicting evidence| Conflict["Show conflicting sources<br/>and ask user which applies"]
    Access -->|User chooses how to proceed| Assess
    Conflict -->|User resolves conflict| Assess
    Findings -->|No conflicts or access gaps| Assess{"More facts needed?"}
    Assess -->|Yes| Follow["Delegate targeted follow-up research"]
    Follow --> Findings
    Assess -->|No| Ready{"Agree: Ready for implementation?"}
    Ready -->|No| Grill["Grilling session: Ask user about<br/>unresolved requirements or acceptance criteria"]
    Grill -->|Reassess after each answer| Assess
    Ready -->|Yes| Draft["Draft: Map criteria to pass/fail checks and list Open Details"]

    Draft --> Preview["Show the Task, mapped status, Jira fields and any override comment. Ask for approval."]
    Preview -->|User requests changes| Draft
    Preview -->|User approves| Recheck{"Still eligible and no new conflicts?"}
    Recheck -->|No or uncertain| Pause
    Recheck -->|Yes| Save["Publish: Create or update the Task in Jira"]
    Save -->|Fields and any override comment confirmed| Status[Reconcile Ready or Not Ready; report any pending move]
    Status --> Record["create-decision-record: Skip if duplicates can't be ruled out.<br/>Ask before saving a new qualifying choice."]
    Record --> Learn["For reusable feedback, offer a compact guideline update with separate approval"]
    Learn --> Key["Return the linked Task key and title"]
    Key -.->|Handoff only| Next(["If blocked, report prerequisites; otherwise hand off to implement-task"])
```

**Ready for implementation:** Could a fresh agent implement and verify the change using just the Task and repository? Resolve every decision that affects acceptance criteria. Include at least one independently verifiable criterion and a way to prove each one, including important regressions.

**Research:** Always investigate the repository. Keep assignments focused on the requested change and group related questions to avoid redundant work. Use only configured external sources and authorized supporting references. Keep findings in the session and cite contributing sources in the Task. For incomplete decision lookup, ask only about outstanding choices that materially affect the Task. For other inaccessible sources, ask whether to retry, accept user-provided information, use an authorized alternative or continue without it.

**Jira discovery:** Repeat discovery if scope changes materially. If discovery is incomplete, offer a provisional chat draft only. Wait for a successful search before broader research or publication.

**Publish:** Only Tasks in the configured project's **To Do** category are editable. Recheck eligibility before updating. If the proposal changes, show the full draft again for approval.

**Handoff:** Never invoke the next skill automatically. If the team needs to agree on the approach first, offer [plan-epic](plan-epic.md) instead and let the engineer decide. If they keep the Task, ask why and include their reason in an approved Jira comment.
