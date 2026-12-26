# drjr-skills

Pi skills for turning ideas into Jira issues, specifications and verified implementation PRs.

Pi is the only supported harness. Its [project settings](docs/research/pstack-project-configuration.md#pi) let local and cloud agents use the repository’s pstack configuration without changing personal preferences.

## Installation

Follow the [Pi installation guide](docs/installation.md) to install drjr, add the [required extensions](docs/installation.md#required-pi-extensions) and connect your tools.

## Setup

Run [`setup-drjr-skills`](skills/setup-drjr-skills/README.md) in the repository where you'll work. You can save a partial configuration and rerun setup later. Only implementation needs [pstack and supervision](docs/installation.md#implementation-requirements).

## Which planning skill should I use?

**Should the team review a decision before implementation?**

- **Yes — use [`plan-epic`](skills/plan-epic/README.md).** An Epic captures the goal and scope so you and an agent can write a specification for the team to review.
- **No — use [`plan-task`](skills/plan-task/README.md).** A Task gives an agent everything it needs to implement and verify the change without a separate specification.

Applying an established decision can be a Task even at scale. A small change may warrant an Epic if it sets a precedent or changes a guarantee others rely on and would be costly to reverse.

The [planner](skills/_shared/planning.md#decide-when-the-team-should-review) recommends; the engineer decides. Choose a Task against an Epic recommendation and the planner records your reason in a Jira comment. The team still approves the implementation PR.

With separate permission after publication, either planner can save reusable feedback under `## Planning Guidelines` in that project's `docs/agents/drjr.md`. Keep this optional section concise: record only where the team’s preferences differ from the shared defaults, not an issue history.

## Jira lifecycle

Keep your board, install the [optional six-status workflow](jira/README.md), or add [merge automation](jira/automation/README.md) independently. Setup records project-specific Epic and Task mappings. Ready means an agent can start normally, not merely that someone opened a spec PR. Active runs stay In Progress through human waits. A verified implementation moves to Review; a merged implementation can move to Done. Without automation the team confirms merge outcomes manually.

## From Epic to reviewed spec

Run [`create-epic-spec`](skills/create-epic-spec/README.md) with a Jira Epic key to design the change, get independent security, logic and implementation-readiness reviews, and review the spec locally. With your approval, the skill opens a PR, links it in a comment on the Jira Epic and posts it to your team's Slack approval channel. Run it again with the same key to address feedback on that PR. Each published spec revision adds a new Epic comment summarizing what changed.

[Setup](skills/setup-drjr-skills/README.md#where-do-specs-and-pr-announcements-go) records the spec directory, proposal and implementation branch patterns, the approval branch for both PRs and the Slack approval channel. There is no default approval branch. If you installed an earlier version, rerun setup to add these settings.

## From Epic to implementation PR

Run [`implement-epic`](skills/implement-epic/README.md) in [Pi with Epic supervision](docs/installation.md#implementation-requirements) using one Jira Epic key or URL. It works in an isolated worktree, opens a draft after validation and marks it ready for human review after automated reviews and verification. Follow progress in a private Slack thread. The final PR goes to your existing approval channel. It won't merge or deploy.

## Implementation PR reviews

[Create a review skill](skills/create-review-skill/README.md) for a hosted or local reviewer. Register it in `docs/agents/drjr.md` in the order reviews should run. All registered reviews apply by default. Name exceptions in the Task or Epic spec.

## Decision records

Keep the reasons behind important project choices close to the code. [Setup](skills/setup-drjr-skills/README.md#where-should-decisions-live) defaults to `docs/decisions` in the consuming repository, or you can choose another directory or an external store.

No extra commands are needed. [Lookup](skills/lookup-decision-records/README.md) sends a focused question to an isolated subagent and returns a short, cited answer. [Creation](skills/create-decision-record/README.md) is reserved for lasting choices with meaningful trade-offs, not every issue. Planners ask first; unattended implementation records qualifying decisions automatically.

For teams working on parallel branches, the optional [GitHub workflow](github/decision-records/README.md) checks or fixes duplicate decision numbers on pull requests. Setup offers to install it at the end when decisions live in the current repository. For a shared external store, install it in the repository that holds the records.

## License

drjr-skills is licensed under [MIT](LICENSE) and adopts skills from:

- [Matt Pocock’s skills](https://github.com/mattpocock/skills) — [MIT License](skills/_shared/pocock-license.md), © 2026 Matt Pocock
- [pstack](https://github.com/cursor/plugins/tree/main/pstack) — [MIT License](skills/_shared/pstack-license.md), © 2026 Lauren Tan

## Installation guide

1. **[Install drjr in Pi](docs/installation.md#pi)** with the two required extensions for subagents and native questions.
2. **[Connect your tools](docs/installation.md#connect-your-tools).** Confirm which Jira, Slack, GitHub and web accounts or readers the project should use.
3. **[Configure the project](docs/installation.md#configure-the-project).** Open the target repository and run `/skill:setup-drjr-skills` in Pi. Review the proposed files before saving. For planning and specs, [verify your installation](docs/installation.md#verify-your-installation) and stop here.
4. **For implementation**, follow the [Pi instructions for pstack and supervision](docs/installation.md#set-up-pstack-in-pi). A maintainer [configures the models and owner once per repository](skills/setup-drjr-skills/README.md#pi-implementation-settings); developers and cloud agents use the committed files. Then [check implementation readiness](docs/installation.md#verify-your-installation).
