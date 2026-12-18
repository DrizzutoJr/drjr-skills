---
name: setup-drjr-skills
description: Configure Jira planning and decision record storage, then offer to register external research sources one at a time. Explicit invocation only.
disable-model-invocation: true
---

# Set up drjr-skills

Read the [configuration rules](../_shared/configuration.md) relative to this skill. Stop if unavailable. Configure the consuming repository, not the plugin installation.

1. **Inspect:** Check the repository root's `AGENTS.md` and `docs/agents/drjr.md` using the shared rules. Start from their current contents if present. Identify missing or contradictory settings and preserve working ones. Check whether the harness supports isolated subagents without dispatching one. Flag missing or unknown support as a planning prerequisite, not a file setting.
2. **Choose the project:** Establish the single Jira project key. If the user supplies an issue as a hint, confirm the project rather than registering the issue. Before switching projects, make the change explicit and ask which existing project-specific directions or sources still apply.
3. **Collect access directions:** Resolve the required systems using the shared format. Ask about outstanding methods or destinations together. If a requirement remains unresolved, explain what's missing and pause rather than writing a partial configuration.
4. **Choose decision storage:** Unless already specified, ask “Where do you keep decision records? Use `docs/decisions` in this repo (default), another local directory, or an external source such as another Git repo?” Reuse a confirmed setting on reruns. Resolve the [store details](../_shared/configuration.md#decision-store) before review. Propose the local default if no preference; never assume it on an ambiguous external answer. Record directions only; don't read, create or move records.
5. **Prepare the base configuration:** Preserve existing sources or start with an empty `## Research Sources` section. Keep any new resource details from the conversation for the registration loop, not the base edit.
6. **Set the repository instructions:** Create the root `AGENTS.md` if missing. Add only missing directions alongside related instructions. Extend partial rules rather than duplicating them. Resolve conflicting directions with the user.

   > Whenever any skill from `drjr-skills` is invoked, explicitly or automatically, first read `docs/agents/drjr.md` from the repository root.

   > In drjr planning, specification and implementation, automatically use `lookup-decision-records` after required discovery to ask which prior choices constrain the change. Only dedicated subagents may access decision records; exclude them from ordinary searches and diffs. Use `create-decision-record` for lasting, consequential trade-offs: ask during planning and specification, record automatically during unattended implementation.

7. **Review and save:** Include both files in the shared review, even if only `AGENTS.md` needs an edit. Stop on preview-only requests, declined changes or an unverified write. Enter the resource loop only after verifying both the configuration and the instructions, including when neither needs changes.

## Register resources one at a time

Ask **“Do you have any external resources to add?”** and wait for the answer.

- **Yes:** Run [add-external-resource](../add-external-resource/SKILL.md) for one resource in this session. Reuse the user's details and any confirmed access. If the user named several, handle one at a time. Don't ask for permission twice.
- **After each resource:** Return to the same question, including after a duplicate, declined update or skipped resource. If registration is waiting for information or restored access, let the user resolve it or skip that resource before continuing.
- **No more resources:** Summarize both file paths, confirmed changes, sources added and any remaining planning prerequisites. Silence isn't a no.
