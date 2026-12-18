# drjr-skills

A shared collection of skills for Claude Code, Codex, and Pi. All three harnesses use the same `skills/` directory.

**Status: scaffold only.** You can install the plugin or package now, but each planned skill will appear only after its `SKILL.md` file exists.

Claude Code and Codex use `drjr@drjr` (plugin name followed by marketplace name). Once `plan-epic` is implemented, invoke it with `/drjr:plan-epic` in Claude Code, `$drjr:plan-epic` in Codex, or `/skill:plan-epic` in Pi.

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

Once the scaffold is pushed to GitHub, you can install without a local checkout. Use these commands **instead of** the local install for your harness:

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

Each skill directory contains only a `.gitkeep` so Git tracks it. When implementing a skill, replace its `.gitkeep` with `SKILL.md`. Start with YAML frontmatter containing a `name` that matches the directory and a `description` explaining when to use the skill, then add the instructions. No per-harness copies are needed.

## License

[MIT](LICENSE)
