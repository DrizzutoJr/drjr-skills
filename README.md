# drjr-skills

A shared collection of skills for Claude Code, Codex, and Pi. All three harnesses use the same `skills/` directory.

## Plan work in Jira

Two explicitly invoked skills are available. Choose by the review the work needs, not the number of files it touches:

- [`plan-epic`](skills/plan-epic/SKILL.md) — agree on direction before the team reviews a design. The [Epic](skills/plan-epic/examples.md) feeds a separate specification, not a set of child Tasks.
- [`plan-task`](skills/plan-task/SKILL.md) — prepare a [self-contained Task](skills/plan-task/examples.md) when reviewing the implementation PR is sufficient. No separate spec.

Before using either skill, [configure the repository](#configure-the-repository) you want to plan for. This package supplies instructions, not external system access.

Invoke a skill with an idea to create an issue or a Jira key or URL to refine one. For example:

- Claude Code: `/drjr:plan-epic Centralize employee sign-in` or `/drjr:plan-task HOM-123`
- Codex: `$drjr:plan-epic Centralize employee sign-in` or `$drjr:plan-task HOM-123`
- Pi: `/skill:plan-epic Centralize employee sign-in` or `/skill:plan-task HOM-123`

Both skills search for overlapping work, resolve open questions and show the full issue for approval before writing. Only issues in Jira's **To Do** category are editable. Start the next stage in a fresh session with the published key. `setup-drjr-skills`, `create-epic-spec` and the implementation skills are still planned.

## Configure the repository

The suite requires local repository access, a harness that can dispatch isolated subagents, and access to **Slack, GitHub, Jira and the web**. All four systems must be configured even if a particular request uses only some. Use whatever connectors, CLIs or other approved tools work in your environment.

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

### How research works

1. A dedicated investigator checks Jira first, even for updates. The planner waits and asks you to resolve meaningful overlaps before any wider research.
2. The planner always delegates repository research and selects relevant registered sources. Independent investigations can run in parallel. Investigators receive only their question, necessary context, assigned locations and access guidance. They can follow authorized supporting references, not expand the search on their own.
3. The planner asks you to resolve conflicting evidence and delegates focused follow-ups during the interview. Findings stay in the session; no research files are generated. The approved Jira description credits contributing sources and explains what each established.

Missing prerequisites stop planning. The skills don't probe every service on startup. If a configured source becomes unavailable, choose whether to restore access and retry, provide the information, use an authorized alternative or proceed without it. If Jira discovery cannot finish, you can request a provisional chat draft, but wider research and publication wait for the checks to succeed.

## Install from a local checkout

Run the commands for your harness from the root of this repository. These are user-level installs. Keep the checkout in place so the harness can find it.

### Claude Code

```sh
claude plugin marketplace add "$PWD"
claude plugin install drjr@drjr
claude plugin list
```

Start a new Claude Code session or run `/reload-plugins` in an existing session.

### Codex

```sh
codex plugin marketplace add "$PWD"
codex plugin add drjr@drjr
codex plugin list --marketplace drjr
```

Start a new Codex session to load the plugin.

### Pi

```sh
pi install "$PWD"
pi list
```

Pi reads the local checkout directly. Start a new session or run `/reload` after editing skills.

## Install from GitHub

Use these commands **instead of** the local install to get the version on the default branch:

```sh
# Claude Code
claude plugin marketplace add DrizzutoJr/drjr-skills
claude plugin install drjr@drjr

# Codex
codex plugin marketplace add DrizzutoJr/drjr-skills
codex plugin add drjr@drjr

# Pi
pi install git:github.com/DrizzutoJr/drjr-skills
```

## Repository layout

```text
.claude-plugin/                   Claude Code plugin and marketplace manifests
.codex-plugin/plugin.json         Codex plugin manifest
.agents/plugins/marketplace.json  Codex marketplace manifest
package.json                      Pi package manifest
skills/
  _shared/                        Planning references loaded by stage
  setup-drjr-skills/
  add-external-source/
  create-review-skill/
  create-prove-it-skill/
  create-adr/
  search-adrs/
  plan-epic/
  create-epic-spec/
  implement-epic/
  plan-task/
  implement-task/
```

Install the whole package so each skill can read its sibling `_shared/` references. Directories containing only `.gitkeep` are placeholders for future skills.

Both skills load [planning checks](skills/_shared/planning.md) and [research orchestration](skills/_shared/research/orchestration.md). Only subagents load the [investigator instructions](skills/_shared/research/investigator.md). The planner loads the [interview method](skills/_shared/grilling.md) for unresolved decisions, [verification guidance](skills/_shared/verification.md) when drafting, and [publication instructions](skills/_shared/publication.md) when preparing to publish. Examples are optional. The interview method adapts [Matt Pocock’s skills](docs/research/pocock-planning.md) under the [MIT license](skills/_shared/pocock-license.md); no separate installation is required.

## License

[MIT](LICENSE)
