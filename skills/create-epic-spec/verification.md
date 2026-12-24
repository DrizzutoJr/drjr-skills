# Plan verification during design

Use the [shared verification rules](../_shared/verification.md) for evidence. Verification is a plan for implementation, not a claim that the proposal works.

## Agree where to test

Before drafting, sketch the **test seams**: the interfaces through which tests will exercise the proposed behavior. Ask the repository investigator for existing interfaces, comparable tests and what each actually observes. Reuse evidence already gathered.

- Prefer the fewest existing interfaces that can reliably expose success, failure and side effects. Start at the highest practical level a caller uses. Add a narrower or new seam only for a specific gap, and explain what the higher-level test would miss.
- Show the user what each proposed interface can and cannot prove in plain language. For example: “I'd test through each app's sign-in and protected requests, checking both the response and whether the write occurred. Does that cover what you expect?” Confirm during the design conversation; don't ask again if already agreed.
- A test seam is where a test exercises behavior, not a verification skill. Agreeing where to test doesn't authorize building new tooling. Keep inspection of internal constraints under Verification.

## Resolve gaps with the user

1. Sketch the stories and implementation decisions. Have the repository investigator check the actual coverage of existing skills and repeatable processes, including partial coverage. Reuse the feasibility findings. Check that the intended runner has the necessary environment, hardware, access and fixtures. A local substitute doesn't prove a deployed integration. If access is incomplete, report what's unknown rather than declaring a gap.
2. For each uncovered behavior, explain the missing proof and ask whether to **extend** a suitable existing skill or process, **create** a new one, or **document a repeatable check** without building reusable tooling. Offer only viable options. For this question only, make an exception to neutral grilling: recommend an extension when the behavior fits an existing responsibility. Group gaps with the same remedy, then wait for a choice.
3. If approved, add the creation or update as an early engineering user story. Name what it must detect, mark it **Create** or **Update** in Verification and identify the dependent stories. Schedule prerequisites and a failing baseline before the dependent behavior where feasible. For a new project verification skill, direct the engineer to native pstack `create-verification-skill`. For existing skills check the relevant feature map and harness; use native `maintain-verification-skill` for drift. Require live proof of new journeys once the behavior exists. Don't invoke generators, create permanent tooling or file Jira issues during speccing.
4. If the user declines reusable tooling, agree on a manual or other repeatable process with a clear pass condition and evidence. If no credible check is possible, explain the remaining gap and pause for a decision.

## Order and check the draft

- Give every story (US), mandatory implementation decision (ID), mandatory testing decision (TD) and verification procedure (V) a unique stable ID within its series. Preserve IDs across edits, reorderings and amendments. Check the [last issued numbers](../_shared/verification.md#stable-ids-across-revisions) against the previous draft before allocating IDs. Never reuse retired IDs. Add missing IDs to legacy drafts without changing established ones.
- Check each requirement's **Required outcome** and **Depends on**. List only necessary prerequisites by requirement ID. Check across all three kinds for missing references, self-dependencies and cycles. Resolve conflicts before presenting. Order by prerequisites, then suggested sequence; independent work may proceed in parallel.
- Place each mandatory prerequisite and assumption check before the first story, verification step or rollout that relies on it. Record external dependencies in [Feasibility and Constraints](template.md#feasibility-and-constraints) and keep the work with its owner rather than adding it as a coding task here.
- Verify the verifier separately. For approved verification work, include a process showing it detects the missing behavior before implementation where feasible, then passes after the change. Use known failing and passing fixtures if a live baseline isn't possible. A verifier cannot prove its own correctness just by reporting success.
- Map every US, ID and TD to one or more V procedures. Check both directions: every required outcome has proof and every procedure references real requirements with a specific claim for each. Verify mandatory ordering with historical evidence and internal constraints by inspection where needed. Prove testing decisions by checking the tests and what they detect, not just that a suite passes. Recheck against all Epic outcomes after revisions.
