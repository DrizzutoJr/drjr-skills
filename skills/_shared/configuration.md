# Configure a consuming repository

## Locate the file

Identify the root of the repository where the user will plan or implement work. If ambiguous, ask. Read its agent instructions and any existing `docs/agents/drjr.md`. Resolve paths from that root, not from the installed skill. Keep configuration edits and local storage inside the repository. An external decision store is a reference, not a setup write target.

Use the user's request and existing project instructions to fill in known facts. Ask only for missing details and decisions. Record approved access methods, not credentials, signed URLs or private source contents. Setup performs [read-only checks](../setup-drjr-skills/checks.md) against approved targets. `add-external-resource` may verify read access to the specific resource the user agreed to register. Neither workflow installs connectors, changes repository settings or runs broader research. Setup's optional GitHub workflow is a separate local file edit after resource registration.

## Project and systems

Use this structure for a complete file. Keep `<EPIC_ID>` literal in branch patterns. An empty `Research Sources` section is valid.

```markdown
# Project

Jira project: <key>

## External Systems

- **Slack:** <workspace, read method, PR sender and private implementation thread access>
- **GitHub:** <organization, repository, Git and PR access methods>
- **Jira:** <site, read method, authorized issue creation/updates, comments and label changes, or read-only>
- **Web:** <how to read authorized URLs>

## Decision Records

- **Location:** docs/decisions
- **Access:** Local

## Epic Specs

- **Directory:** `docs/specs`
- **Branch:** `<EPIC_ID>/epic-spec-proposal`

## Pull Requests

- **Approval branch:** `<existing branch name>`
- **Epic implementation branch:** `<EPIC_ID>/implementation`
- **Approval channel:** <Slack channel name or ID>

## Research Sources
```

**Partial configuration:** Setup may save confirmed settings independently. Omit unresolved new values, not existing ones. Never save unresolved placeholders, probe logs or inferred permissions. Preserve explicit read-only policies even if broader capabilities appear. Missing access, an outage or a newly discovered alternative never invalidates a saved choice automatically. Only change an existing value after explicit user agreement. Keep dependent changes together (e.g. workspace and channel); defer the group if it conflicts with existing instructions or identities.

Configure at most one Jira project per repository; a project can span repositories. Name each approved method and enough context to select the right account or instance. Planning still requires one project and directions for all four systems. Resource registration needs the project and the specific system used, not unrelated integrations. A partial file doesn't waive any calling skill's prerequisites.

Record authorized Slack announcement and Jira spec-comment methods. For implementation, establish who can push branches, manage drafts and PRs, update Jira labels and comments, and reach the invoking user via private Slack threads with DM visibility. Record user-confirmed restrictions, not temporary access failures. Check access at use time; missing implementation permissions don't block planning or registration. Read access never authorizes a write.

## Decision store

Setup records one authoritative store, separate from `Research Sources`. Keep only directions here, never a record index or contents. If the store is unresolved on initial setup, leave the `## Decision Records` heading empty so the legacy default cannot silently select a different store. Defer changes that depend on knowing its location.

- **Local:** Use `Local` and a repository-relative directory (default `docs/decisions`). Reject paths escaping the repository, including via symlinks. Older configurations without this section use the default until updated.
- **External:** Use a stable location including the exact repository and directory or equivalent scope, and an `Access` name from `External Systems`. Add `- **Write:** <authorized creation method and destination, or read-only>`. Clarify the intended ref and review route where relevant. Read access alone never grants write access. If the store is read-only or write instructions are missing, allow lookup but report creation as blocked.

Don't register a decision store as a research source. If a broader source includes the store, exclude the decision directory from ordinary research. Changing the location doesn't migrate existing files.

## Specs and PR announcements

Confirm the directory, both branch patterns, approval branch and Slack channel. Only the directory and branch patterns have defaults. Reuse confirmed choices on reruns. The implementation pattern is required only for `implement-epic`.

