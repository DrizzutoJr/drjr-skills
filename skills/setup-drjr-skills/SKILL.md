---
name: setup-drjr-skills
description: Configure or refresh a repository for drjr skills. Check integrations, discover review and verification skills and report missing prerequisites. Explicit invocation only.
disable-model-invocation: true
---

# Set up drjr-skills

Before asking the user, follow the [shared question guidance](../_shared/questions.md).

Read the [configuration rules](../_shared/configuration.md) and [read-only checks](checks.md). Stop if the instructions or consuming repository can't be identified safely. Configure that repository, not the installed drjr package.

Run discovery even on previews and unchanged reruns. **Defer only dependent steps.** A missing connector, permission, skill or execution capability isn't a reason to stop setup. Run all checks possible with known inputs before waiting for missing details. Offer to save the confirmed subset. Don't weaken the prerequisites of the workflows being configured.

## Discover and confirm

1. **Inspect existing configuration.** Read root `AGENTS.md` and `docs/agents/drjr.md` if present. Compare with the current configuration template, local project instructions, Git remote identity and available tools. Propose newly discoverable settings for missing fields only. Reuse confirmed choices, including custom values and read-only limits. Ask only about gaps, conflicts and requested changes. A different discovery result is a discrepancy to resolve, not permission to replace a setting.
2. **Identify scope.** Identify one Jira project by site and project ID; a key or issue is a lookup hint. Before switching projects or Slack workspaces, ask which directions and sources still apply. Collect missing Slack, GitHub, Jira and web methods and destinations together, distinguishing authorized reads from writes. Include Git pushes, PR management, Jira publication, comments, labels, routine transitions and optional issue-property access, Slack announcements and private threads.
3. **Choose decision storage.** Unless already specified, ask “Where do you keep decision records? Use `docs/decisions` in this repo (default), another local directory, or an external source such as another Git repo?” Resolve the [store details](../_shared/configuration.md#decision-store). Record directions only; don't read, create or move records.
4. **Discover local capabilities.** Follow the [execution and skill checks](checks.md#local-execution-and-skills). Report available reviews, verification coverage and missing dependencies without running or registering skills. Follow [repository pstack setup](../_shared/pi-pstack.md#during-setup). Defer it for planning-only projects.
5. **Confirm [spec and PR settings](../_shared/configuration.md#specs-and-pr-announcements).** Ask for missing choices together. Skip sender questions for explicitly read-only Slack. Show the patterns resolved for an example Epic in the project when known:
   - Where should Epic specs live? (default `docs/specs`)
   - Which branch patterns should proposals and implementations use? (defaults `<EPIC_ID>/epic-spec-proposal` and `<EPIC_ID>/implementation`)
   - Which existing branch should receive spec and implementation PRs? **No default.**
   - Which Slack channel should receive all drjr PR review requests, and which sender may post them?
6. **Check external systems.** Perform the [scoped probes](checks.md#external-systems) for each known target. Require verified [resource identity](../_shared/configuration.md#resource-identity) and read access before adding or changing a Jira project or Slack approval channel. Propose missing IDs for verified legacy settings. Resolve mismatches with the user and recheck changed targets; otherwise preserve existing settings and defer the affected edits. Never create a branch, post a test message or register the approval channel as a research source.
7. **Map Jira statuses.** On setup and refresh, [review Epic and Task workflows separately](checks.md#map-jira-statuses). Include confirmed mappings in the proposed `docs/agents/drjr.md` edit. Offer independent [Jira installation guides](../../jira/README.md) without provisioning services. This never authorizes a Jira write.

## Review and save

1. Prepare only confirmed settings in `docs/agents/drjr.md`. Report [duplicates](../_shared/configuration.md#duplicate-checks) evident from the file and verified mappings without probing or rewriting existing sources. Preserve them or start an empty `## Research Sources` section. Keep new resource details for the registration loop. Leave unresolved settings out of the edit, following the [partial configuration rules](../_shared/configuration.md#project-and-systems).
2. Propose creating root `AGENTS.md` if missing. Propose narrowing any older drjr pstack prerequisite to implementation only. Reuse equivalent directions, extend partial rules and resolve conflicts with the user. Include these instructions:

   > Only `implement-epic` and `implement-task` require installed and configured pstack. Pi implementation must use this repository’s `.pi/settings.json` and `.pi/agents/epic-owner.md`, never personal defaults. For every drjr skill, read `docs/agents/drjr.md` from the repository root before project work (if present during initial setup).

   > In drjr planning, specification and implementation, automatically use `lookup-decision-records` after required discovery to ask which prior choices constrain the change. Only dedicated subagents may access decision records; exclude them from ordinary searches and diffs. Use `create-decision-record` for lasting, consequential trade-offs: ask during planning and specification, record automatically during unattended implementation.

3. Show [workflow readiness](checks.md#workflow-readiness) alongside all applicable paths in the [shared review](../_shared/configuration.md#review-and-save). Stop on preview-only requests, declined changes or an unverified write. After verifying all in-scope files, including an unchanged or partial configuration, continue below.

## Register resources one at a time

For offline or local-only setup, defer resource registration and proceed to the local workflow offer. Otherwise ask **“Do you have any external resources to add?”** and wait for the answer.

- **Yes:** Run [add-external-resource](../add-external-resource/SKILL.md) for one resource in this session. Pass along the user's details and exact read evidence. Let registration check identity, access and duplicates against the latest file. If the user named several, handle one at a time. Don't ask for permission twice.
- **After each resource:** Return to the same question, including after a duplicate, declined update or skipped resource. If that resource lacks required configuration or access, offer to fix it or skip it and continue with others.
- **No more resources:** Continue to the workflow offer only when the user says they're done. Silence isn't a no.

## Offer the GitHub workflow last

For a **confirmed local decision store**, check local repository metadata and the two `.github/` destinations in the [installation steps](install-numbering.md). If eligible, name the configured directory and ask once:

> Would you like me to install the GitHub Actions workflow for decision numbering in this repository? Choose **auto-fix** (commits safe renames to eligible PR branches), **check-only** (reports conflicts without writing), or **skip**.

Wait for a choice. A plain yes needs a mode. Honor an explicit choice already given. Skip the offer if the repository doesn't use GitHub or the workflow is already installed and configured for this store. For an **external store**, don't install here or edit another repository. For an external GitHub repository, point to the [installation guide](../../github/decision-records/README.md#install) for that repository.

On acceptance, follow those installation steps. Skipping or a failed installation doesn't undo setup.

## Finish

Summarize confirmed changes by path, unchanged settings, sources added and the numbering workflow outcome. Update the readiness report if the saved state differs from the preview. Distinguish saved configuration from verified access, and local workflow files from an active GitHub check. Invite a rerun to pick up deferred settings or newly available capabilities.
