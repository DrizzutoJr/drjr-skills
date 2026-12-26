# Resolve blockers and amend the spec

Ask the blocked agent for the requirement, observed obstacle, attempted approaches and what would unblock it. Answer from confirmed context first. If needed, use the [standard dispatch](SKILL.md#dispatch-phase-agents) for a [read-only investigator](agents/investigation.md). Supply the focused question, affected requirement, observations, prior attempts and authorized project resources. Handle decision questions separately through [dedicated lookup](../_shared/decision-records.md). Return a supported answer directly to the blocked agent. Don't turn difficulty, a preferred design or missing access into a requirement change. For unresolved access or authority, explain the required action and wait.

## Jira status

Keep the issue in `implementing` during pauses, human waits, verification problems, investigations and amendments. Explain the obstacle, impact and resolution criteria in the appropriate [notices](publication.md#blockers). Preserve ownership, lifecycle labels and resume gates. A status change or merged amendment alone doesn't clear other impediments. Recheck before resuming. Only a verified handoff or [explicit discard](../_shared/jira-status.md#discard-an-implementation) releases implementation ownership.

## Pause before changing requirements

If a spec change is necessary, pause **all** implementation, validation, review and verification. Follow the selected execution reference's **Pause** procedure. Request native Pause Safely and a worker-by-worker stop report. Don't cancel the owner as a shortcut. Confirm every writer has stopped, including detached workers and their write-capable processes. If uncertain, [recover supervision](start.md#resume) before proceeding.

Use the last integrated state if the owner has finished. Integrate recoverable work, retain the blocking evidence and remaining work, and commit and push scoped progress to the implementation branch. You own the push. Verify the remote checkpoint before releasing agents or temporary checkouts. Preserve work on failure; don't open an amendment against a stale checkpoint.

Favor a focused amendment even across several sections. Only if the original Epic outcome is no longer reasonably achievable this way, [notify Jira and the user](publication.md#blockers), recommend a confirmed discard for redesign and preserve the checkpoint. Until disposition is confirmed leave the issue implementing. Don't launch a redesign or discard the implementation.

## Propose one amendment

1. Check existing amendment PRs and refs first. Resume the matching outstanding amendment rather than opening a duplicate. Otherwise append `-amend-N` to the implementation branch, starting at 1 and advancing past all previous numbers, including deleted branches found in PR history. Validate the full branch name, reject collisions and create a separate worktree from the verified checkpoint.
2. Use the [standard dispatch](SKILL.md#dispatch-phase-agents) for the [amendment author](agents/amendment.md). Provide the amendment worktree and spec path at the checkpoint, absolute path to [spec conventions](../create-epic-spec/template.md), blocker, investigation findings and proposed resolution. Authorize only uncommitted edits to that spec.
3. Inspect the scoped change for consistency, not three formal spec reviews. Confirm the implementation head hasn't moved. Commit and push only the spec, then open and verify one PR **into the implementation branch**, titled `(amend)HOM-123 : Revise session invalidation requirements` using the actual key and change. Describe the obstacle, why a change is necessary, the proposed resolution and consequences. Link the Epic.
4. [Notify Jira and the private thread](publication.md#blockers). Keep the implementation PR in draft if one exists. Don't post amendment requests on it or the superseded proposal.

## Wait for human disposition

On pickup, confirm both notices were delivered and repair only missing ones. Use native PR notifications or bounded status waits; recheck the exact PR, repository and base. A failed read isn't closure. Suspend periodic progress messages, not monitoring. No reminders, deadline, inferred approval or automatic response to intermediate edits or review comments.

- **Open:** keep waiting, even if approved. Never merge it yourself.
- **Merged:** [synchronize the implementation worktree](#resume-after-an-amendment-merge) before restarting.
- **Closed unmerged:** inspect the explanation. If it resolves the obstacle under the unchanged spec, resume with that answer. Otherwise notify Jira and the user and wait for direction. Don't reopen or resubmit the rejected change automatically.

## Resume after an amendment merge

1. Fetch and pin the remote implementation tip. Confirm it includes the amendment PR's actual merge result, including for squash or rebase. Reconcile any unrelated changes before proceeding.
2. Require the owned implementation worktree, expected checked-out branch, no active writers and a clean tree. If behind, fast-forward **only** to the pinned SHA (`git merge --ff-only --no-overwrite-ignore <sha>` in that worktree). If dirty, ahead, divergent or uncertain, preserve the work and reconcile before retrying. Never reset, overwrite edits or create a merge commit.
3. Confirm local HEAD and the current remote tip both equal the pinned SHA. Recheck path safety and read the **actual merged spec** at that revision. Verify the working copy matches it. If the tip moved, repeat reconciliation. Reassess ordering, completed work, review exclusions and verification selection. Discard stale results.
4. Remove the amendment worktree only if owned, clean, safely incorporated and pushed. Recheck [Jira status](#jira-status) and remaining impediments. Once clear, notify the user and use native Session Pickup with a [fresh owner](SKILL.md#2-implement) and the confirmed revision. Don't resume stale workers. No new resume prompt within the active run.
