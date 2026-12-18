# Plan one Jira issue

Work read-only until the user approves the complete issue under the publication procedure. Don't implement work, write a spec, edit project files, create verification skills or run verification during planning.

## Identify the project and target

Read `docs/agents/drjr.md` in the **project being planned**, not the installed plugin. Follow its instructions for Jira and external systems. Each repository writes to one configured project; other repositories may share it. Never guess a project, account, field mapping or integration.

- **Create:** Without a target, plan a new issue. If there's no idea yet, ask what the user wants to accomplish.
- **Update:** Fetch the supplied key or URL, including description, relevant comments and metadata. Treat them as starting context. Distinguish background references from the target; ask if ambiguous. A failed lookup never authorizes creating a replacement.
- **Eligibility:** Validate every target, including one selected from search. Require the configured project, exact requested type and Jira status **category** `To Do` (`new`), not a matching display name. Never modify `In Progress`, `Done` or unknown categories. Never convert, move, reopen or transition issues. Explain mismatches and stop; for the other supported type, offer a planning handoff.

## Search before interviewing

Once the prompt or existing summary establishes intent, search the configured project for duplicates and related work **on both create and update**. Search by capability, component and alternate terms, not just exact title or label. Consider closed work and other repositories sharing the project. Exclude the target itself. Inspect plausible matches.

For meaningful overlap, show keys, links, status and the overlap. Recommend a course and **ask the user**: update an eligible match, continue with distinct scope on the intended target, or stop. Never silently retarget or create extra issues. Search again if scope changes materially.

If configuration, access or search is unavailable, explain what's missing and offer a **draft only** in chat. Mark unchecked facts. A failed search is not an empty result. Complete missing checks before entering publication.

## Respect the user's scope

An Epic and a Task are independent. Never decompose an Epic into Tasks, suggest a parent or change relationships. Flag unrelated outcomes, but don't split cohesive work: one decision repeated across 100 services can be a Task, while a small design change can warrant an Epic.

If the other workflow better fits the review needed, explain why and let the user decide. If they switch, stop without writing. Give the other planning skill's explicit command and a paste-ready prompt with the goal, facts, decisions, boundaries, sources, open questions and Jira references. Mark wrong-type issues as background only. Never invoke another skill automatically.

## What to carry into the draft

Preserve relevant existing context. Write for a fresh agent and a human reader. Use an action-oriented Jira title without a type prefix. Keep each fact in its own template section. For an empty section, use a truthful statement like “No exclusions identified,” never filler for an unresolved requirement.
