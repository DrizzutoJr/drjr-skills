# plan-epic workflow

In [plan-epic](../../skills/plan-epic/SKILL.md), capture the user's goals and the decisions the team needs to align on. Give the user and a fresh agent enough context to draft a specification together. See the [usage guide](../../skills/plan-epic/README.md) for examples.

```mermaid
flowchart TD
    Start(["Start: plan-epic<br/>Check prerequisites"]) -->|New Epic| Goal["Identify the problem and the user's goal"]
    Start -->|Existing Epic| Read["Read the Epic and check eligibility"]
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
        Code["Explore repository code<br/>and current capabilities"]
        Dependencies["Review external dependencies<br/>and documented constraints"]
        External["Check configured sources for<br/>stakeholder needs and prior decisions"]
        Decisions["lookup-decision-records:<br/>Ask which prior choices constrain the Epic"]
        Verification["Identify verification skills<br/>and the outcomes they cover"]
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
    Assess -->|No| Ready{"Agree: Ready for specification?"}
    Ready -->|No| Grill["Grilling session: Ask user about<br/>unresolved scope, outcomes or constraints"]
    Grill -->|Reassess after each answer| Assess
    Ready -->|Yes| Draft["Draft: Plan verification and fill the Epic template"]

    Draft --> Preview["Show the full Epic, mapped status and Jira fields. Ask for approval."]
    Preview -->|User requests changes| Draft
    Preview -->|User approves| Recheck{"Still eligible and no new conflicts?"}
    Recheck -->|No or uncertain| Pause
    Recheck -->|Yes| Save["Publish: Create or update the Epic in Jira"]
    Save -->|Saved fields confirmed| Status[Reconcile intake for specification, not implementation readiness]
    Status --> Record["create-decision-record: Skip if duplicates can't be ruled out.<br/>Ask before saving a new qualifying choice."]
    Record --> Learn["For reusable feedback, offer a compact guideline update with separate approval"]
    Learn --> Key["Return the linked Epic key and title"]
    Key -.->|Handoff only| Next(["Direct user to create-epic-spec in a new session, then stop"])
```

**Ready for specification:** Could someone outside the project understand the initiative from Summary and Why? Could a fresh agent start the spec conversation without rediscovering the agreed direction, scope, decisions, outcomes and initial verification strategy? Leave detailed design to the specification. The Epic is not a collection of Tasks.

**Research:** Always investigate the repository. Group or split the parallel assignments as needed. Use only configured external sources and authorized supporting references. Keep findings in the session and cite contributing sources in the Epic. For incomplete decision lookup, ask only about outstanding choices that materially affect the Epic. For other inaccessible sources, ask whether to retry, accept user-provided information, use an authorized alternative or continue without it.

**Jira discovery:** Repeat discovery if scope changes materially. If discovery is incomplete, offer a provisional chat draft only. Wait for a successful search before broader research or publication.

**Publish:** Only Epics in the configured project's **To Do** category are editable. Recheck eligibility before updating. If the proposal changes, show the full draft again for approval.

**Handoff:** Never invoke the next skill automatically. If the work needs no further team agreement, offer [plan-task](plan-task.md) instead and let the user decide.
