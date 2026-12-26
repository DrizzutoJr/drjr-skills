# Jira lifecycle for drjr-skills

Use either integration independently, or neither. **Setup does not install anything in Jira.** It reads the two workflows and proposes local [status mappings](../skills/_shared/configuration.md#jira-statuses). Keep the existing workflow unless an administrator chooses to provision a different one.

## 1. Choose a board

- **Existing:** Confirm the destination for each logical state, separately for Epic and Task. Several states may share a destination. On a three-column board intake, blocked and ready can share To Do; implementing and review can share In Progress. No self-transition is needed. The skills check actual eligibility; a board with shared states is not by itself a queue of ready issues.
- **Reference:** [Install the six-state workflow](workflows/README.md) with a separate admin command or follow the manual instructions. Dry-run first. Review activation, Resolution and migration separately. After activation rerun setup to get the real per-type status IDs. Never copy another site's IDs.

Jira's initial status controls manual creation. The reference starts in **Human Needed**. After an approved issue publication the planner checks the actual initial status and takes a direct permitted transition if needed. No intermediate test issue or workflow change is necessary.

## 2. Follow work through the skills

1. **Human Needed** (`needs-planning`): a human should invoke `plan-task` or `plan-epic`. An Epic still needs `create-epic-spec` and team approval. Pending spec review is not implementation Review.
2. **Not Ready** (`blocked`): a complete plan or proposal has a concrete start dependency. Record what is missing and how to verify it. A human can resolve it manually or ask `plan-task` or `create-epic-spec` to reassess with evidence. Don't promote if another blocker remains.
3. **Ready** (`ready`): a fresh agent could begin normally. A Task has an actionable plan; an Epic has an approved spec on the configured approval branch. A human can still explicitly authorize early Epic implementation from a verified open proposal. This skips approval only, not prerequisites.
4. **In Progress** (`implementing`): implementation owns the work, including validation, automated review, verification and human waits. Keep it here during amendments. Only release it for review or on [explicit discard](../skills/_shared/jira-status.md#discard-an-implementation): cancel → Done with cancellation resolution, retry → Ready, new prerequisite → Not Ready, redesign → Human Needed.
5. **Review** (`in-review`): implementation PR verified and handed to humans. A draft doesn't count.
6. **Done** (`done`): confirmed delivery, or explicit cancellation with a distinct resolution. Never infer delivery from a closed unmerged PR.

The [runtime contract](../skills/_shared/jira-status.md#apply-one-event) includes routine transitions in existing publication approvals or implementation invocation. Exceptional moves require a separate decision. A mapping isn't authority to write. If a transition can't be confirmed, reconcile it manually; don't replay the underlying publication.

## 3. Optionally automate merges

After a session ends, [Jira Automation](automation/README.md) can promote a current eligible merged proposal to Ready, or a verified merged implementation to Done. It requires a connected GitHub repository, native merge triggers, a matching [issue property](../skills/_shared/jira-merge.md), a GitHub read from the rule and suitable transition permissions. **No GitHub Actions runner is required.** The workflow's global transitions allow human correction but do not provide atomic source guards. Review the automation guide's race and trust limitations before enabling. Use manual follow-up for unsupported cases.

To prepare an import from a consuming repository, first confirm the six status lines in each applicable type, project identity and branch settings in the [documented format](../skills/_shared/configuration.md#project-and-systems). Include the verified `owner/repo` under `## Jira Automation`, with `Merge handoff` disabled. Run from this distribution's root, using new local output paths:

```sh
python3 jira/export_config.py /path/to/consumer/docs/agents/drjr.md --output project.json
# Check the project key and ID, issue types, status IDs, repository and branch patterns.
python3 jira/automation/scripts/render.py --config project.json --output rules.json
```

The exporter and renderer work offline; neither changes Jira, GitHub or the source configuration. The exporter expects the canonical Markdown layout, not arbitrary Markdown. For custom layouts use the [sample input](automation/config.example.json) and verify the extracted subset by hand. Never import a sample or template directly. The generated rules are site-specific: check the site as well as the IDs when importing. Do not commit local exports.

By default only Epic rules are requested. `--include-task` adds Task implementation merges **only** for a Task implementer that uses the same branch pattern (substituting the Task key) and property contract. This distribution contains `plan-task`, not an `implement-task` runner. Task planning and status reassessment work without it.

Have an administrator import, reconcile and test the disabled rules in a sandbox as described in the [installation guide](automation/README.md). For working integrations, confirm the authorized issue-property access method under External Systems and set **Merge handoff** to `enabled`. List exactly which rules are active under **Enabled rules** (e.g. `Epic spec, Epic implementation`). If the Jira reader cannot access issue properties, configure an authorized method separately or stay manual. If a repository, mapping, project, workflow or branch changes, disable affected rules first, reconcile pending handoffs and regenerate rather than stacking duplicate rules. Without an installed rule, verify the current PR, revision and issue after merge and move the issue manually. A spec merge must never send an active implementation back to Ready.

## Offline verification

Run from the distribution root, without credentials:

```sh
python3 -B -m unittest discover -s jira/workflows
python3 -B -m unittest discover -s jira/automation/tests
python3 -B -m unittest discover -s jira
```

The last suite checks that the reference workflow, setup format and rendered automation agree. See the [skill acceptance scenarios](../docs/jira-status-checks.md) for manual checks with simulated service responses. Fixture checks are not proof that a particular Jira tenant can import or enable a rule.
