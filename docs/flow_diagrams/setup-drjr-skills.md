# setup-drjr-skills workflow

Run [setup-drjr-skills](../../skills/setup-drjr-skills/SKILL.md) explicitly to create or update `docs/agents/drjr.md` and the root `AGENTS.md` in the repository where you'll plan work. See the [usage guide](../../skills/setup-drjr-skills/README.md) for examples.

```mermaid
flowchart TD
    Start(["Run setup-drjr-skills"]) --> Pstack{"Native pstack installed, verification generator available and setup rule valid?"}
    Pstack -->|No or unknown| Block(["Stop: install pstack if needed, run setup-pstack and retry in a new session"])
    Pstack -->|Yes| Inspect["Read the repository instructions<br/>Check isolated subagent support"]
    Inspect --> Config{"Does drjr.md exist?"}
    Config -->|No| New["Start a new configuration"]
    Config -->|Yes| Existing["Preserve settings and sources<br/>Identify gaps and conflicts"]
    New --> Project["Establish one Jira project key"]
    Existing --> Project
    Project --> Systems["Collect Slack, GitHub, Jira and web directions<br/>including available implementation writes"]
    Systems --> Store["Confirm decision store: docs/decisions by default,<br/>another local directory or external source"]
    Store --> Verify["Look for project verification skills<br/>Warn if missing and continue"]
    Verify --> Specs["Confirm spec directory, proposal branch<br/>and Epic implementation branch patterns"]
    Specs --> Slack["Choose the Slack approval channel for all drjr PRs"]
    Slack --> Sources["Keep existing research sources<br/>or start with an empty list"]

    Sources --> Rule["Set AGENTS.md rules for reading drjr.md<br/>and delegating decision record access"]
    Rule --> Ready{"Both files ready?"}
    Ready -->|No| Ask["Ask only for missing details<br/>or unresolved decisions"]
    Ask -->|User answers| Ready
    Ready -->|No changes needed| Unchanged{Preview only?}
    Unchanged -->|Yes| Stop
    Unchanged -->|No| More
    Ready -->|Ready to create or update| Preview["Show both paths and<br/>proposed changes together"]
    Preview -->|Preview only or declined| Stop(["Stop without writing"])
    Preview -->|User requests changes| Revise["Revise and validate the proposal"]
    Revise --> Preview
    Preview -->|User approves| Recheck["Recheck for local edits"]
    Recheck -->|Proposal changed| Revise
    Recheck -->|Approval still applies| Save["Apply approved edits and verify<br/>drjr.md first, then AGENTS.md"]
    Save -->|Not verified| Failed(["Report the problem and stop"])
    Save -->|Verified| More{"Ask: Any external<br/>resources to add?"}
    More -->|Yes| Add["Run add-external-resource<br/>for one resource"]
    Add -->|Return to setup| More
    More -->|No more resources| Local{"Local GitHub decision store<br/>without a matching installation?"}
    Local -->|Yes| Offer{"Install decision numbering?"}
    Local -->|No| Done
    Offer -->|Skip| Done
    Offer -->|Auto-fix or check-only| Install["Prepare workflow and script<br/>Ask before changing existing files"]
    Install --> Done(["Summarize setup, sources, workflow<br/>outcome and remaining prerequisites"])
```

**Repository instruction:** Create `AGENTS.md` if missing. Preserve unrelated instructions and reuse equivalent rules. A missing rule needs approval even if `docs/agents/drjr.md` is already complete.

**Project changes:** If the Jira project changes, ask which existing project-specific directions and sources still apply. Don't silently carry them over or discard them.

**Readiness:** Require one Jira project, instructions for all four systems, one decision store, a spec directory, proposal and implementation branch patterns, and a Slack approval channel. Setup doesn't open or migrate records. A source list is optional. Pause on unanswered questions rather than saving a partial configuration. Missing or unknown isolated subagent support blocks planning, not saving the file. Flag missing owner, supervision or review capabilities in the active harness, or incompatibility with the fixed `main` base, for Epic implementation only.

**Resource loop:** Once the base configuration is verified or already complete, ask whether the user has any external resources to add. For each yes, run [add-external-resource](add-external-resource.md) for one resource, then ask again. Reuse any details the user already provided. A duplicate or skipped resource returns to the same prompt. Wait for an answer; proceed to the workflow offer only when the user says there are no more resources. Preview-only requests skip both steps.

**Optional workflow:** [Install the numbering workflow](../../skills/setup-drjr-skills/install-numbering.md) only in the repository holding the decisions. For external GitHub stores, provide the installation guide instead. Leave commits and repository settings to the user.

**Access:** Setup records instructions, not credentials. Only `add-external-resource` checks access to the selected resource.
