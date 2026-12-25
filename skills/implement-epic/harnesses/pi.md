# Pi execution

## Orchestrator

- **Preflight:** Apply the [Pi project checks](../../_shared/pi-pstack.md#before-pi-implementation) to the pinned source or resumed revision before commencement. Require a persistent top-level session with background `delegate`, `delegate_list`, `delegate_steer`, inspectable owner sessions and session-bound `schedule_prompt`. Check the effective `epic-owner` profile starts an independent Pi RPC session with native pstack, `subagent` and `bg_wait`. Verify usable configured models from at least two vendors. See [Pi setup](../../../docs/installation.md#set-up-the-epic-owner-in-pi).
- **Dispatch:** Verify the assigned worktree matches the project files. Include the absolute [Pi project checks](../../_shared/pi-pstack.md#before-pi-implementation) path and approved project file paths in the owner’s role inputs. Use fresh `pi-subagents` assignments for the five non-implementation roles. Only the implementation owner uses `delegate`: set `agent: "epic-owner"`, a short Epic description, `cwd` to the absolute implementation worktree and `isolated: false` (no extra clone). For `task`, concatenate the literal `/skill:poteto-mode`, one space and the filled dispatch. Nothing precedes the slash.
- **Ready → Go:** Retain the background job ID. Confirm Pi expanded the installed skill body in the first user message and the latest `pstack-mode` custom entry on the active session branch has `data: true`. Inspect only this job's relevant session entries (normally `~/.pi/agent/sessions/delegates/*_delegate-<id>.jsonl`). A skill read or `skills` option isn't activation. Verify the owner’s actual model and effort and compare its loaded pstack role assignments with the project, including after a resume. After the common startup checks send **Go** via `delegate_steer` to that ID.
- **Supervision:** Use `schedule_prompt` (`action: "add", type: "interval", schedule: "30m"`, no separate model). List and reuse the job, disable during human waits, re-enable on resumption and remove by job ID on exit. Yield the orchestrator turn while awaiting reports. Inspect `delegate_list`, the owner's latest `Progress:` messages and worker status metadata. Don't steer for status: steering can revive a finished job.
- **Pause:** Check the job is active before sending **Pause** via `delegate_steer`. Don't cancel the owner as a shortcut. Revive a settled owner only for deliberate continuation of the same assignment after reconciling mode, revision and workers.

## Implementation owner

Require Pi's expanded `poteto-mode` skill and active mode instruction before **Ready**. Follow the supplied Pi project checks. Report the loaded budget, role and panel assignments with **Ready**, or return **Blocked** on mismatch or uncertainty. Recheck mode and policy on continuation. Never accept a worker substitution or reduce a panel to bypass a missing model. Use the supplied Pi mapping and packaged `pstack.poteto-agent` worker.

- Use async runs for interruptible work. Stay in this RPC run and use `bg_wait` for outstanding workers even if a launch notice suggests ending your turn. Continue supervising after each wait window. For missing results, reconcile `subagent` status and native output archives or artifacts.
- On **Pause**, interrupt active writers with `subagent({action: "interrupt", id})`. Use `bg_wait` and `subagent({action: "status", id})` to confirm **State: paused** and **Process terminal: observed**, or verify actual completion. On explicit continuation of unchanged work, resume applicable workers via `subagent({action: "resume", id, message})`. Track replacement run IDs and collect their results.

## Review model

Require a different model vendor from the one that did the work for `show-me-your-work` and any other native cross-vendor obligation. Verify the actual dispatch. Same-vendor substitution doesn't qualify on Pi.
