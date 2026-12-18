# drjr-skills

A shared collection of skills for Claude Code, Codex, and Pi that helps teams turn ideas into Jira issues an AI agent can act on.

## Available skills

- [`plan-epic`](skills/plan-epic/README.md) — Plan an initiative that needs a team-reviewed design before implementation.
- [`plan-task`](skills/plan-task/README.md) — Prepare a self-contained change that can go straight to implementation.

Each skill's README includes commands, example prompts and what to expect.

## Installation

Install the whole package using **one** of the methods below, then [configure the repository](docs/configuration.md) where you'll use the skills. All three harnesses share the same `skills/` directory and its `_shared/` references.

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

[MIT](LICENSE). The interview method adapts [Matt Pocock’s skills](docs/research/pocock-planning.md) under the [MIT license](skills/_shared/pocock-license.md). No separate installation is required.
