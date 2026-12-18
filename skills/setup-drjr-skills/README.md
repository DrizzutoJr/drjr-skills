# setup-drjr-skills

After [installation](../../README.md#installation), open the repository where you'll plan work. Setup configures `docs/agents/drjr.md` and adds a direction to the root `AGENTS.md` to read that file first whenever any drjr skill runs, explicitly or automatically.

Planning requires local repository access, isolated subagents, one Jira project and access instructions for Slack, GitHub, Jira and the web. All four systems are required even if you register no extra sources.

## Run the skill

- Claude Code: `/drjr:setup-drjr-skills`
- Codex: `$drjr:setup-drjr-skills`
- Pi: `/skill:setup-drjr-skills`

Run the command alone for guided setup, or include what you already know:

```text
/drjr:setup-drjr-skills Use Jira project HOM on example.atlassian.net
through the company Jira connector. Use the Acme Engineering Slack
connector, the GitHub CLI for example-org and the approved web reader
for specified URLs. Start without any extra research sources.
```

To change an existing setup, describe just the change:

```text
/drjr:setup-drjr-skills We now use the company GitHub connector for
example-org instead of the CLI. Keep the same project and sources.
```

## Where should decisions live?

Setup asks where you keep decision records. Accept `docs/decisions` in this repository, choose another local directory, or identify an external store. For example:

```text
Use example-org/engineering on GitHub, directory decisions/identity on main.
Read through the configured GitHub connector. New records must go through
pull requests against main, never direct updates.
```

Setup saves the location and access directions in `## Decision Records`, not as a general research source. It adds instructions to `AGENTS.md` to delegate record access. It doesn't open, create or move records. If you haven't configured a store, existing installations use `docs/decisions`. An inaccessible external store never causes a local copy to be created.

## What happens next

[View the setup-drjr-skills workflow diagram](../../docs/flow_diagrams/setup-drjr-skills.md)

The skill asks about missing settings, then shows both paths and any proposed changes together for approval. It creates `AGENTS.md` if missing and reuses an equivalent instruction on later runs. It records access instructions, not credentials. It doesn't install connectors, sign you in or test every service.

Once the configuration is saved or already complete, setup asks:

> Do you have any external resources to add?

Each yes runs [add-external-resource](../add-external-resource/README.md) for one resource and checks access to it. Setup asks again after each registration, duplicate or skip. Say “No more resources” to finish and get a summary. Preview-only requests skip this step.
