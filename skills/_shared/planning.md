# Plan one Jira issue

Work read-only until the user approves the complete issue under the publication procedure. For a direct request to reassess an existing Task, follow the narrow [reassessment path](#handle-a-blocker). Don't implement work, write a spec, create verification skills or run verification. Only after confirmed Jira publication may you write a separately approved decision record or [planning guideline](#remember-reusable-feedback).

If the user mentioned an additional external resource, defer any `add-external-resource` offer until after delivering the planning result. Registration is a separate task, not part of planning.

## Identify the project and target

Read the project's agent instructions and `docs/agents/drjr.md` in the **repository being planned**, not the installed drjr package. Require local repository access, isolated subagents, one Jira project and configured access to Slack, GitHub, Jira and the web. Projects can span repositories. Follow the project's access instructions, not a hardcoded tool choice.

Check configuration, not live connectivity to every service. If a prerequisite is missing, stop and explain what to set up. For missing or incomplete repository configuration, direct the user to `setup-drjr-skills` without invoking it. Handle temporary access failures separately. You may read the supplied target and handle Jira metadata and publication directly; delegate all exploratory reads.

- **Create:** Without a target, plan a new issue. If there's no idea yet, ask what the user wants to accomplish.
- **Update:** Accept a Jira key or URL alone. Fetch the summary, description, relevant comments and metadata before requesting context. Treat these as a starting point. Distinguish background references from the target; ask if ambiguous. A failed lookup never authorizes creating a replacement.
- **Eligibility:** Validate every target, including one selected from search. Require the configured project, exact requested type and Jira status **category** `To Do` (`new`), not a matching display name. Never publish edits or override comments in `In Progress`, `Done` or unknown categories. Never convert, transfer or reopen issues. For a pre-start blocker, [check the impediment](#handle-a-blocker) before proceeding. Otherwise explain mismatches and stop; for the other supported type, offer a planning handoff. Check [Jira signals](existing-work.md#jira-signals), including conflicting labels, before asking about changes.

## Handle a blocker

Keep verified prerequisites, impact and resolution criteria in the plan, or in chat if planning can't finish. Unsettled requirements need human input; a fully defined Task can have a known external start blocker. A key alone isn't permission to move anything.

For an explicit `plan-task` reassessment request, check the configured project, type, labels, Jira discovery, [existing work](existing-work.md) and relevant evidence. If the published plan and verification remain accurate, [reassess the prerequisite](jira-status.md#reassess-a-prerequisite), [apply the event](jira-status.md#apply-one-event) and report the result without republishing, replaying comments or restarting planning. Defer to the current owner if implementation exists. For changed content, recheck eligibility and follow normal approval. Outside `new` allow **only** status reconciliation of an exact, distinct, confirmed `blocked` mapping in `indeterminate` when implementation demonstrably hasn't started. Never move an issue merely to make it editable. For an Epic with a spec, direct reassessment to `create-epic-spec`.

## Let the user define the change

For an eligible issue supplied by key or URL alone, ask only **“What would you like to change?”** and wait. Don't summarize the issue, propose changes or infer intent from comments. If the user already described the change, use that direction without asking again. Keep work outside the requested change intact.

## Jira discovery gate

Once intent is clear, begin the invoking skill's research step with dedicated Jira discovery for **both create and update**. Wait for a successful search and resolve overlaps before repository or external investigation.

For meaningful overlap, show keys, links, status and the overlap. Ask how the user wants to proceed: update an eligible match, continue with distinct scope on the intended target, or stop. If they select a match, fetch and validate it as an update target. Never silently retarget or create extra issues.

If Jira is temporarily unavailable or discovery incomplete, notify the user and ask whether to retry after restoring access or prepare a **draft only** in chat from available information. Mark unchecked facts; never treat a failed lookup as no matches. Resume at the missing checks before broader research or publication. A provisional draft is not a publication preview.

## Respect the user's scope

An Epic and a Task are independent. Never decompose an Epic into Tasks, suggest a parent or change relationships. Flag unrelated outcomes, but don't split cohesive work: one decision repeated across 100 services can be a Task, while a small design change can warrant an Epic.

## Decide when the team should review

Once intent is clear, read the consuming repository's optional `## Planning Guidelines` in `docs/agents/drjr.md`. Prefer applicable local guidance over the defaults below; never apply one repository's preferences to another. Check whether prior decisions settle the issue. Reassess after research if new evidence matters. Don't delay Jira discovery for speculative questions.

**Task:** Can the engineer settle the requirements now and let the team review the implementation PR? Applying an agreed pattern, correcting a deviation or extending behavior within existing contracts normally fits, even at scale.

**Epic:** Which decision would be costly or risky to reverse if the team first saw it in the implementation PR? Name that decision and its impact. Look for:

- **Architecture:** moving ownership between services, replacing the persistence model or setting a new integration pattern, not adding another instance of an existing one.
- **Security:** expanding who can see or modify data, changing trust boundaries, dropping a control or setting a new retention policy, not enforcing existing policy on another route.
- **Repository rules:** creating, reversing or making an exception to a required convention, test or review policy, not bringing code into compliance.
- **Contracts or recovery:** breaking existing commitments to consumers, requiring coordinated rollout or choosing an irreversible migration.

Classify the decision, not the type of edit. Distinguish applying an established rule from setting a new precedent or changing a guarantee others rely on. An already approved decision can make even a major rollout a Task. Clarify missing facts; uncertainty alone isn't an Epic.

If the requested path fits, continue without a classification interview. Otherwise explain the specific trade-off once. **The engineer always chooses the workflow.** An override moves team alignment to implementation PR review; it doesn't waive PR approval, other controls or the need to settle requirements. If the engineer chooses a Task despite an Epic recommendation (including a handoff), use their explanation or ask why and wait. Never invent it. In `plan-task`, include the reason in a proposed Jira Task comment for [publication](publication.md), even in draft-only previews. Reuse an existing matching comment for unchanged scope.

If they switch, stop without writing. Give the other planning skill's explicit command and a paste-ready prompt with the goal, facts, decisions, boundaries, sources, open questions, Jira references and any classification feedback or override reason. Mark wrong-type issues as background only. Never invoke another planning or downstream workflow automatically. The decision record helpers run automatically within this workflow.

## Remember reusable feedback

After publication, if the engineer's feedback would change how this repository classifies future work, offer a concise update to `## Planning Guidelines` in its `docs/agents/drjr.md`. Record only meaningful differences from the shared defaults. Explain what needs team review and why. Don't turn a one-off override or an illustrative example into a rule. Never save issue history, names or transcripts.

Prefer refining an existing guideline over adding one. Consolidate overlapping guidance and flag outdated or contradictory entries for correction with the engineer. If the existing guidance already captures the distinction, skip the update.

For any addition, revision or removal, show the exact diff and require separate explicit approval under [review and save](configuration.md#review-and-save). Edit only this section, creating it if needed. Don't commit or push. Declining or a failed save doesn't affect the issue or handoff.

## What to carry into the draft

Preserve relevant existing context. Write for a fresh agent and a human reader. Use an action-oriented Jira title without a type prefix. Keep each fact in its own template section. For an empty section, use a truthful statement like “No exclusions identified,” never filler for an unresolved requirement.
