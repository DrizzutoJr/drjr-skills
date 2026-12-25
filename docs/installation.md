# Installation

This guide assumes Pi is installed and signed in. Install the whole drjr package so the skills can find their shared instructions. Then [configure each project](#configure-the-project) where you'll use them.

- **Setup only:** Start with Git, a local checkout and drjr. You can save a partial configuration without connectors.
- **Planning and specs:** Add isolated subagents and [access to Jira, Slack, GitHub and the web](#connect-your-tools). Spec review runs three independent agents in parallel.
- **Implementation:** [Configure pstack and supervision](#implementation-requirements). `implement-task` is not yet available.

The shell examples use macOS or Linux. Install [Git](https://git-scm.com/downloads) if `git --version` fails. For a local drjr install, run the local commands from the root of a checkout of **this** repository and keep it in place. For a GitHub install, use the default branch instead.

## Pi

Install drjr from **one** source:

- GitHub: `pi install git:github.com/DrizzutoJr/drjr-skills`
- Local checkout: `pi install "$PWD"`

### Required Pi extensions

Install both extensions globally for [isolated subagents](https://github.com/nicobailon/pi-subagents) and [native questions](https://github.com/juicesharp/rpiv-mono/tree/main/packages/rpiv-ask-user-question). Review them first: they run with your local permissions.

```sh
pi install npm:pi-subagents@0.90.0
pi install npm:@juicesharp/rpiv-ask-user-question@2.16.0
pi list
```

Check that `pi list` shows drjr and both extensions. Pi reads local installs directly; run `/reload` after editing a skill. For implementation, also install the [four additional Pi extensions](#set-up-pstack-in-pi) under Implementation requirements.

### Check native questions in Pi

Start a fresh Pi session in the host you'll actually use. Try: **“Use `ask_user_question` to ask whether I prefer tea or coffee. Don't change anything.”**

In the terminal, the extension renders a questionnaire. In RPC hosts such as T3 Code, it uses the host's native dialogs one question at a time. Multi-select answers use typed numbers in RPC mode. If you only see chat, check that the same Pi installation loaded the extension and that the host exposes the tool and supports RPC dialogs. A skill instruction alone can't add the tool. Chat remains a supported fallback.

## Connect your tools

Use the methods your organization approves. If your host already supplies a connector, check its account and capabilities there rather than configuring it twice. For standalone Pi, replace the example name and URL below with an approved HTTP MCP server. Repeat for each service, then use `/mcp` in Pi to sign in and check the connection.

```sh
pi mcp add jira --url https://example.com/mcp
pi mcp list
```

Use the [Pi MCP](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/mcp.md) instructions for other transports or authentication. Keep credentials out of repository files.

- **Jira:** Identify one site and project. Check project, issue and comment reads and search. Publishing needs issue creation or editing and the applicable fields. Spec sharing needs comments; implementation needs comments and label updates.
- **Slack:** Identify the workspace and approval channel. Verify channel history and thread access. Announcements need a sender that preserves formatting, links, mentions and broadcast replies. Implementation also needs private threaded updates visible to the initiating user.
- **GitHub:** Configure Git access to the repository and an approved PR tool. For example, install the [GitHub CLI](https://cli.github.com/), run `gh auth login`, then check `gh auth status` and `gh repo view` from the project. Sharing needs branch pushes and PR management, including draft and ready states for implementation.
- **Web:** Choose a reader for authorized URLs and supporting references. Supply a safe test URL if you want setup to check connectivity.

Read access doesn't grant write access. For the exact checks and remedies, see [setup checks](../skills/setup-drjr-skills/checks.md).

## Configure the project

Open the repository where you'll plan or implement work. Run `/skill:setup-drjr-skills` in a fresh Pi session.

Add `preview only` to check discovery without writing. Have the Jira site and project key, the existing PR target branch (no default), Slack channel and permitted access methods ready. [Guided setup](../skills/setup-drjr-skills/README.md) checks approved systems read-only, discovers review and verification skills, and previews `docs/agents/drjr.md`, the root `AGENTS.md` and any [Pi implementation settings](#set-up-pstack-in-pi) together for approval. Rerun it after adding tools or permissions.

Setup also offers [research source registration](../skills/add-external-resource/README.md) and optional [GitHub decision numbering](../github/decision-records/README.md). You can also run `add-external-resource` directly or mention a resource during a task. The agent finishes the task before offering to register it.

For planning and specs, stop here once setup reports the workflow ready. For implementation, complete the steps below and rerun setup to check readiness.

## Implementation requirements

Keep one persistent top-level Pi session open for supervision. Implementation requires nested delegation, independent review and permission to work in the dedicated implementation worktree. The orchestrator checks progress every 30 minutes while work is active, not as an execution deadline. A finished owner doesn't prove its workers stopped.

Install the project's own build and test dependencies, including any services needed to exercise the app. To configure automated PR reviews, use [create-review-skill](../skills/create-review-skill/README.md) with an existing reviewer that supports drafts. For missing app verification coverage, use pstack's native `create-verification-skill`.

### Set up pstack in Pi

Pi implementation requires four extensions in addition to the [two installed earlier](#required-pi-extensions): pstack, loop support and [two supervisor extensions](#set-up-the-epic-owner-in-pi). The tested combination is standalone Pi 1.10.0 and pstack 0.15.51.

Install pstack and loop support globally:

```sh
pi install npm:@holybaechu/pi-pstack@0.4.0
pi install npm:@holybaechu/pi-loop@0.1.1
pi list
```

Use these versions with `pi-subagents@0.90.0`. `pi-subagents` 0.91.0 [changed the tools](https://github.com/nicobailon/pi-subagents/blob/ada4dc147625ea31552940842c69357b9e1c5483/CHANGELOG.md) the adapter uses to list models and resume agents.

Restart Pi and authenticate your providers with `/login` or API keys. Verify that you can run models from at least two vendors, not just list them. **Don't run `/skill:setup-pstack` for this project.** The [Pi adapter](research/pstack-project-configuration.md#pi) reads the repository's model choices directly.

**Once per repository:** From the project root, run `/skill:setup-drjr-skills Configure Pi implementation for this repository`. Choose the team budget, explicit models and efforts for each role, review panels and implementation owner. Review and commit both [project files](../skills/setup-drjr-skills/README.md#pi-implementation-settings) together. Changing the budget alone doesn't change role assignments.

**On each developer machine or cloud runner:** Use a fresh Pi session at the root of a trusted checkout containing both files. Pi merges project settings over personal settings, so setup requires every role in the repository. No personal pstack model sheet is needed. Don't auto-trust unfamiliar checkouts. A missing project file, inaccessible model or unexpected substitution blocks implementation; fix the environment or review a project change rather than overriding the policy locally.

### Set up the Epic owner in Pi

For `implement-epic` only, use a persistent top-level Pi session. It launches a fresh Pi RPC session in the implementation worktree, verifies that `/skill:poteto-mode` actually activated and then authorizes that owner to start pstack workers. An ordinary subagent [can't activate the mode](research/poteto-mode-dispatch.md). Keep both delegation levels available; if set, keep `PI_SUBAGENT_MAX_DEPTH` and `maxSubagentDepth` at least 2.

Install the two required supervisor extensions separately with npm, **not** with `pi install`. Keep them outside Pi's auto-loaded directories so only the Epic orchestrator loads them, not its workers.

```sh
npm install --prefix "$HOME/.local/share/drjr-epic-pi" --legacy-peer-deps --save-exact \
  @deathbeam/pi-delegate@0.0.97 pi-schedule-prompt@0.5.1
```

These extensions won’t appear in `pi list`.

The [delegate extension](https://github.com/deathbeam/pi-packages/tree/9a95ac7fd85e6fd10beb85d289302a00e5af309d/packages/pi-delegate) loads the repository's [owner profile](../skills/_shared/pi-pstack.md#project-files) from `.pi/agents/epic-owner.md`. If you previously used a personal profile, leave it in place. Verify that the project profile is the one selected. The owner launches `pstack.poteto-agent` as a worker, not as the owner.

Configure [worker waits](#supervise-long-running-epic-work) below before starting the session. From the consuming repository, launch the orchestrator like this each time:

```sh
ext="$HOME/.local/share/drjr-epic-pi/node_modules"
pi -e "$ext/@deathbeam/pi-delegate/index.ts" \
   -e "$ext/pi-schedule-prompt/src/index.ts"
```

Keep session saving and skill commands enabled. The startup check and worker scope are instructions, not a filesystem sandbox. Leave [scheduled prompts](https://github.com/tintinweb/pi-schedule-prompt/tree/27524c6852a1a7e0dc29a985f055becb6ce18509) bound to the current session. Use interactive Pi or a persistent RPC client, not print mode. Keep the session open: timers don't run while Pi is closed, and closing Pi doesn't guarantee all workers stop.

**Check your setup:** Ask Pi for a no-edit test using `delegate` with `epic-owner`, a task starting with `/skill:poteto-mode ` and no extra clone. Verify skill expansion and active mode in that delegate's saved session. Have Pi authorize one message-only `pstack.poteto-agent` worker, confirm the actual model and effort, and check that the reply reaches the owner and then the orchestrator. Start a fresh session for `/skill:implement-epic HOM-123`.

### Supervise long-running Epic work

This is a machine-level setting for `pi-subagents`, not a pstack model choice. For Pi, merge these example values into `~/.pi/agent/extensions/subagent/config.json`:

```json
{
  "waitTool": { "enabled": true, "defaultTimeoutMs": 1800000 },
  "timeoutMs": 21600000
}
```

The [wait window](https://github.com/nicobailon/pi-subagents/blob/f8248a7d0851df3dec8313764bd0be89d261003d/docs/configuration.md#waittool) lets `bg_wait` return early on completion or after 30 minutes without stopping the worker. The separate [run deadline](https://github.com/nicobailon/pi-subagents/blob/f8248a7d0851df3dec8313764bd0be89d261003d/docs/configuration.md#timeoutms) defaults to six hours in this example and also controls how long `pi -p` waits for background work at turn end. Agent or call settings can override the run default. The packaged `pstack.poteto-agent` sets four hours. Don't shorten run deadlines to match status checks. A timeout isn't a completed review.

## Verify your installation

Start a fresh Pi session in the target repository and run `/skill:setup-drjr-skills preview only` to check the installation without changing project files.

For **planning and specs**, check that setup recognizes the intended repository, Jira project and access methods. Confirm that isolated subagents are available. For specs, also check the approval branch and Slack destination. If you only need these workflows, missing implementation tools don't block them.

For **implementation**, run the preview in the session you'll use for supervision. In Pi, [launch it with both supervisor extensions](#set-up-the-epic-owner-in-pi). Confirm setup finds the pstack configuration, supervision tools and required delivery methods. Complete the no-edit owner and worker check before starting real work. The preview doesn't dispatch agents or test writes.
