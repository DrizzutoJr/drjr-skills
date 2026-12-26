# setup-drjr-skills

After [installation](../../docs/installation.md), open the repository where you'll plan or implement work. Setup configures `docs/agents/drjr.md` and adds a direction to the root `AGENTS.md` to read that file whenever any drjr skill runs, explicitly or automatically.

You can save part of the configuration and finish later. For example, if Slack is offline, you can still configure Jira, decision storage and GitHub. Planning still needs local repository access, isolated subagents, one Jira project and directions for Slack, GitHub, Jira and the web. [Pstack](../../docs/installation.md#implementation-requirements) is required for implementation, not setup.

## Run the skill

`/skill:setup-drjr-skills`

Run the command alone for guided setup, or include what you already know:

```text
/skill:setup-drjr-skills Use Jira project HOM on example.atlassian.net
through the company Jira connector. Use the Acme Engineering Slack
connector, the GitHub CLI for example-org and the approved web reader
for specified URLs. Use the default spec directory and both default branch patterns.
Target release/next for approval. Announce PRs in #engineering-reviews.
Start without any extra research sources.
```

Rerun the same command to discover new settings, tools and skills. Setup checks existing choices again without replacing them or resetting custom values. To preview without writing, add “preview only.” To change an existing setup, describe just the change:

```text
/skill:setup-drjr-skills We now use the company GitHub connector for
example-org instead of the CLI. Keep the same project and sources.
```

## What does setup check?

Setup makes [read-only checks](checks.md) through the methods you authorize. It checks Jira project identity, Epic and Task fields and operations; Slack workspace, channel access and messaging features; GitHub repository, approval branch and PR capabilities; and the web reader if you supply a safe test URL. It never creates test issues, posts messages, joins channels or pushes branches.

You can supply names, keys or links. Before saving a new or changed Jira project or Slack approval channel, setup verifies read access and records the Jira site and project ID or Slack workspace ID and channel ID. It keeps the current key or channel name for reference. On reruns it proposes verified IDs for older settings and flags duplicate research sources without merging them.

It also looks for registered and unregistered reviews, app-driving verification skills, test tooling and missing execution dependencies, including pstack and supervision tools. It doesn't run or register skills. Use [create-review-skill](../create-review-skill/README.md) to register a reviewer or native `create-verification-skill` to add coverage.

The [readiness report](checks.md#workflow-readiness) covers planning, Epic specification, Epic implementation, Jira lifecycle transitions, PR announcements, automated reviews and verification separately. Each line shows what works, what needs attention and what to do next. For example, a connector might read a channel but lack support for broadcasting a thread reply. Setup records your approved directions, not temporary failures or credentials. Actual writes still require authorization at use time.

## How many Jira statuses do I need?

Keep your existing board. Even **To Do → In Progress → Done** works. Setup can map intake, blocked and ready work to To Do, implementation and human review to In Progress, and completed work to Done. The skills use the issue, spec, PR and lifecycle evidence to tell shared states apart. They don't infer readiness from a column.

Setup proposes [six mappings](../_shared/configuration.md#jira-statuses) separately for Epic and Task. Here's one possible Epic map (illustrative IDs):

```markdown
## Jira Statuses

### Epic (type ID 10)

- needs-planning: Human Needed (status ID 101, category new)
- blocked: Not Ready (status ID 102, category new)
- ready: Ready (status ID 103, category new)
- implementing: In Progress (status ID 104, category indeterminate)
- in-review: Review (status ID 105, category indeterminate)
- done: Done (status ID 106, category done)
```

Atlassian MCP v2 can list statuses by type without a sample issue. Setup flags unverified or changed mappings without replacing them. Jira controls manual creation's initial status. With transition access, the skills [apply routine events](../_shared/jira-status.md#apply-one-event) under the existing publication approval or invocation. Exceptional moves need a separate decision.

Want the six-status board or automatic updates after PR merges? See the independent [Jira installation options](../../jira/README.md). Setup only prepares local configuration and instructions. It never changes Jira.

## Pi implementation settings

Run `/skill:setup-drjr-skills Configure Pi implementation for this repository` as the project maintainer. Setup proposes two version-controlled files:

- `.pi/settings.json` — the native `pstack` budget, explicit model and reasoning effort for each role, and ordered reviewer panels.
- `.pi/agents/epic-owner.md` — the separate implementation owner's model, effort and startup instructions.

Review [the required choices](../_shared/pi-pstack.md#project-files) and commit the approved files together. Setup doesn't run `setup-pstack`, change personal settings or install extensions. Existing project choices are reused. Missing choices can be deferred without blocking planning or specs.

Developers and cloud agents use the same committed settings. Start Pi at the root of a trusted checkout with the [required extensions](../../docs/installation.md#set-up-pstack-in-pi) and provider access. If the project settings are missing or can't be honored, implementation stops instead of using personal defaults.

## Where should decisions live?

Setup asks where you keep decision records. Accept `docs/decisions` in this repository, choose another local directory, or identify an external store. For example:

```text
Use example-org/engineering on GitHub, directory decisions/identity on docs-stable.
Read through the configured GitHub connector. New records must go through
pull requests against docs-stable, never direct updates.
```

Setup saves the location and access directions in `## Decision Records`, not as a general research source. It adds instructions to `AGENTS.md` to delegate record access. It doesn't open, create or move records. Older files without the section use `docs/decisions`; an empty section means the choice is deferred. An inaccessible external store never causes a local copy to be created.

## Where do specs and PR announcements go?

Setup asks for five settings and saves them in `docs/agents/drjr.md`:

- **Epic Specs → Directory:** `docs/specs` by default. For example, [`create-epic-spec`](../create-epic-spec/README.md) writes `docs/specs/HOM-123.md`.
- **Epic Specs → Branch:** `<EPIC_ID>/epic-spec-proposal` by default. You can choose another pattern, such as `proposals/<EPIC_ID>` for `proposals/HOM-123`.
- **Pull Requests → Approval branch:** the existing remote branch that receives spec and implementation PRs, for example `release/next`. Choose it explicitly, even if it is the repository default.
- **Pull Requests → Epic implementation branch:** `<EPIC_ID>/implementation` by default. For example, `HOM-123/implementation`. Amendment branches append `-amend-1`, `-amend-2` and so on.
- **Pull Requests → Approval channel:** the Slack channel where all drjr skills announce PRs for engineering review. Choose a channel in the configured workspace. There is no default.

If your configuration predates **Approval branch**, rerun setup before creating a spec or implementing an Epic. No branch is assumed and existing PRs aren't retargeted. Implementation requires a spec on the approval branch or an explicitly authorized open proposal targeting it. Amendments still target the implementation branch.

Include the method for posting approved Task override and spec PR comments in the Jira access directions, or specify read-only access. Setup never posts a comment. [Epic implementation](../implement-epic/README.md) requires the [Pi owner setup](../../docs/installation.md#implementation-requirements) and also needs Git pushes, GitHub PR management, Jira comments and label updates, and private threaded Slack delivery to the initiator. If unavailable, setup reports the limitation; other skills don't need these implementation permissions.

Specify how to send Slack messages as well as how to read them, or choose read-only access. Setup won't ask again about a sender if you've chosen read-only. If posting is allowed, you might say, “Read threads with the workspace connector. For approved PR announcements, use Slack’s native Web API through our authorized bot integration.” This is useful if a connector reformats links or mentions. Never include a token in setup instructions.

Setup doesn't move files, create branches or register the approval channel as a research source.

## What happens next

[View the setup-drjr-skills workflow diagram](../../docs/flow_diagrams/setup-drjr-skills.md)

The skill asks about missing settings, then shows all applicable paths and proposed changes together for approval. It creates `AGENTS.md` if missing and reuses an equivalent instruction on later runs. An unchanged rerun reports findings without rewriting files. It doesn't install connectors or sign you in.

Once the configuration is saved or unchanged, even if some settings are deferred, setup asks:

> Do you have any external resources to add?

Each yes runs [add-external-resource](../add-external-resource/README.md) for one resource. It checks for duplicates and verifies read access before saving. Skip a blocked resource to continue with others. Setup asks again after each registration, duplicate or skip. Say “No more resources” to continue. Preview-only requests skip registration and installation. For local-only setup, registration is deferred.

## Optional GitHub workflow

If this repository stores the decisions and uses GitHub, setup finishes by asking:

> Would you like me to install the GitHub Actions workflow for decision numbering in this repository? Choose **auto-fix** (commits safe renames to eligible PR branches), **check-only** (reports conflicts without writing), or **skip**.

Setup uses your configured directory, copies the workflow and Python script into `.github/`, and asks before changing existing files. It skips a matching installation. It doesn't commit, push or change repository settings. After merging the files, [configure the required check](../../github/decision-records/README.md#protect-against-concurrent-merges) to catch concurrent merges.

If another repository stores the decisions, [install the workflow there](../../github/decision-records/README.md#install) instead. Skipping installation doesn't affect the rest of setup.
