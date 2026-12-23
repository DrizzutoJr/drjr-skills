# setup-drjr-skills

After [installation](../../README.md#installation), open the repository where you'll plan or implement work. Setup configures `docs/agents/drjr.md` and adds a direction to the root `AGENTS.md` to read that file whenever any drjr skill runs, explicitly or automatically.

Planning requires local repository access, isolated subagents, one Jira project and access instructions for Slack, GitHub, Jira and the web. All four systems are required even if you register no extra sources.

## Run pstack setup first

Install [pstack for your harness](../../README.md#configure-pstack-and-the-project) and run its native `setup-pstack` (Claude Code: `/pstack:setup-pstack`). Start a new session before running drjr setup. This is per user and harness, not per repository.

Setup checks [pstack installation and configuration](../_shared/pstack.md) before any project work, including previews and updates. It stops if the native verification skill generator is unavailable or it can't confirm `setup-pstack` completed.

Pstack's offer to generate verification skills is optional. If the project has none, drjr warns and recommends native `create-verification-skill`. An existing app harness can be reused. No review or Prove It skills are required.

## Run the skill

- Claude Code: `/drjr:setup-drjr-skills`
- Pi: `/skill:setup-drjr-skills`

Run the command alone for guided setup, or include what you already know:

```text
/drjr:setup-drjr-skills Use Jira project HOM on example.atlassian.net
through the company Jira connector. Use the Acme Engineering Slack
connector, the GitHub CLI for example-org and the approved web reader
for specified URLs. Use the default spec directory and both default branch patterns.
Announce PRs in #engineering-reviews. Start without any extra research sources.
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

## Where do specs and PR announcements go?

Setup asks for four settings and saves them in `docs/agents/drjr.md`:

- **Epic Specs → Directory:** `docs/specs` by default. For example, [`create-epic-spec`](../create-epic-spec/README.md) writes `docs/specs/HOM-123.md`.
- **Epic Specs → Branch:** `<EPIC_ID>/epic-spec-proposal` by default. You can choose another pattern, such as `proposals/<EPIC_ID>` for `proposals/HOM-123`.
- **Pull Requests → Epic implementation branch:** `<EPIC_ID>/implementation` by default. For example, `HOM-123/implementation`. Amendment branches append `-amend-1`, `-amend-2` and so on.
- **Pull Requests → Approval channel:** the Slack channel where all drjr skills announce PRs for engineering review. Choose a channel in the configured workspace. There is no default.

Epic implementation always targets `main`. If your team uses a different spec base, you can still create and review specs there. Before implementation, the spec must reach `main` or be in an explicitly authorized open proposal targeting `main`.

Include the method for posting approved spec PR comments in the Jira access directions, or specify read-only access. Setup never posts a comment. [Epic implementation](../implement-epic/README.md) requires the [owner setup for Claude Code or Pi](../../README.md#epic-implementation-requirements) and also needs Git pushes, GitHub PR management, Jira comments and label updates, and private threaded Slack delivery to the initiator. If unavailable, record the limitation; other skills don't need these implementation permissions.

Specify how to send Slack messages as well as how to read them. For example, “Read threads with the workspace connector. For approved PR announcements, use Slack’s native Web API through our authorized bot integration.” This is useful if a connector reformats links or mentions. Never include a token in setup instructions.

Rerun setup to fill missing settings or change them. Setup preserves confirmed values, doesn't move files or create branches, and doesn't send a message or add the approval channel as a research source.

## What happens next

[View the setup-drjr-skills workflow diagram](../../docs/flow_diagrams/setup-drjr-skills.md)

The skill asks about missing settings, then shows both paths and any proposed changes together for approval. It creates `AGENTS.md` if missing and reuses an equivalent instruction on later runs. It records access instructions, not credentials. It doesn't install connectors, sign you in or test every service.

Once the configuration is saved or already complete, setup asks:

> Do you have any external resources to add?

Each yes runs [add-external-resource](../add-external-resource/README.md) for one resource and checks access to it. Setup asks again after each registration, duplicate or skip. Say “No more resources” to continue. Preview-only requests skip registration and installation.

## Optional GitHub workflow

If this repository stores the decisions and uses GitHub, setup finishes by asking:

> Would you like me to install the GitHub Actions workflow for decision numbering in this repository? Choose **auto-fix** (commits safe renames to eligible PR branches), **check-only** (reports conflicts without writing), or **skip**.

Setup uses your configured directory, copies the workflow and Python script into `.github/`, and asks before changing existing files. It skips a matching installation. It doesn't commit, push or change repository settings. After merging the files, [configure the required check](../../github/decision-records/README.md#protect-against-concurrent-merges) to catch concurrent merges.

If another repository stores the decisions, [install the workflow there](../../github/decision-records/README.md#install) instead. Skipping installation doesn't affect the rest of setup.
