# create-epic-spec

Turn a Jira Epic into a spec that an implementation agent can use without the design conversation. You and the agent settle what matters, two reviewers check the proposal, and your engineering team reviews the spec in a pull request. This skill doesn't edit Jira, implement the change or merge the PR.

## Run the skill

Run [setup](../setup-drjr-skills/README.md#where-do-specs-and-pr-announcements-go) first, including on existing installations missing the spec or Slack settings. Use a harness with isolated subagents. Start a new session with the key from [plan-epic](../plan-epic/README.md) or another Epic in the configured project:

- Claude Code: `/drjr:create-epic-spec HOM-123`
- Codex: `$drjr:create-epic-spec HOM-123`
- Pi: `/skill:create-epic-spec HOM-123`

A Jira issue URL containing the key also works. Without one identifiable Epic ID, the skill stops and asks you to try again.

## Design and review

[View the workflow diagram](../../docs/flow_diagrams/create-epic-spec.md) · [See the spec template](template.md) · [Read a completed sign-in spec](examples.md)

The agent reads the Epic and any existing proposal. It checks relevant [decisions](../lookup-decision-records/README.md), tells you when it's researching and asks focused questions about unresolved choices. You can share evidence during the discussion. [add-external-resource](../add-external-resource/README.md) can offer to register a source **after** the task; using it now doesn't register it.

After you agree on the draft, separate security and logic reviewers check the same version. The main agent fixes and verifies straightforward findings without another review. If a finding is unclear, it proposes a resolution and asks only the affected reviewers for one focused follow-up. If they still disagree or the choice is yours to make, the agent explains the trade-offs and asks you to decide. Material changes always need your agreement before the file is saved.

With the setup defaults, review `docs/specs/HOM-123.md` on `HOM-123/epic-spec-proposal`. Approving the file doesn't publish it. You get a separate preview and a choice about opening the PR and sharing it in Slack. Say what's missing to keep revising, or stop with the local file.

## What the team sees

Example PR title: `(spec)HOM-123 : Introduce centralized sign-in for internal applications`. The PR description includes every review talking point. For Slack’s **Important Notes**, the agent selects up to five of those points, most important first. Both Slack messages link to the PR, proposed spec and Epic, then mention the Jira assignee when their Slack identity is confirmed. The spec link follows the proposal branch in Slack and the PR description.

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
between requests. Resolve the conflict in the acceptance criteria
against main and update the existing PR.
```

The skill reuses the open proposal, checks the revised design and asks before publishing updates. Each approved update gets one reply in the original Slack thread. If the original announcement is **more than one hour old**, the skill also shows that reply in the approval channel using Slack’s “Also send to channel.” At exactly one hour or less, the reply stays in the thread. Later replies don’t restart the clock. A failed Slack post can be retried without opening another PR.

Review the PR with your team and merge it when approved. **After merge**, start a new session with the planned `implement-epic` skill and the Jira key.
