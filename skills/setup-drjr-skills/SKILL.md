---
name: setup-drjr-skills
description: Configure Jira, decision storage, Epic specs and implementation branches, Slack delivery and research sources, then offer the optional GitHub numbering workflow. Explicit invocation only.
disable-model-invocation: true
---

# Set up drjr-skills

First verify [pstack installation and completed setup](../_shared/pstack.md), including on previews and reruns.

Read the [configuration rules](../_shared/configuration.md) relative to this skill. Stop if unavailable. Configure the consuming repository, not the plugin installation.

1. **Inspect:** Check the repository root's `AGENTS.md` and `docs/agents/drjr.md` using the shared rules. Start from their current contents if present. Identify missing or contradictory settings and preserve working ones. Check whether the harness supports isolated subagents without dispatching one. Flag missing or unknown support as a planning prerequisite, not a file setting. For Epic implementation only, flag missing or unknown [owner, supervision and review capabilities for the active harness](../../README.md#epic-implementation-requirements). These don't block project setup.
2. **Choose the project:** Establish the single Jira project key. If the user supplies an issue as a hint, confirm the project rather than registering the issue. Before switching projects, make the change explicit and ask which existing project-specific directions or sources still apply.
3. **Collect access directions:** Resolve the required systems using the shared format. Ask about outstanding methods or destinations together, including implementation access to Git pushes, GitHub PRs, Jira comments and labels, and private Slack threads. Accept explicit read-only directions and flag the affected workflows. If a requirement remains unresolved, explain what's missing and pause rather than writing a partial configuration.
4. **Choose decision storage:** Unless already specified, ask “Where do you keep decision records? Use `docs/decisions` in this repo (default), another local directory, or an external source such as another Git repo?” Reuse a confirmed setting on reruns. Resolve the [store details](../_shared/configuration.md#decision-store) before review. Propose the local default if no preference; never assume it on an ambiguous external answer. Record directions only; don't read, create or move records.

   **Check verification skills:** Inspect project skills and feature maps in `.cursor/skills/`, `.claude/skills/`, `.agents/skills/` and other configured skill directories, excluding decision storage. Look for real user paths and captured evidence, not just a `verify-*` name. If none exist, warn once and recommend native `create-verification-skill`, noting any reusable harness. Report incomplete access separately. Continue without running or generating skills.

5. **Set up specs and PR announcements:** Ask for missing [spec and PR settings](../_shared/configuration.md#specs-and-pr-announcements) together. Show the defaults and an example branch with the project key. Wait for confirmation or alternatives:
   - Where should Epic specs live in this repo? (default `docs/specs`)
   - What branch name should spec proposals use? (default `<EPIC_ID>/epic-spec-proposal`)
   - What branch name should Epic implementations use? (default `<EPIC_ID>/implementation`, e.g. `HOM-123/implementation`)
   - Which Slack channel should receive review requests for all PRs created by drjr skills?

   Explain the `main` requirement for Epic implementation. Flag any known conflict with the project's spec base or branch policy using local instructions and user input only. Don't contact GitHub, change the spec base or block setup over this.

   Confirm the authorized Slack sender if the workspace directions only cover reading. Include the answers in the proposed `docs/agents/drjr.md`. Don't create a directory or branch, register the channel for research or send a test message.
6. **Prepare the base configuration:** Preserve existing sources or start with an empty `## Research Sources` section. Keep any new resource details from the conversation for the registration loop, not the base edit.
7. **Set the repository instructions:** Create the root `AGENTS.md` if missing. Replace any blanket drjr pstack prerequisite with the scoped rule below. Add only missing directions alongside related instructions. Extend partial rules rather than duplicating them. Resolve conflicting directions with the user.

   > Only `setup-drjr-skills`, `implement-epic` and `implement-task` require installed and configured pstack. For every drjr skill, read `docs/agents/drjr.md` from the repository root before project work (if present during initial setup).

   > In drjr planning, specification and implementation, automatically use `lookup-decision-records` after required discovery to ask which prior choices constrain the change. Only dedicated subagents may access decision records; exclude them from ordinary searches and diffs. Use `create-decision-record` for lasting, consequential trade-offs: ask during planning and specification, record automatically during unattended implementation.

8. **Review and save:** Include both files in the shared review, even if only `AGENTS.md` needs an edit. Stop on preview-only requests, declined changes or an unverified write. Enter the resource loop only after verifying both the configuration and the instructions, including when neither needs changes.

## Register resources one at a time

Ask **“Do you have any external resources to add?”** and wait for the answer.

- **Yes:** Run [add-external-resource](../add-external-resource/SKILL.md) for one resource in this session. Reuse the user's details and any confirmed access. If the user named several, handle one at a time. Don't ask for permission twice.
- **After each resource:** Return to the same question, including after a duplicate, declined update or skipped resource. If registration is waiting for information or restored access, let the user resolve it or skip that resource before continuing.
- **No more resources:** Continue to the workflow offer only when the user says they're done. Silence isn't a no.

## Offer the GitHub workflow last

For a **local decision store**, check local repository metadata and the two `.github/` destinations in the [installation steps](install-numbering.md). If eligible, name the configured directory and ask once:

> Would you like me to install the GitHub Actions workflow for decision numbering in this repository? Choose **auto-fix** (commits safe renames to eligible PR branches), **check-only** (reports conflicts without writing), or **skip**.

Wait for a choice. A plain yes needs a mode. Honor an explicit choice already given. Skip the offer if the repository doesn't use GitHub or the workflow is already installed and configured for this store. For an **external store**, don't install here or edit another repository. For an external GitHub repository, point to the [installation guide](../../github/decision-records/README.md#install) for that repository.

On acceptance, follow those installation steps. Skipping or a failed installation doesn't undo setup.

## Finish

Summarize the configuration paths, confirmed changes, sources added, workflow outcome and any remaining prerequisites. Distinguish local workflow files from an active GitHub check.
