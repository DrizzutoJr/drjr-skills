# Claude Code execution

Use the official installed pstack plugin. Resolve its root once and supply the absolute `docs/harness/claude-code.md` and `skills/poteto-mode/SKILL.md` paths. Follow that adapter for tool, model, effort and transcript mappings. If the installed mapping doesn't support a required operation, block rather than importing Pi behavior.

## Orchestrator

- **Preflight:** In a persistent top-level session verify `Agent` with nested delegation, `ListAgents`, `SendMessage`, `TaskStop`, `CronCreate`, `CronList` and `CronDelete` (load deferred tools if needed). Check access to the assigned worktree, scoped session evidence and required commands under the actual permission policy. See [Claude Code setup](../../../README.md#set-up-the-epic-owner-in-claude-code).
- **Dispatch:** Use fresh native `Agent` calls. Launch the implementation owner as a background `general-purpose` agent, not the packaged worker. Give it the filled dispatch with no Pi prefix. Use the assigned worktree, not another automatic checkout. Agents may inherit the original directory: use absolute paths and explicitly target the assigned directory for every command and descendant.
- **Ready → Go:** Retain the owner ID. Verify successful reads of the installed adapter and full skill by that agent. Match its read calls to successful results in this session's subagent transcript by ID. Inspect only relevant evidence, not unrelated sessions or private reasoning. This is the adapter's prescribed loading mechanism, not slash activation. After the common startup checks, send **Go** to that ID via `SendMessage`. Use this only to continue the same assignment, never to restart interrupted work. Never use a message as a status probe.
- **Supervision:** Use `CronList` to reuse or create one session-only `CronCreate` (`cron: "*/30 * * * *", recurring: true, durable: false`). Retain the ID. Remove only that job with `CronDelete` during human waits and on exit. Restore it on resumption or expiry. Inspect `ListAgents`, task notifications and scoped session metadata, including parent IDs. An owner can finish a turn before its workers. Route any outstanding result to the same owner for collection; don't take over engineering.
- **Pause:** Send **Pause** to an active owner to stop dispatch. Inventory descendants even if the owner returned; don't wake a finished owner to pause it. A nested owner can be denied permission to stop its own writer. As root, use `TaskStop` on confirmed active writers by task ID as needed. Reconcile terminal notifications, live agents and write-capable subprocesses. A missing task or rejected tool result alone proves nothing. If uncertain, preserve work and block. Never stop unrelated tasks.
- **Recovery:** After interruption, follow the adapter's fresh-agent handoff. Supply the last confirmed outcome, preserved changes, interrupted prerequisites and outstanding work, not the conversation. For interrupted engineering repeat the owner startup checks before authorizing a fresh worker. Don't restart a stopped writer by messaging it.

## Implementation owner

Before **Ready**, use `Read` on the supplied adapter and complete `poteto-mode/SKILL.md`. Follow them and the applicable playbook. Resolve the assigned worktree explicitly. Launch `pstack:poteto-agent` with the adapter's mapped model and effort. Pass absolute paths for the installed instructions and worktree.

Prefer foreground workers when awaiting a result. For foreground calls that omit IDs, reconcile native task notifications and parent/tool-call IDs with the root before handoff. For background work report worker and shell task IDs immediately. A turn ending with outstanding work is a progress report, never final completion. On **Pause**, stop dispatch and report all outstanding IDs to the root for termination and confirmation. Distinguish a denied command from an interrupted process using actual task events and side effects.

## Review model

For a non-Claude pstack selection, use the installed adapter's documented fallback: omit `model` and disclose the requested role/model, substitution and observed model/vendor. Confirm a separate reviewer actually examined the required evidence. Report a same-vendor review as such, never as cross-vendor. This exception applies only to pstack model routing; it cannot waive a spec requirement, a registered review's rules or missing evidence.
