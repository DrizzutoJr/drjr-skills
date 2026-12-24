# Coordinate research

Coordinate the investigation; the user decides scope and resolves conflicts. Delegate **all investigation**, including Jira discovery, repository exploration, fact checks and verification skill or process discovery. Ordinary investigation stays read-only. The separate experiment path below applies only to Epic specification. Keep only useful findings in this session. Never create research files or caches.

## Dispatch contract

Use a fresh, isolated subagent for each assignment. Resolve [investigator.md](investigator.md) relative to this file and pass its absolute path **without loading its contents yourself**. Use read-only permissions where supported. If isolated delegation is unavailable, stop and identify the missing capability; don't investigate inline.

Send only:

- The instruction to read and follow that file, work read-only, return findings directly and never delegate.
- A concrete objective, the facts or constraints necessary to interpret it, and what to look for.
- The assigned locations (including the project root for local work), any excluded decision directory, relevant guidance and just the access instructions needed for those sources.

Keep the parent skill, planning stage, requested issue type, full conversation and full configuration out of the assignment. Translate the research focus into factual questions. Don't pass secrets or raw transcripts. The investigator doesn't choose the workflow or decide requirements.

## Choose the starting point

- **Planning a Jira issue:** Start with Jira discovery below.
- **Specifying a validated Epic:** The target is already fixed. Start at directed investigation. Use the existing Epic, spec and reviewed evidence first. Run decision lookup and honor required source rules; delegate repository, Jira, verification and other checks only for remaining gaps. Tell the user what you're checking and why before each research round. Ask if unsure whether an optional investigation is worthwhile. For a source the user offers as evidence, confirm the intended scope if unclear and use only the authorized location and access method. Using evidence doesn't register it.

## First: Jira discovery alone

Dispatch one investigator to search the configured Jira project for duplicates, similar or completed work and dependencies. Restrict this assignment to that project only, even when tickets link elsewhere. Give it the intent, project, any target key to exclude, and Jira access instructions. Ask it to search capability, component and alternate terms across issue types, statuses and repositories, not just exact titles or labels. Have it inspect plausible matches and return keys, links, types, status categories, labels, signs of implementation or spec activity and concrete overlap or relevance. Require an explicit search result: matches, no matches, or incomplete Jira access. Links outside the project are leads for later, not failed Jira checks.

**Wait.** Resolve overlap and access problems under the shared planning rules before commissioning anything else. Repeat this gate if scope changes materially. A selected replacement target must pass the same eligibility checks.

## Planning only: check existing work

After Jira discovery, delegate the [repository and GitHub checks](../existing-work.md#repository-and-github) before directed investigation. Include the target, relevant leads and scope, even for a new issue. Pass concrete search terms, resolved paths, ref names and path safety rules, not the workflow. Require matches, no matches or gaps for each source. Apply the [existing work decision](../existing-work.md#decide-before-proceeding) yourself. For incomplete access, offer a retry or a provisional chat draft only, as for incomplete Jira discovery.

## Then: directed investigation

Before the first requirements interview, automatically run [lookup-decision-records](../../lookup-decision-records/SKILL.md) in parallel with any repository research. Ask which prior choices constrain the specific change and why. Use this helper again for new decision questions. Its dedicated researcher replaces the generic investigator for records. Give ordinary investigators the store location as an exclusion, even within a larger source.

For issue planning, always assign the current repository, including applicable verification skills and what they cover. The repository needs no registration. Evaluate each `Research Sources` entry in `docs/agents/drjr.md` yourself:

- Honor `Research when` conditions, including mandatory ones. Use each `Description` to assess relevance. Favor investigating plausible connections. Skip unrelated material.
- For selected entries, pair `Location` and relevant `Guidance` with the system directions named by `Access`. Don't send the selection rules to investigators. Web access permits configured resources and direct supporting references, not general search.
- Group by source, question or both. Run independent assignments in parallel. Choose depth and number based on uncertainty, not a quota. Wait for results before asking questions they could answer.

## Spec-only feasibility checks

When a design decision turns on behavior that inspection can't settle, announce the question, smallest useful test and what result would settle it. Dispatch a separate isolated subagent for that experiment, not the read-only investigator. Specify permitted commands and inputs, excluded decision store, a time limit, resource or attempt cap, stop conditions and cleanup. Stop at the first conclusive result, limit or unexpected side effect. Report an inconclusive result rather than expanding the experiment. No further delegation.

Use a disposable sandbox with test fixtures for local code, tests or a minimal prototype. Keep production and shared systems, credentials, persistent data and the working tree untouched. Use local substitutes for external services. If safe isolation or authorization is unclear, pause and ask. Clean up even on failure or timeout. Return the observation, reproduction steps, limits and cleanup status; report any leftovers. Record findings that affect the design, not experimental code. This is not verification of the finished Epic.

## Synthesize and follow up

- Separate observations, confirmed decisions, proposals and unknowns. For conflicting evidence, show the competing claims and references, then ask the user which applies. Never silently pick a winner.
- **Incomplete decision lookup:** Briefly tell the user what couldn't be checked. Continue planning without asking them to restore access or approve proceeding. Ask only about a specific unresolved choice that could materially change the issue and that other evidence can't settle. Never treat incomplete access as no match. Skip recording if duplicates can't be ruled out.
- For **other inaccessible sources**, report together what failed, what remains unverified and the impact. Ask how to proceed: reauthenticate and retry, supply information, use an authorized alternative or continue without the source. Retain successful findings. Skipping a source never waives mandatory Jira or existing work checks. Don't cite inaccessible material as evidence.
- Carry forward only findings that matter. Pair each contributing reference with what it established in the issue’s `Sources` or alongside the relevant fact in a spec. Prefer a message over an entire channel. Respect the intended audience; don't expose private content. If none contributed, say so.
- During the interview and drafting, reuse established facts. Delegate targeted follow-ups for new leads or gaps that could materially affect the issue. Stop when more research is unlikely to change it. If no work is needed, explain why and offer to stop.
