# Jira Cloud Automation: verified PR merges

Optional **Jira-native** rules. No GitHub Actions, listener, scheduled poll or agent session is needed for the merge. These rules do not create issues, approve or merge PRs, start engineering, clear blockers, edit labels or set Resolution.

- **Epic spec:** only `needs-planning` → `ready`, and only if this exact proposal was eligible apart from merge. Never move an already started, blocked, review-ready or completed Epic back to Ready.
- **Epic implementation:** only `in-review` → `done` for the verified handoff. Require the review-ready label and no started label.
- **Optional Task implementation:** only `in-review` → `done`. Use the Task's own key, type, statuses and label. There is no Task spec rule. Leave Task out unless a separate implementer follows this contract; `plan-task` doesn't arm PRs.

**Default to manual handoff.** Do not enable a rule if you can't verify identity, read the merged revision, protect the transition or keep the handoff current. The renderer and tests run offline. These exports have **not** been imported into a live Jira tenant.

## Before installing

1. Connect **GitHub for Jira** to the correct Jira Cloud site and GitHub.com repository with the required organization approvals. Verify the Development panel links a PR to the intended work item. Use the canonical key in the source branch and PR title. Jira may trigger for several linked issues; the rules check each current issue separately, not a title substring, parent or first search result.
2. Verify the site, software project key and ID, issue type IDs, six status IDs per type and exact GitHub names. Use [the project setup](../README.md), not transition IDs or board column names. Expect `new` for planning/ready, `indeterminate` for implementation/review and `done` for completion. Blocked must be nonterminal. Confirm the configured approval branch exists and both work branch patterns are distinct, valid and unambiguous. Never reuse an amendment branch.
3. Verify the automation actor has visibility, including issue properties and issue security, and permission for **one direct transition** from the intended source to the destination. Restrict the actor's workflow paths so it **cannot** make this move from another source or repeat it as a self-transition. An unrestricted global transition, including one from the [reference workflow](../workflows/README.md), is not a source guard. Use workflow conditions/validators or a restricted workflow and actor; otherwise leave the affected rule off. Verify any required fields and side effects. For Done, configure and test a workflow post-function or equivalent workflow rule that sets the **successful delivery Resolution** (not cancellation); clear Resolution on reopening. Don't enable Done moves if this cannot be guaranteed.
4. Approve outbound HTTPS to `api.github.com` and restrict who can edit rules and see their audit data. The rule uses its own GitHub read, **not** the connector's credentials. For private repositories plan a narrowly scoped, read-only GitHub credential (Pull requests: Read on this repo) managed only in Jira. Do not give the renderer credentials.

### Opt-in handoff

A branch name alone never authorizes a move. The [publishing contract](../../skills/_shared/jira-merge.md) requires separately authorized Jira issue-property access. One `drjrMerge` JSON object per issue identifies **one** approved, still-open PR revision across repositories. Example value (not a string and not wrapped in a `drjrMerge` field):

```json
{"kind":"spec","url":"https://github.com/example/app/pull/123","head":"0123456789abcdef0123456789abcdef01234567"}
```

Use `implementation` for a reviewed implementation. `head` is the full lowercase 40-hex PR head SHA, not a merge/squash commit. Disable with exactly `{"kind":"disabled"}`. Never arm an amendment or already merged PR. The authorized writer must validate the complete object, read it back and disarm **before** supersession, revision, a blocker, start/takeover, return to draft, discard or manual rollback/reopen. This applies to human changes too. The rule only reads the three fields; it doesn't write or consume the property. After success, the source status no longer matches. Retire the old claim before restoring any prior state. Don't overwrite another claim.

Issue properties are neither secrets nor a permission boundary. Users/apps able to change them or lifecycle labels must be trusted. No rule can discover every dependency, local worktree, manual decision or newer proposal. If untrusted parties can arm a claim, or manual changes can leave it stale, use manual reconciliation instead.

## Render a local import

From this distribution's root, with Python 3 standard library only, use **new** output paths outside version control:

```sh
python3 jira/export_config.py /path/to/consumer/docs/agents/drjr.md --output project.json
# Review project.json before continuing.
python3 jira/automation/scripts/render.py --config project.json --output rules.json
```

