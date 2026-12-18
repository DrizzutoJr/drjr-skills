# create-decision-record workflow

[Creation](../../skills/create-decision-record/SKILL.md) runs within the caller's write permissions. Jira publication never authorizes a decision record on its own.

```mermaid
flowchart TD
    Choice{"Settled, consequential choice<br/>with non-obvious rationale?"} -->|No| Skip["No write"]
    Choice -->|Yes| Lookup["Delegate a duplicate and conflict check"]
    Lookup -->|Already covered| Cite["Cite existing record"]
    Lookup -->|Incomplete or unresolved| Block["Report blocker without writing"]
    Lookup -->|New or explicit replacement| Mode{"Unattended implementation?"}
    Mode -->|No| Ask["Ask for separate approval"]
    Ask -->|Declined| Skip
    Ask -->|Approved| Writer
    Mode -->|Yes| Writer["Isolated writer rechecks the store and next number"]
    Writer -->|Unable to write safely| Block
    Writer -->|Authorized| Save["Create and verify one dated record"]
    Save --> Result["Report path or verification problem only"]
```
