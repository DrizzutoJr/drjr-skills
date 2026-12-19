# lookup-decision-records workflow

[Lookup](../../skills/lookup-decision-records/SKILL.md) runs after the calling workflow's discovery gate. Only the researcher sees the records.

```mermaid
flowchart TD
    Question["Ask a focused project question"] --> Store{"Store resolved and isolation available?"}
    Store -->|No| Block["Report the blocker; no inline lookup"]
    Store -->|Yes| Search["Read-only subagent searches the selected store"]
    Search -->|Incomplete access| Gap["Report what couldn't be checked"]
    Search -->|No match| None["Report scope checked"]
    Search -->|Matches| Scope["Check applicability, dates and replacements"]
    Scope --> Answer["Return the answer or conflict with citations, not records"]
```
