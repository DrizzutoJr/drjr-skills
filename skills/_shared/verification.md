# Plan proof, don't run it

Map outcomes or acceptance criteria to evidence using the repository investigator's coverage findings. If coverage is unclear, delegate a targeted follow-up. Don't assume a skill or process covers a behavior from its name alone.

- **Covered:** Name the exact skill or process and the behavior it must prove. Group checks that use the same method.
- **Uncovered:** Describe the action, expected observation and evidence to capture. This works for partial coverage or when no suitable skill exists. Never present planned capabilities as already available or claim planned checks have run.

An Epic needs an initial strategy the spec author can refine. An Epic spec or a Task needs proof for every criterion, including regressions. Resolve unclear pass conditions before drafting.

## What counts as a verification skill?

Use [pstack's definition](https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/docs/guide/09-make-it-yours.md#L72): “A skill that must drive your app and prove behavior is a verification skill.” Check the relevant feature map, real user entry points, observable results, side effects and retained evidence. Distinguish app-driving skills from standalone harnesses, tests, inspection and formal verification. An unexercised path isn't proved by a different one.
