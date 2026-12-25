# setup-drjr-skills workflow

Run [setup-drjr-skills](../../skills/setup-drjr-skills/SKILL.md) explicitly to create or update `docs/agents/drjr.md` and the root `AGENTS.md` in the repository where you'll plan work. See the [usage guide](../../skills/setup-drjr-skills/README.md) for examples.

```mermaid
flowchart TD
    Start(["Run or rerun setup-drjr-skills"]) --> Inspect["Read the repository instructions and configuration"]
    Inspect --> Config{"Does drjr.md exist?"}
    Config -->|No| New["Start a new configuration"]
    Config -->|Yes| Existing["Preserve settings and sources<br/>Identify gaps and conflicts"]
    New --> Project["Confirm Jira project if known"]
    Existing --> Project
    Project --> Systems["Collect Slack, GitHub, Jira and web directions<br/>including available implementation writes"]
    Systems --> Store["Confirm decision store: docs/decisions by default,<br/>another local directory or external source"]
    Store --> Verify["Discover review and verification skills<br/>Check pstack, harness and dependencies"]
    Verify --> Pi{"Configure Pi implementation?"}
    Pi -->|Yes| Models["Confirm repository budget, roles,<br/>review panels and owner profile"]
    Pi -->|No or deferred| Specs
    Models --> Specs["Confirm spec directory, branch patterns,<br/>approval branch and Slack channel"]
    Specs --> Probe["Read-only Jira, Slack, GitHub and web checks<br/>for authorized targets"]
    Probe --> Map["Check Epic and Task statuses separately<br/>Confirm lifecycle mappings or opt-outs; offer optional admin guides"]
    Map --> Sources["Report gaps and duplicate sources<br/>Defer only dependent edits"]

    Sources --> Rule["Set AGENTS.md rules for reading drjr.md<br/>and delegating decision record access"]
    Rule --> Ready{"Any confirmed changes?"}
    Ready -->|No changes needed| Unchanged{Preview only?}
    Unchanged -->|Yes| Stop
    Unchanged -->|No| More
    Ready -->|Ready to create or update| Preview["Show all paths and<br/>proposed changes together"]
    Preview -->|Preview only or declined| Stop(["Stop without writing"])
    Preview -->|User requests changes| Revise["Revise and validate the proposal"]
    Revise --> Preview
    Preview -->|User approves| Recheck["Recheck for local edits"]
    Recheck -->|Proposal changed| Revise
    Recheck -->|Approval still applies| Save["Apply approved edits and verify<br/>drjr.md before AGENTS.md and any Pi files"]
    Save -->|Not verified| Failed(["Report the problem and stop"])
    Save -->|Verified| More{"Ask: Any external<br/>resources to add?"}
    More -->|Yes| Add["Run add-external-resource<br/>for one resource"]
    Add -->|Return to setup| More
    More -->|No more resources or offline| Local{"Local GitHub decision store<br/>without a matching installation?"}
    Local -->|Yes| Offer{"Install decision numbering?"}
    Local -->|No| Done
    Offer -->|Skip| Done
    Offer -->|Auto-fix or check-only| Install["Prepare workflow and script<br/>Ask before changing existing files"]
    Install --> Done(["Summarize setup, sources, workflow<br/>outcome and remaining prerequisites"])
```

**Repository instruction:** Create `AGENTS.md` if missing. Preserve unrelated instructions and reuse equivalent rules. A missing rule needs approval even if `docs/agents/drjr.md` is already complete.

**Pi:** Include the [repository model settings and owner profile](../../skills/_shared/pi-pstack.md) in the same approval. Never write personal configuration. Missing project choices block only Pi implementation.

**Identity:** Verify read access before saving a new or changed Jira site and project ID or Slack workspace and channel ID. If the Jira project or Slack workspace changes, ask which existing project-specific directions and sources still apply. Don't silently carry them over or discard them.

**Readiness:** Run [discovery](../../skills/setup-drjr-skills/checks.md) even on previews and unchanged reruns. Report missing capabilities and affected workflows. Offer to save the confirmed subset; leave unresolved choices for a later run. Spec and implementation PRs need an explicit approval branch. Setup doesn't open or migrate records.

**Resource loop:** Once the files are verified, including partial or unchanged configurations, ask whether the user has any external resources to add. For each yes, run [add-external-resource](add-external-resource.md) for one resource, then ask again. Reuse any details the user already provided. A duplicate or skipped resource returns to the same prompt. Wait for an answer; proceed to the workflow offer only when the user says there are no more resources. Preview-only requests skip both steps.

**Optional workflow:** [Install the numbering workflow](../../skills/setup-drjr-skills/install-numbering.md) only in the repository holding the decisions. For external GitHub stores, provide the installation guide instead. Leave commits and repository settings to the user.

**Access:** Setup records instructions, not credentials. System checks never grant write permission or replace the separate read check for each research source.