- **Approval branch:** Require one explicit, literal remote branch name (e.g. `release/next`) for spec and implementation PRs. Never infer it from the current checkout, remote HEAD or repository default. Validate with `git check-ref-format --branch` as a literal argument; reject shorthand, full refs, placeholders and collisions or ref prefix conflicts with work branches. Confirm the exact branch exists in the configured repository and is permitted before use. If missing, direct the user to rerun setup before spec or implementation work. Resolve conflicts with project policy or an existing PR before proceeding; never silently retarget. Amendment PRs still target the implementation branch.
- **Directory:** Use a repository-relative directory for `<EPIC_ID>.md`. Reject paths outside the repository (including via symlinks), Git metadata and overlap with the local decision store. Changing it doesn't move existing specs.
- **Branch:** Store the proposal pattern as text, not a command. Substitute the canonical Jira key for `<EPIC_ID>` (e.g. `HOM-123/epic-spec-proposal`). Check the result with `git check-ref-format --branch` as a literal argument; reject shorthand, the base branch and ambiguous substitutions. Recommend including the key to keep proposals separate. Never reuse a branch belonging to another change.
- **Epic implementation branch:** Apply the same literal branch checks. Require one `<EPIC_ID>` token, e.g. `HOM-123/implementation` after substitution. Reject collisions or Git ref prefix conflicts with the approval branch, the proposal or other work. Derive amendments by appending `-amend-N` to the resolved implementation branch; don't ask for a separate pattern.
- **Approval channel:** Require one unambiguous channel in the configured Slack workspace for **all** drjr PR announcements. Prefer a stable ID or channel link if available. There's no default. This is a delivery destination, not a research source or permission to post. Changing workspace requires reconfirming the destination. Record which Slack method may send formatted messages and broadcast thread replies. Ask about a sender only if write policy is unspecified. Explicit read-only is a confirmed choice; report delivery as blocked without asking again.

## Implementation PR reviews

Keep the optional [review registry](review-skills.md#registry) separate from `Research Sources`. Only `create-review-skill` adds review entries. Don't populate it during setup or reorder it on updates.

## Research source

Each resource is one entry under `## Research Sources`:

```markdown
### <unique descriptive name>

- **Location:** <specific channel, repository, Jira reference or stable URL>
- **Access:** <system name from External Systems>
- **Description:** <what evidence this source provides>
- **Research when:** <which work requires consulting it>
- **Guidance:** <optional instructions for interpreting the evidence>
```

- Reuse the system name exactly, not its access instructions. For example, a GitHub repository URL can use `GitHub` rather than `Web`. Clarify ambiguous locations or access methods.
- Preserve the user's selection rule, including differences between Epics and Tasks. Ask if unclear; don't turn “for identity changes” into “always.” Omit `Guidance` unless useful. Guidance can't expand access or override planning rules.
- During issue planning the local repository and initial Jira project search are automatic. Register only additional, bounded locations. Web access allows specified resources and authorized supporting references, not general search.
- Compare names and locations, including equivalent URLs and aliases. Skip an identical registration. If the same source has a different rule or a name already identifies another location, resolve the conflict with the user before proposing an edit. Preserve distinct scopes such as a single thread versus a whole channel.

## Review and save

1. Validate the settings being saved and their dependencies, and the completeness of each new or changed source. Report deferred items separately. Preserve unrelated text, formatting, sources and local edits. If nothing needs changing, skip the write and return to the calling workflow. On unchanged setup, still report check results and proceed to the resource loop unless the request is preview-only.
2. Show each proposed path and file or diff for preview-only requests, setup and updates to existing entries. Stop after a preview-only request. For setup, present `docs/agents/drjr.md` and the root `AGENTS.md` together, marking unchanged files. Wait for explicit approval of the full proposal, repeating if revised. If declined, leave all files unchanged. For a new entry via `add-external-resource`, the direct request or accepted offer authorizes that addition; no second confirmation is needed.
3. Recheck the target files before writing. Reconcile concurrent edits and skip additions already present. Get fresh approval if the intended edit changes. Apply only approved changes. For setup, verify `docs/agents/drjr.md` before adding its instruction to `AGENTS.md`. Create missing parent directories as needed. `add-external-resource` edits only `docs/agents/drjr.md`.
4. Re-read the results and compare them with the proposal. Report confirmed changes by path. If a write fails or can't be verified, stop and distinguish completed changes from outstanding work.
