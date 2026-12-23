# drjr-skills

A shared collection of skills for Claude Code and Pi that helps teams turn ideas into Jira issues, specifications and verified implementation PRs.

## Which planning skill should I use?

**Does the team need to agree on the approach before work begins?**

- **Yes — use [`plan-epic`](skills/plan-epic/README.md).** An Epic captures the goal and scope so you and an agent can write a specification for the team to review.
- **No — use [`plan-task`](skills/plan-task/README.md).** A Task gives an agent everything it needs to implement and verify the change without a separate specification.

For example, deciding how all services should handle sign-in might need an Epic. Applying an agreed sign-in method to 100 services can still be one Task.

## From Epic to reviewed spec

Run [`create-epic-spec`](skills/create-epic-spec/README.md) with a Jira Epic key to design the change, get independent security, logic and implementation-readiness reviews, and review the spec locally. With your approval, the skill opens a PR, links it in a comment on the Jira Epic and posts it to your team's Slack approval channel. Run it again with the same key to address feedback on that PR. Each published spec revision adds a new Epic comment summarizing what changed.

[Setup](skills/setup-drjr-skills/README.md#where-do-specs-and-pr-announcements-go) records the spec directory, proposal and implementation branch patterns, and Slack approval channel. If you installed an earlier version, rerun setup to add these settings.

## From Epic to implementation PR

Run [`implement-epic`](skills/implement-epic/README.md) with one Jira Epic key or URL. It works in an isolated worktree, opens a draft after validation and marks it ready for human review after automated reviews and verification. Follow progress in a private Slack thread. The final PR goes to your existing approval channel. It won't merge or deploy.

## Implementation PR reviews

[Create a review skill](skills/create-review-skill/README.md) for a hosted or local reviewer. Register it in `docs/agents/drjr.md` in the order reviews should run. All registered reviews apply by default. Name exceptions in the Task or Epic spec.

## Decision records

Keep the reasons behind important project choices close to the code. [Setup](skills/setup-drjr-skills/README.md#where-should-decisions-live) defaults to `docs/decisions` in the consuming repository, or you can choose another directory or an external store.

No extra commands are needed. [Lookup](skills/lookup-decision-records/README.md) sends a focused question to an isolated subagent and returns a short, cited answer. [Creation](skills/create-decision-record/README.md) is reserved for lasting choices with meaningful trade-offs, not every issue. Planners ask first; unattended implementation records qualifying decisions automatically.

For teams working on parallel branches, the optional [GitHub workflow](github/decision-records/README.md) checks or fixes duplicate decision numbers on pull requests. Setup offers to install it at the end when decisions live in the current repository. For a shared external store, install it in the repository that holds the records.

## Installation

Install the whole drjr package using **one** of the methods below, then complete [setup](#setup). Both harnesses share the same `skills/` directory and its `_shared/` references.

### Install from a local checkout

Run the commands for your harness from the root of this repository. These are user-level installs. Keep the checkout in place so the harness can find it.

#### Claude Code

```sh
claude plugin marketplace add "$PWD"
claude plugin install drjr@drjr
claude plugin list
```

Start a new Claude Code session or run `/reload-plugins` in an existing session.

#### Pi

```sh
pi install "$PWD"
pi list
```

Pi reads the local checkout directly. Start a new session or run `/reload` after editing skills.

### Install from GitHub

Use these commands instead of the local install to get the version on the default branch:

```sh
# Claude Code
claude plugin marketplace add DrizzutoJr/drjr-skills
claude plugin install drjr@drjr

# Pi
pi install git:github.com/DrizzutoJr/drjr-skills
```

## Setup

### Configure pstack and the project

Only `setup-drjr-skills`, `implement-epic` and the planned `implement-task` require pstack.

- **Claude Code:** [Install the official pstack plugin](https://github.com/cursor/plugins/tree/main/pstack#install) and run `/pstack:setup-pstack`. Claude Code alone can't provide a different model vendor for cross-vendor review.
- **Pi:** Follow the [tested Pi setup](#set-up-pstack-in-pi) below. A [compatible integration](skills/_shared/pstack.md) preserves upstream pstack's setup workflow, playbooks and engineering instructions, changing only how they run in Pi.

Start a new session after running [setup-pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/setup-pstack/SKILL.md).

Open the repository where you'll plan or implement work and run [`setup-drjr-skills`](skills/setup-drjr-skills/README.md). Setup offers to run [`add-external-resource`](skills/add-external-resource/README.md) for each source you want to register. You can also run it directly or mention a resource during a task. The agent finishes the task before offering to register it for future research.

### Set up pstack in Pi

Tested with standalone Pi 1.10.0 and pstack 0.15.51:

```sh
pi install npm:pi-subagents@0.90.0
pi install npm:@holybaechu/pi-pstack@0.4.0
pi install npm:@holybaechu/pi-loop@0.1.1
pi list
```

Keep these versions together. `pi-subagents` 0.91.0 [changed the tools](https://github.com/nicobailon/pi-subagents/blob/ada4dc147625ea31552940842c69357b9e1c5483/CHANGELOG.md) the adapter uses to list models and resume agents.

In Pi, authenticate your providers with `/login` or API keys. For Epic implementation, verify that you can run models from at least two vendors, not just list them. Run `/skill:setup-pstack` and confirm the budget, role assignments and review panels. The adapter saves them under `pstack` in `~/.pi/agent/settings.json`. Use explicit `provider/model:level` values where effort matters: inheriting the model didn't always inherit its reasoning level.

### Enable nested delegation for Epic implementation

`implement-epic` requires **at least two levels of delegation**: the orchestrator starts a `poteto-mode` implementation owner, which must be able to start its own workers. If the owner can't delegate, implementation stops rather than switching to a single agent.

- **[Claude Code](https://code.claude.com/docs/en/sub-agents#let-subagents-spawn-their-own-subagents):** Version 2.1.219 and later allow three levels by default. If you've set `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`, use `2` or higher. The implementation owner must have access to the `Agent` tool.
- **Pi:** Keep `PI_SUBAGENT_MAX_DEPTH` and `maxSubagentDepth` at `2` or higher if set. Use a fresh [owner agent](https://github.com/nicobailon/pi-subagents/blob/f8248a7d0851df3dec8313764bd0be89d261003d/docs/agents.md), not the packaged `pstack.poteto-agent` worker. For example, save the following as `~/.pi/agent/agents/owner.md`. Replace the example extension path with the absolute path under the package location shown by `pi list`. A foreground owner must load the extension explicitly.

```markdown
---
name: owner
description: Own the delegated Epic implementation using native poteto-mode.
allowNestedSubagents: true
inheritSkills: true
extensions: /absolute/path/to/@holybaechu/pi-pstack/src/index.ts
timeoutMs: 18000000
---

Follow the orchestrator's scope and authority limits. Pass them to every worker.
```

**Check your setup:** In a fresh session, ask the owner to launch a worker that returns a short message without editing files. Confirm the worker replied to the owner and the owner relayed the result to the orchestrator. Check the actual model and effort in the session transcripts.

### Supervise long-running Epic work

Subagents report back as soon as they finish. The orchestrator checks progress on outstanding work every **30 minutes**, including nested workers through their implementation owner. The check-in is not a deadline or a reason to restart a healthy agent.

For standalone Pi, merge these example values into `~/.pi/agent/extensions/subagent/config.json`:

```json
{
  "waitTool": { "enabled": true, "defaultTimeoutMs": 1800000 },
  "timeoutMs": 21600000
}
```

The [wait window](https://github.com/nicobailon/pi-subagents/blob/f8248a7d0851df3dec8313764bd0be89d261003d/docs/configuration.md#waittool) lets `bg_wait` return early on completion or after 30 minutes without stopping the worker. The separate [run deadline](https://github.com/nicobailon/pi-subagents/blob/f8248a7d0851df3dec8313764bd0be89d261003d/docs/configuration.md#timeoutms) defaults to six hours in this example and also controls how long `pi -p` waits for background work at turn end. Agent or call settings can override the run default. The packaged `pstack.poteto-agent` sets four hours. Allow the owner enough time for all worker rounds and verification.

## License

drjr-skills is licensed under [MIT](LICENSE) and adopts skills from:

- [Matt Pocock’s skills](https://github.com/mattpocock/skills) — [MIT License](skills/_shared/pocock-license.md), © 2026 Matt Pocock
- [pstack](https://github.com/cursor/plugins/tree/main/pstack) — [MIT License](skills/_shared/pstack-license.md), © 2026 Lauren Tan
