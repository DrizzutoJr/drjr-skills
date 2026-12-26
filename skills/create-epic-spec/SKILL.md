---
name: create-epic-spec
description: Design or revise an implementation-ready spec for one Jira Epic, review it with three independent subagents and share the approved PR with engineering. Explicit invocation only.
disable-model-invocation: true
---

# Create an Epic spec

Before asking the user, follow the [shared question guidance](../_shared/questions.md).

Spec design and template adapted from Matt Pocock’s [to-spec](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/to-spec/SKILL.md) ([MIT license](../_shared/pocock-license.md)).

Write for a fresh `implement-epic` session, not for someone who remembers this conversation. Specify the outcome, establish feasibility and explain the decisions an implementer must preserve. Let `implement-epic` make routine engineering choices against the repository as it exists then. The deliverable is a proposal, not an implementation. On the validated Epic, allow only approved PR comments (one at opening and one per published revision) and associated scoped lifecycle and optional merge-handoff writes. Never edit prior comments or other fields. Resolve references relative to this file; stop if a required reference is missing.

## 1. Validate one Epic

Require a Jira Epic key, either directly or in a Jira issue URL. If missing, ambiguous or malformed, stop: **“Please try again with one Jira Epic ID, for example `create-epic-spec HOM-123`.”** Don't infer a target from the branch, search for a substitute or start setup. A follow-up in the same session may continue the already identified Epic.

Read the consuming repository's instructions and `docs/agents/drjr.md`. Require one project and its configured Jira access. For a URL, verify that the parsed origin and Jira site path match the configured site before looking up the key. If the site differs or can't be verified, explain and stop. Never follow the supplied URL or silently reuse its key on another site.

Fetch the supplied issue directly through the configured Jira access. Read its key, project, type, status, labels, assignee, summary, description, relevant comments and constraints. Keep linked references as leads for directed research. Confirm it's an Epic in the configured project. If not found, unreadable, wrong project or wrong type, explain which check failed and stop. A read failure isn't evidence of absence. Use the returned key throughout. The planning status restriction applies to editing Jira, not reading an Epic.

## 2. Find the starting point

