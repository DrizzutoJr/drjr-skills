# Plan one Jira issue

Work read-only until the user approves the complete issue under the publication procedure. Don't implement work, write a spec, edit project files, create verification skills or run verification during planning.

## Identify the project and target

Read the project's agent instructions and `docs/agents/drjr.md` in the **repository being planned**, not the plugin. Require local repository access, isolated subagents, one Jira project and configured access to Slack, GitHub, Jira and the web. Projects can span repositories. Follow the project's access instructions, not a hardcoded tool choice.

Check configuration, not live connectivity to every service. If a prerequisite is missing, stop and explain what to set up. Handle temporary access failures separately. You may read the supplied target and handle Jira metadata and publication directly; delegate all exploratory reads.

- **Create:** Without a target, plan a new issue. If there's no idea yet, ask what the user wants to accomplish.
- **Update:** Accept a Jira key or URL alone. Fetch the summary, description, relevant comments and metadata before requesting context. Treat these as a starting point. Distinguish background references from the target; ask if ambiguous. A failed lookup never authorizes creating a replacement.
- **Eligibility:** Validate every target, including one selected from search. Require the configured project, exact requested type and Jira status **category** `To Do` (`new`), not a matching display name. Never modify `In Progress`, `Done` or unknown categories. Never convert, move, reopen or transition issues. Explain mismatches and stop; for the other supported type, offer a planning handoff.

## Jira discovery gate

Once intent is clear, begin the invoking skill's research step with dedicated Jira discovery for **both create and update**. Wait for a successful search and resolve overlaps before repository or external investigation.

For meaningful overlap, show keys, links, status and the overlap. Recommend a course and **ask the user**: update an eligible match, continue with distinct scope on the intended target, or stop. Never silently retarget or create extra issues.

If Jira is temporarily unavailable or discovery incomplete, notify the user and ask whether to retry after restoring access or prepare a **draft only** in chat from available information. Mark unchecked facts; never treat a failed lookup as no matches. Resume at the missing checks before broader research or publication. A provisional draft is not a publication preview.

## When the user supplies only a key or URL

Use the issue to start discovery. If it's too sparse to search, ask what the user wants to accomplish first. Otherwise, after initial research, briefly summarize what you understand and ask what to add, change or clarify. Use a concrete open question when possible. Wait for the answer without asking the user to restate the ticket. If they have nothing to add, proceed with the existing context and resolve only remaining gaps. Repeat discovery if the scope changes materially.

## Respect the user's scope

An Epic and a Task are independent. Never decompose an Epic into Tasks, suggest a parent or change relationships. Flag unrelated outcomes, but don't split cohesive work: one decision repeated across 100 services can be a Task, while a small design change can warrant an Epic.

If the other workflow better fits the review needed, explain why and let the user decide. If they switch, stop without writing. Give the other planning skill's explicit command and a paste-ready prompt with the goal, facts, decisions, boundaries, sources, open questions and Jira references. Mark wrong-type issues as background only. Never invoke another skill automatically.

## What to carry into the draft

Preserve relevant existing context. Write for a fresh agent and a human reader. Use an action-oriented Jira title without a type prefix. Keep each fact in its own template section. For an empty section, use a truthful statement like “No exclusions identified,” never filler for an unresolved requirement.
