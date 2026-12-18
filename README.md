# drjr-skills

A shared collection of skills for Claude Code, Codex, and Pi. All three harnesses use the same `skills/` directory.

## Plan work in Jira

Two explicitly invoked skills are available. Choose by the review the work needs, not the number of files it touches:

- [`plan-epic`](skills/plan-epic/SKILL.md) — agree on direction before the team reviews a design. The [Epic](skills/plan-epic/examples.md) feeds a separate specification, not a set of child Tasks.
- [`plan-task`](skills/plan-task/SKILL.md) — prepare a [self-contained Task](skills/plan-task/examples.md) when reviewing the implementation PR is sufficient. No separate spec.

In the repository you're planning for, `docs/agents/drjr.md` must identify one Jira project and explain how to use your existing Jira integration and any configured research sources. This package doesn't supply Jira access. If setup or search is unavailable, you can still draft in chat but can't publish.

Invoke a skill with an idea to create an issue or a Jira key or URL to refine one. For example:

- Claude Code: `/drjr:plan-epic Centralize employee sign-in` or `/drjr:plan-task HOM-123`
- Codex: `$drjr:plan-epic Centralize employee sign-in` or `$drjr:plan-task HOM-123`
- Pi: `/skill:plan-epic Centralize employee sign-in` or `/skill:plan-task HOM-123`

Both skills search for overlapping work, resolve open questions and show the full issue for approval before writing. Only issues in Jira's **To Do** category are editable. Start the next stage in a fresh session with the published key. `setup-drjr-skills`, `create-epic-spec` and the implementation skills are still planned.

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

Both skills start with [target and duplicate checks](skills/_shared/planning.md), then [research](skills/_shared/research.md). They load the [interview method](skills/_shared/grilling.md) only for unresolved decisions, [verification guidance](skills/_shared/verification.md) when drafting, and [publication instructions](skills/_shared/publication.md) only when preparing to publish. Examples are optional. The interview method adapts [Matt Pocock’s skills](docs/research/pocock-planning.md) under the [MIT license](skills/_shared/pocock-license.md); no separate installation is required.

## License

[MIT](LICENSE)
