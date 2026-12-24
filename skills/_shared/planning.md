# Plan one Jira issue

Work read-only until the user approves the complete issue under the publication procedure. Don't implement work, write a spec, create verification skills or run verification. The only project file write allowed is a separately approved decision record after confirmed Jira publication.

If the user mentioned an additional external resource, defer any `add-external-resource` offer until after delivering the planning result. Registration is a separate task, not part of planning.

## Identify the project and target

Read the project's agent instructions and `docs/agents/drjr.md` in the **repository being planned**, not the plugin. Require local repository access, isolated subagents, one Jira project and configured access to Slack, GitHub, Jira and the web. Projects can span repositories. Follow the project's access instructions, not a hardcoded tool choice.

Check configuration, not live connectivity to every service. If a prerequisite is missing, stop and explain what to set up. For missing or incomplete repository configuration, direct the user to `setup-drjr-skills` without invoking it. Handle temporary access failures separately. You may read the supplied target and handle Jira metadata and publication directly; delegate all exploratory reads.

- **Create:** Without a target, plan a new issue. If there's no idea yet, ask what the user wants to accomplish.
- **Update:** Accept a Jira key or URL alone. Fetch the summary, description, relevant comments and metadata before requesting context. Treat these as a starting point. Distinguish background references from the target; ask if ambiguous. A failed lookup never authorizes creating a replacement.
- **Eligibility:** Validate every target, including one selected from search. Require the configured project, exact requested type and Jira status **category** `To Do` (`new`), not a matching display name. Never modify `In Progress`, `Done` or unknown categories. Never convert, move, reopen or transition issues. Explain mismatches and stop; for the other supported type, offer a planning handoff. Check [Jira signals](existing-work.md#jira-signals), including conflicting labels, before asking about changes.

## Let the user define the change

For an eligible issue supplied by key or URL alone, ask only **“What would you like to change?”** and wait. Don't summarize the issue, propose changes or infer intent from comments. If the user already described the change, use that direction without asking again. Keep work outside the requested change intact.

## Jira discovery gate

Once intent is clear, begin the invoking skill's research step with dedicated Jira discovery for **both create and update**. Wait for a successful search and resolve overlaps before repository or external investigation.

For meaningful overlap, show keys, links, status and the overlap. Ask how the user wants to proceed: update an eligible match, continue with distinct scope on the intended target, or stop. If they select a match, fetch and validate it as an update target. Never silently retarget or create extra issues.

If Jira is temporarily unavailable or discovery incomplete, notify the user and ask whether to retry after restoring access or prepare a **draft only** in chat from available information. Mark unchecked facts; never treat a failed lookup as no matches. Resume at the missing checks before broader research or publication. A provisional draft is not a publication preview.

## Respect the user's scope

An Epic and a Task are independent. Never decompose an Epic into Tasks, suggest a parent or change relationships. Flag unrelated outcomes, but don't split cohesive work: one decision repeated across 100 services can be a Task, while a small design change can warrant an Epic.

If the other workflow better fits the review needed, explain why and let the user decide. If they switch, stop without writing. Give the other planning skill's explicit command and a paste-ready prompt with the goal, facts, decisions, boundaries, sources, open questions and Jira references. Mark wrong-type issues as background only. Never invoke another planning or downstream workflow automatically. The decision record helpers run automatically within this workflow.

## What to carry into the draft

Preserve relevant existing context. Write for a fresh agent and a human reader. Use an action-oriented Jira title without a type prefix. Keep each fact in its own template section. For an empty section, use a truthful statement like “No exclusions identified,” never filler for an unresolved requirement.
