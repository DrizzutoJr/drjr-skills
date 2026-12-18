# Configure the repository

[Install drjr-skills](../README.md#installation), then configure the repository where the work will happen. The suite requires local repository access, a harness that can dispatch isolated subagents, and access to **Slack, GitHub, Jira and the web**. All four systems must be configured even if a particular request uses only some. Use the connectors, CLIs or other approved tools available in your environment.

Until `setup-drjr-skills` is available, create `docs/agents/drjr.md` in the **consuming repository**. Keep the project, access instructions and source list together. Replace the illustrative values below with working instructions. Keep credentials out of this file.

```markdown
# Project

Jira project: HOM

## External Systems

- **Slack:** Use the workspace connector for Acme Engineering. Read thread replies.
- **GitHub:** Use the authenticated GitHub CLI for the example-org organization.
- **Jira:** Use the company Jira connector at https://example.atlassian.net.
- **Web:** Use the approved web reader for the specified URLs.

## Research Sources

### Platform engineering

- **Location:** #platform-engineering
- **Access:** Slack
- **Description:** Discussions about shared services and infrastructure decisions.
- **Research when:** Always for Epics; for Tasks affecting shared services.
- **Guidance:** Check whether later replies changed the initial proposal.

### Reference application

- **Location:** example-org/reference-app
- **Access:** GitHub
- **Description:** Working example of employee sign-in.
- **Research when:** Investigating employee authentication.

### Vendor documentation

- **Location:** https://docs.example.com/identity/
- **Access:** Web
- **Description:** Supported identity provider settings.
- **Research when:** Changes to sign-in or account provisioning.
- **Guidance:** Match the deployed version.
```

Use one Jira project per repository; several repositories can share a project. Each source has a name, location, access system, description and natural-language selection rule. `Guidance` is optional. Reference the system by name rather than repeating its access instructions. The local repository and initial Jira project search need no entries. Web access does **not** authorize general searches.

## How planning uses these sources

1. A dedicated investigator checks Jira first, even for updates. The planner waits and asks you to resolve meaningful overlaps before any wider research.
2. The planner always delegates repository research and selects relevant registered sources. Independent investigations can run in parallel. Investigators receive only their question, necessary context, assigned locations and access guidance. They can follow authorized supporting references, not expand the search on their own.
3. The planner asks you to resolve conflicting evidence and delegates focused follow-ups during the interview. Findings stay in the session; no research files are generated. The approved Jira description credits contributing sources and explains what each established.

Missing prerequisites stop planning. The skills don't probe every service on startup. If a configured source becomes unavailable, choose whether to restore access and retry, provide the information, use an authorized alternative or proceed without it. If Jira discovery cannot finish, you can request a provisional chat draft, but wider research and publication wait for the checks to succeed.
