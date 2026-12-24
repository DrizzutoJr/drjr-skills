# create-epic-spec

Turn a Jira Epic into a spec that an implementation agent can use without the design conversation. You and the agent settle what matters, three independent reviewers check the proposal, and your engineering team reviews the spec in a pull request. It records the initial PR and each published spec revision in separate Jira comments. Sharing includes the [mapped Jira outcome](publication.md#synchronize-the-epic): Human Needed pending approval or Not Ready for a start blocker. With optional automation an eligible merge moves the Epic to Ready. Otherwise reconcile manually or rerun with the key and evidence of the merge or resolved blocker. It never edits other Epic fields, implements the change or merges the PR.

## Run the skill

Run [setup](../setup-drjr-skills/README.md#where-do-specs-and-pr-announcements-go) first, including on existing installations missing the approval branch, spec or Slack settings. Use a harness with isolated subagents. Start a new session with the key from [plan-epic](../plan-epic/README.md) or another Epic in the configured project:

- Claude Code: `/drjr:create-epic-spec HOM-123`
- Pi: `/skill:create-epic-spec HOM-123`

A Jira issue URL from the configured site also works. The skill stops if it cannot verify the site, even if the configured site has an Epic with the same key. Without one identifiable Epic ID, the skill stops and asks you to try again.

## Design and review

[View the workflow diagram](../../docs/flow_diagrams/create-epic-spec.md) · [See the spec template](template.md) · [Read a completed sign-in spec](examples.md)

Before drafting or revising, the agent checks [existing work](../_shared/existing-work.md), including Jira labels, branches, worktrees, specs and PRs. It resumes an open proposal or starts from the merged spec. If implementation has taken over, even a still-open proposal is no longer the place to edit the spec. Use the [implementation amendment process](../implement-epic/README.md) for active blockers.

The agent checks relevant [decisions](../lookup-decision-records/README.md) and tells you when it's researching. You can share evidence during the discussion. [add-external-resource](../add-external-resource/README.md) can offer to register a source **after** the task; using it now doesn't register it.

The design process and [template](template.md) are adapted from Matt Pocock’s [to-spec](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/to-spec/SKILL.md) ([MIT license](../_shared/pocock-license.md)). The agent builds on what you've already settled and asks only about remaining design choices.

Before settling the design, the agent [checks feasibility](feasibility.md), including network policy, identity and permissions, external services, test infrastructure and hardware, deployment restrictions, repository ownership and verification tools. It also looks for other Jira work that could change the design or delivery order. If inspection can't settle a design question, the agent can run a time-limited experiment in a disposable sandbox. A successful local experiment doesn't establish production access.

**Feasibility and Constraints** separates confirmed capabilities, assumptions, external dependencies and unresolved blockers. **Ready** means evidence supports the design and verification plan without outstanding material assumptions or external prerequisites. **Conditionally ready** names what must be confirmed before each dependent step. **Blocked** explains why the proposed work can't proceed. A team can discuss a blocked design without authorizing implementation. None of these ratings moves the Epic in Jira.

The problem and solution describe the change from the user's perspective. When a diagram helps, the solution ends with Mermaid.

Before drafting, you agree on where to test the behavior. For example, can the existing sign-in and protected request tests show that an employee lost access, or do you need another way to observe the result? The agent looks for similar tests in the project before proposing a new approach.

The research baseline identifies the repository commits inspected. Stories appear in suggested implementation order, but their IDs don't change when reordered. When proof is missing, the agent asks whether to extend an existing skill or process, create one, or document a repeatable check. Schedule verification prerequisites early. For new app-driving skills use pstack's native `create-verification-skill`; prove each new journey once the behavior exists. Independent stories can proceed in parallel.

**Implementation Decisions** gives a reason for every numbered choice. The spec preserves contracts and constraints, not a list of files to edit or a guessed migration number. **Testing Decisions** explains what tests to build and why.

Each story (US), mandatory implementation decision (ID) and testing decision (TD) has a stable ID, required outcome and explicit dependencies. **Verification** maps each of these to one or more verification skills or processes (V) with the evidence they must produce.

### Implementation PR reviews

All [registered reviews](../create-review-skill/README.md) apply by default. To skip one for this Epic, give its name and a short reason, e.g. “Skip review-local because the local reviewer is offline.” The optional **Review Exclusions** section has no effect on the three reviews of this spec.

### Independent reviews

After you agree on the draft, three reviewers work in parallel. Each receives the same draft and evidence, the [shared review instructions](reviewers/shared.md) and one fixed role prompt:

- **[Security](reviewers/security.md):** Are access boundaries, sensitive data and safeguards preserved even when something goes wrong?
- **[Logic](reviewers/logic.md):** Does the design cover the Epic, and would the planned checks catch incorrect behavior?
- **[Implementation readiness](reviewers/implementation-readiness.md):** Could a fresh agent implement and verify the spec without the original conversation or a missing product decision?

Each reviewer can independently inspect local code, configuration, documentation, tests and verification definitions. They don't run code, edit files, access decision records directly or contact external services. The [dispatch template](SKILL.md#4-review-independently-and-resolve-findings) shows exactly what they receive.

For example, in the [sign-in spec](examples.md#verification), checking only that a disabled employee can't sign in would miss a session left open through deactivation and reactivation. A reviewer would identify US-3 and ID-3, explain how the old session could regain access and describe the check that would catch it.

The main agent fixes and verifies straightforward findings without another review. If a finding is unclear, it proposes a resolution and asks only the affected reviewers for one focused follow-up. If they still disagree or the choice is yours to make, the agent explains the trade-offs and asks you to decide. Material changes always need your agreement before the file is saved.

With the setup defaults, review `docs/specs/HOM-123.md` on `HOM-123/epic-spec-proposal`. Approving the file doesn't publish it. You get a separate preview and a choice about opening the PR, commenting on the Epic and sharing the PR in Slack. Say what's missing to keep revising, or stop with the local file.

## What the team sees

Example PR title: `(spec)HOM-123 : Introduce centralized sign-in for internal applications`. The PR description includes every review talking point. For Slack’s **Important Notes**, the agent selects up to five of those points, most important first. Both Slack messages link to the PR, proposed spec and Epic, then mention the Jira assignee when their Slack identity is confirmed. The spec link follows the proposal branch in Slack and the PR description.

### Jira Epic comments

When the PR is ready for review, the agent comments on the Epic:

> The spec PR for HOM-123 has been raised and is ready for review: https://github.com/example/app/pull/42

Each published spec revision gets a new comment so readers can follow how the proposal evolved:

> The spec PR for HOM-123 has been updated and is ready for review: https://github.com/example/app/pull/42
>
> Summary of Change: Both apps must now reject sessions opened before deactivation, even after the employee is re-enabled. This prevents an idle session from regaining access.

Earlier comments stay intact. Retrying the same revision checks for delivery first, without reopening the PR or repeating a successful Slack announcement.

### Initial announcement

> 👓 **Spec PR Raised : HOM-123 - Introduce centralized sign-in for internal applications**
>
> *PR :* [github.com/example/app/pull/42](https://github.com/example/app/pull/42)<br>
> *Spec*: [github.com/example/app/blob/…/HOM-123.md](https://github.com/example/app/blob/HOM-123/epic-spec-proposal/docs/specs/HOM-123.md)<br>
> *Epic*: [example.atlassian.net/browse/HOM-123](https://example.atlassian.net/browse/HOM-123)<br>
> *Assignee*: @Alex
>
> **Summary**<br>
> Employees will use their company identity for Inventory and Orders so administrators can revoke access to both applications in one place.
>
> **Important Notes**<br>
> • Existing accounts retain their current permissions.<br>
> • Disabling an identity must block new sign-ins and invalidate open sessions.<br>
> 🙏 Please review and merge or discuss/comment any findings so the spec can be updated.

### Update in the original thread

> ❗ **Spec PR Update : HOM-123 - Introduce centralized sign-in for internal applications**
>
> *PR :* [github.com/example/app/pull/42](https://github.com/example/app/pull/42)<br>
> *Spec*: [github.com/example/app/blob/…/HOM-123.md](https://github.com/example/app/blob/HOM-123/epic-spec-proposal/docs/specs/HOM-123.md)<br>
> *Epic*: [example.atlassian.net/browse/HOM-123](https://example.atlassian.net/browse/HOM-123)<br>
> *Assignee*: @Alex
>
> **Summary of Change**<br>
> The spec now covers employees who are disabled and re-enabled between requests. Both apps must reject the old session and require a fresh sign-in.
>
> 🙏 Please review and merge or discuss/comment any findings so the spec can be updated.

## Address team feedback

Continue in the same session or start a new one with the same key. For example:

```text
/drjr:create-epic-spec HOM-123 The team wants the spec to clarify what
happens to an open session if an employee is disabled and re-enabled
between requests. Resolve the conflict in the verification steps
against the approval branch and update the existing PR.
```

The skill reuses the open proposal, checks the revised design and asks before publishing updates. Each approved update gets one reply in the original Slack thread. If the original announcement is **more than one hour old**, the skill also shows that reply in the approval channel using Slack’s “Also send to channel.” At exactly one hour or less, the reply stays in the thread. Later replies don’t restart the clock. A failed Slack post can be retried without opening another PR.

Review the PR with your team and merge it when approved. Spec and implementation PRs target the **Approval branch** you chose in setup. Specification work doesn't require the `drjr-skills:epic` label. **For implementation**, check readiness and outstanding prerequisites, confirm the label and make sure the spec reaches that branch, then run [implement-epic](../implement-epic/README.md) in a new [Claude Code or Pi session with Epic supervision](../../README.md#epic-implementation-requirements) using the Jira key. If you explicitly start from an open proposal targeting that branch, the implementation PR takes over review of the spec. Further edits to the proposal won't carry over.