Require local Git access, isolated subagents, the configured systems and [spec and PR settings](../_shared/configuration.md#specs-and-pr-announcements). For missing configuration, point to `setup-drjr-skills` and pause. Verify the configured GitHub repository and exact `Pull Requests` → `Approval branch` as the base. Resolve the spec path and proposal branch from the canonical key. If `drjr-skills:epic` is missing or unconfirmed, explain the [implementation prerequisites](publication.md#implementation-handoff) without blocking specification work. Never add the label or retarget the PR.

Run the [existing work checks](../_shared/existing-work.md) before choosing a starting point, including on revisions and retries. Check Jira signals, branches, worktrees, specs and PRs directly. Resolve implementation activity first, even if the spec PR remains open. Apply the path safety checks before reading or diffing any spec. [Interpret the Epic's status](../_shared/jira-status.md#interpret-the-mapping) separately from evidence of implementation.

If an open proposal targets another base, pause for resolution rather than retargeting or duplicating it. Read the validated spec, PR description, outstanding feedback and conflict state directly.

- **New:** Summarize the ask and identify the first design decision.
- **Existing proposal:** Resume the same spec and open PR head, even in a new session. Reconcile local work, team comments, base changes and the current Epic. If the user hasn't said what to fix, show the outstanding items and ask which to address. Preserve settled choices outside the change. Ask before choosing between conflicting versions, branches or PRs.
- **Already merged:** Start revisions from the current base spec, not the old PR head. For a closed, unmerged PR, ask what to carry forward. Don't reopen, overwrite or reuse stale branches silently.
- **Reassessment only:** On an explicit request about a cleared blocker or missed merge, [verify all prerequisites](../_shared/jira-status.md#reassess-a-prerequisite) against the current spec and PR or approved branch. If the same reviewed content still holds, [reconcile the status and merge handoff](publication.md#synchronize-the-epic) and stop. Don't open a PR or send publication notices just to reconcile. A substantive change, including an obsolete mandatory blocker in the spec, still requires review and publication.
- **No spec change needed:** Explain why. For a [publication or notification retry](publication.md), confirm which checks and approvals covered this exact revision. Resume at the first unconfirmed step. An existing file alone isn't evidence of review. Otherwise stop without creating a duplicate.

## 3. Design together

When work is blocked or the obstacle clears, [distinguish pre-start blockers from pending approval](../_shared/jira-status.md#interpret-the-mapping). Capture the affected requirements, impact and resolution evidence in Feasibility and Constraints. Revisit after design changes, reviews and on handoff. Never turn a readiness assessment into an automatic status change.

Start with the Epic, comments, existing proposal and decisions already made together. Distinguish requirements, current behavior and proposed changes. Before settling a design, [establish feasibility](feasibility.md) through the [research coordinator's specification path](../_shared/research/orchestration.md#choose-the-starting-point), including `lookup-decision-records` and a search for other in-flight Jira work.

Tell the user the question and sources before each investigation. Capture each repository's identity and full commit SHA actually inspected, not the eventual spec commit. Verify the snapshot with the investigator; recheck findings based on uncommitted changes against a reproducible revision before relying on them. On revisions, retain earlier baselines for evidence still in use. Reuse confirmed findings; delegate gaps in current behavior, project terminology, affected interfaces and comparable tests. Use the project's glossary if available and define unfamiliar terms on first use. Honor prior decisions and resolve material conflicts with the user.

Walk through a concrete success case and the most consequential failure or boundary case with the user. Use the [grilling method](../_shared/grilling.md) only for unresolved choices, starting with decisions that constrain later ones. On revisions, focus on the disputed behavior and its consequences. If the evidence already settles a question, don't interview the user again.

With the user, [agree where to test, resolve verification gaps and order the stories](verification.md).

Draft the [spec](template.md) in chat. For requested or existing exceptions apply [implementation PR review exclusions](../_shared/review-skills.md#review-exclusions). They never waive the three independent spec reviews. Consult the [completed example](examples.md) if the level of detail is unclear. Consider whether a diagram would make an interaction, boundary or state change clearer. If so, end Solution with Mermaid, check its syntax and keep it consistent with the text through revisions. Don't add one just to repeat the prose.

Before presenting the draft and after changes, check that the stories cover every agreed actor and outcome. Repeat the [coverage and dependency checks](verification.md#order-and-check-the-draft) for all requirement IDs. Check the research baseline and rationale for each implementation decision. Assess implementation readiness against the evidence. Show what can proceed, what must wait and what would unblock it. Could a fresh agent implement and prove each outcome once the named prerequisites are met, without making a product, security or compatibility decision? If not, show the blocker and return to the question rather than deferring it to implementation.

Show the complete draft and wait for explicit agreement before dispatching reviewers. This isn't permission to publish. At any approval gate, if the user declines without giving a reason, ask what needs resolving and pause. Respect a request to stop.

## 4. Review independently and resolve findings

Tell the user the reviewers will check the draft against the repository. Resolve [shared instructions](reviewers/shared.md) and each role prompt to absolute paths. If isolation, instructions or repository access are unavailable, pause rather than substituting an inline review.

Start **three fresh, isolated, read-only subagents in parallel**, one each for [security](reviewers/security.md), [logic](reviewers/logic.md) and [implementation readiness](reviewers/implementation-readiness.md). Enforce read-only permissions where supported.

Use this dispatch verbatim, filling only the placeholders. Each full review gets the same numbered draft, repository snapshot and evidence; only the role path differs. Pass relevant facts, not the conversation, credentials, raw decision records, your assessment or another reviewer's findings. Don't summarize or rewrite the prompts.

```text
Read and follow both instruction files before reviewing independently:
{absolute_shared_path}
{absolute_role_path}

Mode: {Full review or Focused follow-up}
Repository: {absolute_project_root and revision}
Excluded decision store: {configured location, default docs/decisions}
Epic: {canonical key and requirements}
Relevant Epic comments: {facts}
Confirmed constraints and prior decisions: {constraints and stable references}
Research and feasibility evidence: {findings, sources, environments, limits and related work}
Team feedback: {relevant feedback}
Focus: {none for full review; otherwise finding IDs, scenarios, objections and proposed resolution}
Draft revision: {revision identifier}
Specification:
{complete numbered draft for full review; affected passages for focused follow-up}
```

Wait for all three full reports. A failed or **Incomplete** review isn't a clean result. Resolve missing inputs through the appropriate research or decision lookup path and resume only the missing review work. If blocked, report why and pause.

You own resolution. Combine related findings, retaining their IDs, and handle each as follows:

- **Clear fix:** If the agreed design already determines the answer, make the correction and check it against the reported scenario and the rest of the spec. For example, align a contradictory example with the agreed access rule. If the draft already covers the case, identify the passage that resolves it. Move on without another review.
- **Uncertain or conflicting findings:** Propose a resolution. Use the same dispatch in **Focused follow-up** mode once for each affected role only. Include the relevant objections without attributing them or requesting consensus. Apply and verify a clear resolution. Escalate remaining disagreement or missing evidence to the user rather than repeating the exchange.
- **Still unresolved or requires a user decision:** Stop the exchange. Explain the concrete disagreement, options and trade-offs, ask the user the specific question that will settle it and wait. Go directly to the user for a policy choice the agents can't make. Apply their answer and check the affected scenarios without reopening settled findings.

Proceed once all three reviews are complete and every finding is accounted for. Recheck readiness after resolving findings. Before saving, get user agreement on any material change to readiness, scope, behavior, contracts, security, rollout or acceptance criteria, even if the fix was quick. Don't ask twice about a change the user already approved.

## 5. Save, share and hand off

Follow [local review and publication](publication.md). Keep the spec local until the user approves both the file and sharing. Confirm the PR is ready for review before commenting on the Epic or announcing it in Slack. For feedback at any point, including after publication, resume at the existing proposal, repeat design and review for changes to meaning, and obtain fresh approval before publishing the revision.