Alternatively copy [config.example.json](config.example.json) and replace every example value. Omit `types.Task` for Epic only (the exporter's default; `--include-task` opts in). Supply positive decimal IDs as strings. Use literal `owner/repo` and approval branch, and exactly one literal `<EPIC_ID>` per work pattern. The renderer accepts a conservative subset of Git ref names: ASCII letters, digits, `_`, `.`, `+`, `-` and `/` after substitution. Confirm the actual refs and GitHub repository casing separately. No credentials, site URLs or extra configuration fields are accepted.

The renderer expands [merged.json](templates/merged.json) into a Cloud `rules` array, one disabled rule per safe route. It reports skipped self-transitions and any route whose source or destination is shared with another phase. For example, a three-status board sharing To Do across planning/blocked/ready and In Progress across implementation/review gets **no** automated moves. Missing mappings, invalid configuration or no safe route fail without creating an import; follow up manually. Never arm a skipped route. Never import the input, template or example directly.

## Import and configure (global Jira administrator)

1. In a **sandbox first**, render against that sandbox's own IDs and repository. In **Jira settings → System → Automation flows** (Global automation), select **… → Import flows/rules** and upload `rules.json`. Select only the intended rules and **only this project** for each. Leave owner import unchecked, choose a responsible owner and check the actor. Import creates disabled copies, not updates. Check for existing rules, workflow triggers and other apps that might also transition the issue; never enable duplicates.
2. Keep each rule **disabled** while comparing the trigger, scope, actor, conditions, request and final destination against the editor checklist below. Reselect the site's actor and exact destination if necessary. The template uses the Automation for Jira actor and project metadata; site-specific scope, identities, policies, validators and workflow behavior must be confirmed in the editor. Do not change a missing component into an unconditional action.
3. In **Send web request**, verify the literal GitHub API host and repository. For a private repo add an `Authorization` header with the approved Bearer credential **in the editor**, mark it **Hidden** before saving and restrict rule edit access. Never paste credentials into config, a template, logs or a shared export. Recheck hidden values after imports, copies and rotation. If the site cannot keep these confidential, don't use this integration.
4. Test as described below before enabling production rules. Only after installation, testing and confirmation of property access should the consuming repository record **Merge handoff: enabled** for supported routes. Disable affected rules and reconcile pending PRs **before** changing mappings, workflow, actor, repository or branches. Regenerate and replace, don't stack copies.

## Manual editor alternative (project administrator)

If permitted, use **Project/Space settings → Automation → Create rule/flow** in the single project. If imports aren't supported or a component doesn't round-trip, use the rendered JSON as an editor worksheet. Create a separate rule for each emitted route. Keep it off until verified; if the editor requires activation to save, build in an isolated sandbox first. Don't enable other-rule triggering.

1. Select **Pull request merged** (not created, closed, or incoming webhook). Add the rendered `components` **in order**, on the main path, all conditions required. For each `jira.comparator.condition` use **{{smart values}} condition** / Advanced compare. Copy the decoded `first` and `second` strings and select **equals** for `EQUALS` or **matches regular expression** for `REGEX_MATCHES`. JSON `\\` decodes to one backslash; `\A` and `\z` anchor the entire case-sensitive value. Don't use contains. These checks require the canonical GitHub PR URL, exact approval branch, project ID/key, canonical issue key, type ID, unresolved source status/category, exact type and lifecycle labels, source derived from `{{issue.key}}`, property kind, URL and SHA format. Task rejects Epic labels; spec rejects started and review-ready.
2. **Send web request**: copy the decoded URL, e.g. `https://api.github.com/repos/example/app/pulls/{{pullRequest.url.substringAfterLast("/")}}`. Only the PR number varies, after the anchored URL check. GET, empty body, no issue data, `Accept: application/vnd.github+json`, **wait for response** on, **continue on error** off. Configure private access as above. Require HTTP 200, merged and non-draft, matching `html_url`, same head and base repository, exact refs and `head.sha` matching the property. Missing fields, forks, retargeting, amendments, stale commits or HTTP errors must stop the rule.
3. **Re-fetch work item data** and repeat the rendered issue, branch, labels, property and SHA checks. Keep the request and re-check in the same path; verify `webResponse` survives re-fetch and that the property is actually refreshed. Finish with exactly one **Transition work item** to the rendered destination **status ID**. Don't create branches, fallback moves, field edits, comments or retries. Recheck source restrictions and the Resolution behavior above. If any check isn't supported, leave the rule off.

## Safe verification and recovery

Run `python3 -B -m unittest discover -s jira/automation/tests` from the distribution root. Fixtures exercise the rendered comparisons, not Jira's live smart-value engine, import compatibility or permissions.

In a disposable sandbox with synthetic issues and a test repository, start with a **Log action instead of Transition** recording only the matched key and route. Enable just that test rule. Inspect the audit log and Development links, not sensitive response bodies. Verify an authorized, armed merge matches only once and only the correct key. Test a second linked issue, blocked/started/review/done spec, wrong project/type, missing label, fork, wrong base, amendment, disabled or stale property, changed head, closed-unmerged PR, denied API access and status/property changes during the request. Expect **no** final action. Then test the real transition on isolated items, verifying destination, successful Resolution for Done, no self-transition on duplicate delivery and no movement after a change of source. Remove test rules before rollout.

Jira/GitHub delivery, reads, site quotas, GitHub rate limits and workflow writes aren't atomic. Re-fetch narrows but cannot eliminate races, especially property or label edits after the last read. If strict exclusion is required, enforce it at transition time or remain manual. On missed events, stale data or uncertain outcomes, disable the rule if necessary, inspect the audit log and re-read the issue, property, PR, head and actual Resolution. Never rearm after merge or replay blindly. A human verifies eligibility and chooses the safe outcome; leave active or blocked work in place. Disabling a rule doesn't undo earlier transitions.

References: [Atlassian import/export](https://support.atlassian.com/cloud-automation/docs/import-and-export-jira-automation-rules/), [native PR merge example](https://www.atlassian.com/software/jira/automation-template-library/rules#/rule/1381501), [development smart values](https://support.atlassian.com/cloud-automation/docs/jira-smart-values-development/), [issue properties](https://support.atlassian.com/cloud-automation/docs/jira-smart-values-issues/), [GitHub Get a pull request](https://docs.github.com/en/rest/pulls/pulls#get-a-pull-request). Jira's exported component format can change; the template is not a versioned public import API.
