# Repository-owned pstack for Pi

Use the **consuming repository root**, not the drjr installation or the user's Pi directory. The two project files below are the authority for local and cloud runs. Never invoke `setup-pstack`, edit personal settings, change trust, install packages or copy a user's model choices into the project. Preserve unrelated Pi settings.

## Project files

- `.pi/settings.json` → `pstack` holds the native model sheet. Require `defaults` (the adapter's defaults revision), `budget` and a complete `models` object **in the project file itself**, not just the merged settings. Pi merges objects recursively and replaces arrays. An omitted role could silently inherit a personal choice.
- `.pi/agents/epic-owner.md` selects the independent implementation owner. It's a `pi-delegate` profile, not a pstack role. Require the name, startup limits and tools below. Replace the model placeholder with an approved literal model and effort. Never use the packaged worker as owner.

```markdown
---
name: epic-owner
description: Own one Epic implementation in an independent Pi session.
model: <provider>/<model-id>:<effort>
tools: read, bash, edit, write, subagent, bg_wait
---

Follow the assigned scope and pass its limits to every worker. Startup is read-only until the orchestrator authorizes engineering.
```

For the [pinned Pi adapter](../../docs/installation.md#set-up-pstack-in-pi), use `"defaults": 3` and a budget string such as `"medium (high)"`. Use these exact `models` keys:

- One string each: `feature, refactoring` (one key), `bug-fix`, `perf-issue`, `hillclimb`, `judgment and prose`, `swarm workers`.
- Ordered nonempty arrays: `arena runners`, `arena cross-judge pool`, `interrogate reviewers`. Preserve seat counts, order and intentional repeats. Arena needs at least two runners; its judge pool selects one eligible judge in order, not the whole panel.

Use `provider/model-id:effort` for the owner, every role and every seat. Require a concrete provider, model and supported effort (`low`, `medium`, `high` or `xhigh`), never `auto`, `inherit-parent`, an alias or a placeholder. Check actual model vendors, not just provider names. Require at least two vendors and an eligible different-vendor judge and trail reviewer for the work. Do not invent a pstack role for a separate reviewer.

## During setup

1. Inspect the project files independently of the effective session. Before reading or writing, reject symlinks in either path, escapes, non-regular files and overlap with decision storage. Treat missing files as new targets. Defer unsafe paths, ambiguous or duplicate keys, malformed files and conflicts rather than replacing them. Flag ignored or untracked files that won't reach another checkout. Don't expose secrets from unrelated settings in previews.
2. Skip configuration questions for planning-only requests. If Pi implementation is requested or already configured, continue. Otherwise ask whether to configure it now or defer. On a refresh, reuse confirmed project values. Missing dependencies never block unrelated setup. Use the installed Pi adapter's model-sheet reference and `setup-pstack` role definitions as **read-only references**. Compare the version and role set with the contract above; report incompatibilities instead of silently migrating. Use read-only model listings if available, not live calls or agent dispatch. A listing isn't proof of access.
3. Ask for missing team choices: reasoning budget, owner, role assignments, efforts and ordered panels. Offer `large (xhigh)`, `medium (high)` or `small (medium)`. Use the adapter's budget rules to propose explicit efforts for every role and seat. Budget alone doesn't recalculate them. Show the resolved assignments, including any unavailable on this machine. A developer's access is not the team's policy. Preserve existing assignments unless a change is approved; never substitute a local model. If choices are incomplete, defer the Pi changes together and report what remains.
4. Include the two paths in the [shared setup review](configuration.md#review-and-save). Show only the proposed diff for existing files. Redact sensitive context, and never store credentials or machine-local paths. Merge only the approved `pstack` fields, preserving unrelated JSON, custom profile instructions and formatting. Don't add package declarations or write a duplicate model sheet in `drjr.md`. Validate and recheck both targets before any write. After approval, verify the pair against the proposal. Report partial failures and stop. Leave commits to the user. Remind them to include both files in the implementation source and start a fresh trusted session.

## Before Pi implementation

1. Require a complete project configuration, independent of personal defaults. Before starting work or resuming engineering, compare against the **committed** pair in the selected source or resumed implementation revision. Reject missing, unsafe, locally modified or conflicting policy. Check the assigned worktree again before dispatch. Don't use a checkout's uncommitted settings to authorize another revision.
2. Verify project trust and that the active adapter's effective role lines, efforts, budget, panels and owner profile match the repository. Check the actual owner session too before **Go** and on continuation. Require the expected owner model and effort, not just a profile name. A personal-only configuration, disabled project loading, stale session, conflicting profile or unverifiable result blocks implementation. Don't change global settings or grant trust to fix it.
3. Verify required model access through the [runtime preflight](../implement-epic/start.md#check-capabilities-before-dispatch). Check observed routing and effort for each pstack dispatch against its project assignment. Don't accept fallback models, dropped seats or a same-vendor replacement for cross-vendor review. On drift, unavailable requirements or missing evidence, pause, preserve work and report the exact gap. Never rerun setup unattended.
