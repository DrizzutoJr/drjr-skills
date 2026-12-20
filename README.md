# drjr-skills

A shared collection of skills for Claude Code, Codex, and Pi that helps teams turn ideas into Jira issues and team-reviewed specifications an AI agent can act on.

## Which planning skill should I use?

**Does the team need to agree on the approach before work begins?**

- **Yes — use [`plan-epic`](skills/plan-epic/README.md).** An Epic captures the goal and scope so you and an agent can write a specification for the team to review.
- **No — use [`plan-task`](skills/plan-task/README.md).** A Task gives an agent everything it needs to implement and verify the change without a separate specification.

For example, deciding how all services should handle sign-in might need an Epic. Applying an agreed sign-in method to 100 services can still be one Task.

## From Epic to reviewed spec

Run [`create-epic-spec`](skills/create-epic-spec/README.md) with a Jira Epic key to design the change, get independent security, logic and implementation-readiness reviews, and review the spec locally. With your approval, the skill opens a PR, links it in a comment on the Jira Epic and posts it to your team's Slack approval channel. Run it again with the same key to address feedback on that PR. Each published spec revision adds a new Epic comment summarizing what changed.

[Setup](skills/setup-drjr-skills/README.md#where-do-specs-and-pr-announcements-go) records the spec directory, proposal branch pattern and Slack approval channel. If you installed an earlier version, rerun setup to add these settings.

## Implementation PR reviews

[Create a review skill](skills/create-review-skill/README.md) for a hosted or local reviewer. Register it in `docs/agents/drjr.md` in the order the planned implementation workflows should run it. All registered reviews apply by default. Name exceptions in the Task or Epic spec.

## Decision records

Keep the reasons behind important project choices close to the code. [Setup](skills/setup-drjr-skills/README.md#where-should-decisions-live) defaults to `docs/decisions` in the consuming repository, or you can choose another directory or an external store.

No extra commands are needed. [Lookup](skills/lookup-decision-records/README.md) sends a focused question to an isolated subagent and returns a short, cited answer. [Creation](skills/create-decision-record/README.md) is reserved for lasting choices with meaningful trade-offs, not every issue. Planners ask first; unattended implementation records qualifying decisions automatically.

For teams working on parallel branches, the optional [GitHub workflow](github/decision-records/README.md) checks or fixes duplicate decision numbers on pull requests. Setup offers to install it at the end when decisions live in the current repository. For a shared external store, install it in the repository that holds the records.

## Installation

Only `setup-drjr-skills` and the planned `implement-epic` and `implement-task` skills require pstack. Before using them, [install pstack](https://github.com/cursor/plugins/tree/main/pstack#install), run native [setup-pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/setup-pstack/SKILL.md) in the same harness and start a new session. Codex and Pi need a [compatible integration](skills/_shared/pstack.md).

Install the whole drjr package using **one** of the methods below. All three harnesses share the same `skills/` directory and its `_shared/` references.

Then open the repository where you'll plan work and run [`setup-drjr-skills`](skills/setup-drjr-skills/README.md). Setup offers to run [`add-external-resource`](skills/add-external-resource/README.md) for each source you want to register. You can also run it directly or mention a resource during a task. The agent finishes the task before offering to register it for future research.

### Install from a local checkout

Run the commands for your harness from the root of this repository. These are user-level installs. Keep the checkout in place so the harness can find it.

#### Claude Code

```sh
claude plugin marketplace add "$PWD"
claude plugin install drjr@drjr
claude plugin list
```

Start a new Claude Code session or run `/reload-plugins` in an existing session.

#### Codex

```sh
codex plugin marketplace add "$PWD"
codex plugin add drjr@drjr
codex plugin list --marketplace drjr
```

Start a new Codex session to load the plugin.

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

# Codex
codex plugin marketplace add DrizzutoJr/drjr-skills
codex plugin add drjr@drjr

# Pi
pi install git:github.com/DrizzutoJr/drjr-skills
```

## License

drjr-skills is licensed under [MIT](LICENSE) and adopts skills from:

- [Matt Pocock’s skills](https://github.com/mattpocock/skills) — [MIT License](skills/_shared/pocock-license.md), © 2026 Matt Pocock
- [pstack](https://github.com/cursor/plugins/tree/main/pstack) — [MIT License](skills/_shared/pstack-license.md), © 2026 Lauren Tan
