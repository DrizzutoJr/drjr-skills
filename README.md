# drjr-skills

A shared collection of skills for Claude Code and Pi that helps teams turn ideas into Jira issues, specifications and verified implementation PRs.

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

Run [`implement-epic`](skills/implement-epic/README.md) in [Claude Code or Pi with Epic supervision](#epic-implementation-requirements) using one Jira Epic key or URL. It works in an isolated worktree, opens a draft after validation and marks it ready for human review after automated reviews and verification. Follow progress in a private Slack thread. The final PR goes to your existing approval channel. It won't merge or deploy.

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

Open the consuming repository and run [`setup-drjr-skills`](skills/setup-drjr-skills/README.md). Setup checks approved systems read-only, [maps existing Jira statuses to the skills’ phases](skills/setup-drjr-skills/README.md#how-many-jira-statuses-do-i-need), discovers review and verification skills and reports missing dependencies. You can save independent settings now and rerun setup later to fill gaps without replacing existing choices.

Only `implement-epic` and the planned `implement-task` require pstack. Setup checks for it but can proceed without it.

- **Claude Code:** [Install the official pstack plugin](https://github.com/cursor/plugins/tree/main/pstack#install) and run `/pstack:setup-pstack`. For Epic implementation, check the [Claude Code requirements](#set-up-the-epic-owner-in-claude-code) below.
- **Pi:** Follow the [tested Pi setup](#set-up-pstack-in-pi) below. A [compatible integration](skills/_shared/pstack.md) preserves upstream pstack's setup workflow, playbooks and engineering instructions, changing only how they run in Pi.

Start a new session after running [setup-pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/setup-pstack/SKILL.md).

Setup offers to run [`add-external-resource`](skills/add-external-resource/README.md) for each source you want to register. You can also run it directly or mention a resource during a task. The agent finishes the task before offering to register it for future research.

### Epic implementation requirements

Use **one** persistent top-level session: [Claude Code](#set-up-the-epic-owner-in-claude-code) or [Pi](#set-up-pstack-in-pi). Keep it open for supervision. Both require nested delegation, independent review and permission to work in the dedicated implementation worktree. The orchestrator checks progress every 30 minutes while work is active, not as an execution deadline. A finished owner doesn't prove its workers stopped.

### Set up the Epic owner in Claude Code

Use the official `pstack@cursor-plugins` plugin in a normal Claude Code session, not `--bare`. No Pi installation is needed. Tested with Claude Code 2.1.308 and pstack 0.15.51.

```sh
claude plugin marketplace add cursor/plugins
claude plugin install pstack@cursor-plugins
claude plugin list
```

Run `/pstack:setup-pstack` and start a fresh session. Confirm the budget and role mappings in `~/.claude/rules/pstack-models.md`. Allow [nested subagents](https://code.claude.com/docs/en/sub-agents#let-subagents-spawn-their-own-subagents) at least two levels deep (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` ≥ 2 if set). The top-level session needs `Agent`, `ListAgents`, `SendMessage`, `TaskStop` and [scheduled tasks](https://code.claude.com/docs/en/scheduled-tasks) (`CronCreate`, `CronList`, `CronDelete`). Allow access to the assigned worktree, necessary project commands and this run's transcript evidence. Don't disable permission checks to get past a denied command.

**Check your setup:** Ask a fresh general-purpose agent to launch a message-only `pstack:poteto-agent`. Confirm the child is listed under that parent, returns its message and leaves the checkout unchanged. The root may need to stop a nested writer that its parent cannot stop.

The [official mapping](https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/docs/harness/claude-code.md) directs the owner to read and follow installed pstack skills. It maps non-Claude selections to the session model. A separate reviewer is mandatory and any fallback must be disclosed. Same-vendor review doesn't satisfy a spec explicitly requiring a different vendor. See [live test findings](docs/research/poteto-mode-dispatch.md#claude-code-live-pilot).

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

### Set up the Epic owner in Pi

For `implement-epic` only, use a persistent top-level Pi session. It launches a fresh Pi RPC session in the implementation worktree, verifies that `/skill:poteto-mode` actually activated and then authorizes that owner to start pstack workers. An ordinary subagent [can't activate the mode](docs/research/poteto-mode-dispatch.md). Keep both delegation levels available; if set, keep `PI_SUBAGENT_MAX_DEPTH` and `maxSubagentDepth` at least 2.

Install the two orchestrator extensions outside Pi's auto-loaded directories. Don't register them globally with `pi install`: children need the pstack packages above, not the supervisor.

```sh
npm install --prefix "$HOME/.local/share/drjr-epic-pi" --legacy-peer-deps --save-exact \
  @deathbeam/pi-delegate@0.0.97 pi-schedule-prompt@0.5.1
```

Save this [delegate profile](https://github.com/deathbeam/pi-packages/tree/9a95ac7fd85e6fd10beb85d289302a00e5af309d/packages/pi-delegate) as `~/.pi/agent/agents/epic-owner.md`. Replace the model with your configured pstack owner model and reasoning level. If upgrading, this replaces the previous foreground `owner.md` example. Don't use `pstack.poteto-agent` as the owner; it's the packaged worker.

```markdown
---
name: epic-owner
description: Own one Epic implementation in an independent Pi session.
model: openai/gpt-6.2-sol:medium
tools: read, bash, edit, write, subagent, bg_wait
---

Follow the assigned scope and pass its limits to every worker. Startup is read-only until the orchestrator authorizes engineering.
```

Configure [worker waits](#supervise-long-running-epic-work) below. From the consuming repository, launch the orchestrator like this each time:

```sh
ext="$HOME/.local/share/drjr-epic-pi/node_modules"
pi -e "$ext/@deathbeam/pi-delegate/index.ts" \
   -e "$ext/pi-schedule-prompt/src/index.ts"
```

Keep session saving and skill commands enabled. The startup check and worker scope are instructions, not a filesystem sandbox. Leave [scheduled prompts](https://github.com/tintinweb/pi-schedule-prompt/tree/27524c6852a1a7e0dc29a985f055becb6ce18509) bound to the current session. Use interactive Pi or a persistent RPC client, not print mode. Keep the session open: timers don't run while Pi is closed, and closing Pi doesn't guarantee all workers stop.

**Check your setup:** Ask Pi for a no-edit test using `delegate` with `epic-owner`, a task starting with `/skill:poteto-mode ` and no extra clone. Verify skill expansion and active mode in that delegate's saved session. Have Pi authorize one message-only `pstack.poteto-agent` worker, confirm the actual model and effort, and check that the reply reaches the owner and then the orchestrator. Start a fresh session for `/skill:implement-epic HOM-123`.

### Supervise long-running Epic work

For Pi, merge these example values into `~/.pi/agent/extensions/subagent/config.json`:

```json
{
  "waitTool": { "enabled": true, "defaultTimeoutMs": 1800000 },
  "timeoutMs": 21600000
}
```

The [wait window](https://github.com/nicobailon/pi-subagents/blob/f8248a7d0851df3dec8313764bd0be89d261003d/docs/configuration.md#waittool) lets `bg_wait` return early on completion or after 30 minutes without stopping the worker. The separate [run deadline](https://github.com/nicobailon/pi-subagents/blob/f8248a7d0851df3dec8313764bd0be89d261003d/docs/configuration.md#timeoutms) defaults to six hours in this example and also controls how long `pi -p` waits for background work at turn end. Agent or call settings can override the run default. The packaged `pstack.poteto-agent` sets four hours. Don't shorten run deadlines to match status checks. A timeout isn't a completed review.

## License

drjr-skills is licensed under [MIT](LICENSE) and adopts skills from:

- [Matt Pocock’s skills](https://github.com/mattpocock/skills) — [MIT License](skills/_shared/pocock-license.md), © 2026 Matt Pocock
- [pstack](https://github.com/cursor/plugins/tree/main/pstack) — [MIT License](skills/_shared/pstack-license.md), © 2026 Lauren Tan
