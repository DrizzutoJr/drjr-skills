# add-external-resource workflow

[add-external-resource](../../skills/add-external-resource/SKILL.md) registers a resource under `Research Sources` in `docs/agents/drjr.md`. A direct request starts registration immediately. A mention during another task triggers an offer, not a write. See the [usage guide](../../skills/add-external-resource/README.md) for examples.

```mermaid
flowchart TD
    Direct(["Direct request or invocation"]) --> Setup
    Mention(["Resource mentioned<br/>during another task"]) --> Finish["Finish the task and deliver the result"]
    Finish --> Offer{"Ask: Add this resource<br/>for future planning?"}
    Offer -->|No or no answer| Stop(["No access check or edit"])
    Offer -->|Yes| Setup{"Is drjr.md configured?"}

    Setup -->|No| Missing(["Explain what's missing<br/>Point to setup-drjr-skills"])
    Setup -->|Yes| Identify["Check for local duplicates"]
    Identify -->|Duplicate| Existing(["Show existing entry and stop"])
    Identify -->|Candidate or update| Resolve["Resolve identity and scope<br/>Recheck for duplicates"]
    Resolve -->|Duplicate| Existing
    Resolve -->|Unverified identity| Blocked
    Resolve -->|New or requested update| Read{"Matching read<br/>this session?"}
    Read -->|No| Check["Check read access to this resource only"]
    Check -->|Cannot verify| Blocked["Explain the blocker and pause<br/>Leave drjr.md unchanged"]
    Blocked -->|User resolves blocker| Identify
    Check -->|Verified| Details
    Read -->|Yes, reuse the result| Details["Fill in the source details<br/>from the conversation and evidence"]

    Details -->|Missing fields| Ask["Ask only for missing details,<br/>such as when to use the source"]
    Ask -->|User answers| Details
    Details -->|Complete| Change{"New entry or update?"}
    Change -->|Update| Review["Show the proposed change<br/>and ask for approval"]
    Review -->|Declined| Cancel(["Leave the entry unchanged"])
    Review -->|Approved| Save
    Change -->|New entry, already authorized| Save["Recheck for duplicates and save<br/>under Research Sources in drjr.md"]
    Save --> Verify["Verify exactly one matching entry"]
    Verify -->|Confirmed| Done(["Report the source, rule and path"])
    Verify -->|Not confirmed| Error(["Report the problem"])
```

**When to offer:** Only offer resources the user supplied or discussed, even without a URL. Skip known registrations, the current repository, ordinary Jira planning targets and links found only by investigators. For multiple candidates, ask once which to add. Don't repeat a declined offer.

**Identity:** Match Slack workspace and channel IDs or Jira site and project ID, plus the exact thread or issue where applicable. Resolve ambiguous older entries before editing.

**Access:** A successful read of the exact resource through the configured system counts, including a confirmed investigator read. A pasted excerpt or login screen doesn't. If the location changes, verify the new scope before saving.

**Registration:** Record a name, `Location`, `Access`, `Description` and `Research when`. `Guidance` is optional. A direct request or accepted offer authorizes a new entry without a second prompt. Resolve conflicts with the user and get approval for any revised edit. Preview-only requests stop before writing. See the [source entry template](../../skills/_shared/configuration.md#research-source).
