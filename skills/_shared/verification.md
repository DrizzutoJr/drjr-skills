# Plan proof, don't run it

Map outcomes or acceptance criteria to evidence using the repository investigator's coverage findings. If coverage is unclear, delegate a targeted follow-up. Don't assume a skill or process covers a behavior from its name alone.

- **Covered:** Name the exact skill or process and the behavior it must prove. Group checks that use the same method.
- **Uncovered:** Describe the action, expected observation and evidence to capture. This works for partial coverage or when no suitable skill exists. Never present planned capabilities as already available or claim planned checks have run.

An Epic needs an initial strategy the spec author can refine. An Epic spec or a Task needs proof for every criterion, including regressions. Resolve unclear pass conditions before drafting.

## Stable IDs across revisions

Keep a **Last issued** line in the Task or spec itself. Track the highest number ever assigned per series, not the count of active items. Start new series at zero. For each new item increment its series first, then assign that number. Never lower a counter or fill a gap, even after deleting the highest ID. If AC-3 was removed and AC=3, the next criterion is AC-4. Retired items need no verification; remove stale references.

For existing work with missing or inconsistent counters, recover the maximum per series from current and prior Jira descriptions or spec revisions (including amendments). Follow the calling workflow's research and access rules. If the history is incomplete, ask for the last issued numbers before allocating new IDs; don't assume the visible maximum is safe. Reconcile counters if the source changes before saving.

## What counts as a verification skill?

Use [pstack's definition](https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/docs/guide/09-make-it-yours.md#L72): “A skill that must drive your app and prove behavior is a verification skill.” Check the relevant feature map, real user entry points, observable results, side effects and retained evidence. Distinguish app-driving skills from standalone harnesses, tests, inspection and formal verification. An unexercised path isn't proved by a different one.
