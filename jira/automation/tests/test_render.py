"""Exercise the generated comparisons against local snapshots, not a Jira runtime."""

import copy
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from render import render


def replace(data, path, value):
    *parts, key = path.split('.')
    for part in parts:
        data = data[part]
    data[key] = value


def evaluate(rule, snapshot, refreshed=None):
    """Model only the smart values and Java Pattern subset used in this template."""
    def lookup(match):
        field = match[1]
        if field == 'pullRequest.url.substringAfterLast("/")':
            return snapshot['pullRequest']['url'].rsplit('/', 1)[1]
        if field == 'issue.labels.asJsonStringArray':
            return json.dumps(snapshot['issue']['labels'])
        value = snapshot
        for part in field.split('.'):
            value = (value or {}).get(part)
        if value is None:
            return ''
        return value if isinstance(value, str) else json.dumps(value)

    def expand(value):
        return re.sub(r'\{\{(.*?)\}\}', lookup, value)

    for part in rule['components']:
        value = part['value']
        if part['type'] == 'jira.comparator.condition':
            left, right = expand(value['first']), expand(value['second'])
            if value['operator'] == 'REGEX_MATCHES':
                assert right.startswith(r'(?-i)\A') and right.endswith(r'\z')
                if not re.fullmatch(right[7:-2], left):
                    return None
            elif value['operator'] != 'EQUALS':
                raise AssertionError(value)
            elif left != right:
                return None
        elif part['type'] == 'jira.issue.outgoing.webhook':
            assert expand(value['url']) == 'https://api.github.com/repos/example/app/pulls/123'
        elif part['type'] == 'jira.issue.refresh.issue':
            if refreshed is not None:
                snapshot = {**snapshot, 'issue': refreshed}
        elif part['type'] == 'jira.issue.transition':
            return value['destinationStatus']['value']
        else:
            raise AssertionError(part)
    raise AssertionError('missing transition')


class RenderTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads((ROOT / 'config.example.json').read_text())
        self.spec = json.loads((ROOT / 'tests/fixtures/spec.json').read_text())
        bundle, skipped = render(self.config)
        self.assertTrue(bundle['cloud'])
        self.assertEqual(skipped, [])
        self.rules = bundle['rules']
        self.impl = copy.deepcopy(self.spec)
        issue = self.impl['issue']
        issue['properties']['drjrMerge']['kind'] = 'implementation'
        issue['status'] = {'id': '10104', 'statusCategory': {'key': 'indeterminate'}}
        issue['labels'].append('drjr-skills:epic-review-ready')
        self.impl['pullRequest']['sourceBranch'] = 'OPS-12/implementation'
        self.impl['webResponse']['body']['head']['ref'] = 'OPS-12/implementation'
        self.task = copy.deepcopy(self.impl)
        self.task['issue']['issueType']['id'] = '10002'
        self.task['issue']['status']['id'] = '10204'
        self.task['issue']['labels'] = ['drjr-skills:task']

    def moves(self, event, refreshed=None):
        return list(filter(None, [evaluate(rule, event, refreshed) for rule in self.rules]))

    def test_import_shape_and_only_expected_actions(self):
        self.assertNotIn('@@', json.dumps(self.rules))
        self.assertNotIn('authorization', json.dumps(self.rules).lower())
        ids = set()
        for rule in self.rules:
            self.assertEqual(rule['state'], 'DISABLED')
            self.assertFalse(rule['canOtherRuleTrigger'])
            self.assertEqual(rule['projects'][0]['projectId'], '10042')
            self.assertEqual(rule['trigger']['type'], 'devops.pr.event.trigger:merged')
            self.assertLessEqual(len(rule['components']) + 1, 65)
            for step in [rule['trigger'], *rule['components']]:
                self.assertNotIn(step['id'], ids)
                ids.add(step['id'])
                self.assertEqual(step['children'], [])
            actions = [s for s in rule['components'] if s['component'] == 'ACTION']
            self.assertEqual([s['type'] for s in actions], ['jira.issue.outgoing.webhook',
                              'jira.issue.refresh.issue', 'jira.issue.transition'])
            request = actions[0]['value']
            self.assertTrue(request['responseEnabled'])
            self.assertFalse(request['continueOnErrorEnabled'] or request['sendIssue'])
            self.assertEqual(request['method'], 'GET')
            self.assertEqual(actions[-1]['value']['destinationStatus']['type'], 'ID')

    def test_three_routes_and_replays(self):
        for event, target in [(self.spec, '10102'), (self.impl, '10105'), (self.task, '10205')]:
            self.assertEqual(self.moves(event), [target])
            event['issue']['status']['id'] = target
            self.assertEqual(self.moves(event), [])

    def test_wrong_link_or_unverified_merge(self):
        for path, value in [('issue.key', 'OPS-1'), ('issue.project.id', '88'),
                            ('issue.project.key', 'OTHER'), ('issue.issueType.id', '10002'),
                            ('pullRequest.sourceBranch', 'OPS-12/implementation-amend-1'),
                            ('pullRequest.destinationBranch', 'release/Next'),
                            ('pullRequest.url', 'https://github.com/example/app/pull/123?x'),
                            ('pullRequest.url', 'https://github.com/other/app/pull/123'),
                            ('issue.properties.drjrMerge.url', 'https://github.com/example/app/pull/12'),
                            ('webResponse.status', 403), ('webResponse.body.merged', False),
                            ('webResponse.body.draft', True), ('webResponse.body.html_url', None),
                            ('webResponse.body.head.repo.full_name', 'fork/app'),
                            ('webResponse.body.base.repo.full_name', 'example/new'),
                            ('webResponse.body.base.ref', 'main'), ('webResponse.body.head.ref', 'other'),
                            ('webResponse.body.head.sha', 'b' * 40), ('webResponse.body.head.sha', None)]:
            with self.subTest(path=path, value=value):
                event = copy.deepcopy(self.spec)
                replace(event, path, value)
                self.assertEqual(self.moves(event), [])

    def test_refetch_invalidates_stale_decisions(self):
        for original in [self.spec, self.impl, self.task]:
            for path, value in [('status.id', '10101'), ('status.id', '10103'), ('status.id', '10105'),
                                ('issueType.id', '42'), ('project.id', '33'), ('key', 'OPS-123'),
                                ('resolution', {'id': '1'}), ('labels', []), ('properties', {}),
                                ('properties.drjrMerge', {'kind': 'disabled'}),
                                ('properties.drjrMerge.head', 'f' * 40), ('properties.drjrMerge.head', '.*'),
                                ('properties.drjrMerge.url', 'https://github.com/example/app/pull/124')]:
                with self.subTest(path=path, value=value):
                    fresh = copy.deepcopy(original['issue'])
                    replace(fresh, path, value)
                    self.assertEqual(self.moves(original, fresh), [])
            fresh = copy.deepcopy(original['issue'])
            fresh['labels'].append('drjr-skills:epic-started')
            self.assertEqual(self.moves(original, fresh), [])
        self.spec['issue']['labels'].append('drjr-skills:epic-review-ready')
        self.impl['issue']['labels'].remove('drjr-skills:epic-review-ready')
        self.task['issue']['labels'].append('drjr-skills:epic')
        for event in (self.spec, self.impl, self.task):
            self.assertEqual(self.moves(event), [])

    def test_shared_mappings_and_epic_only(self):
        del self.config['types']['Task']
        ids = self.config['types']['Epic']['statuses']
        for state in ('blocked', 'ready', 'implementing', 'in-review', 'done'):
            with self.subTest(state=state):
                old = ids[state]
                ids[state] = ids['needs-planning']
                if state in ('in-review', 'done'):
                    with self.assertRaisesRegex(ValueError, 'no safe rules'):
                        render(self.config)
                else:
                    bundle, skipped = render(self.config)
                    self.assertEqual(len(skipped), 1)
                    self.assertEqual(len(bundle['rules']), 1)
                    self.assertEqual(evaluate(bundle['rules'][0], self.impl), '10105')
                ids[state] = old
        ids['ready'] = ids['blocked'] = ids['needs-planning']
        ids['implementing'] = ids['in-review']
        with self.assertRaisesRegex(ValueError, 'no-op'):
            render(self.config)

    def test_malformed_inputs(self):
        for path, value in [('projectKey', 'OPS.*'), ('projectId', 42), ('types.Task.id', '10001'),
                            ('types.Epic.statuses.done', 'disabled'), ('types.Task.statuses', {}),
                            ('approvalBranch', 'OPS-34/implementation'), ('specBranch', 'no-key'),
                            ('specBranch', '<EPIC_ID>/implementation-amend-3'),
                            ('implementationBranch', '<EPIC_ID>/{{issue.key}}'),
                            ('approvalBranch', 'release/../prod'), ('repository', 'https://github.com/a/b'),
                            ('repository', 'a/..'), ('repository', 'example/app?secret')]:
            with self.subTest(path=path, value=value), self.assertRaises(ValueError):
                config = copy.deepcopy(self.config)
                replace(config, path, value)
                render(config)

    def test_cli_rejects_duplicate_keys_and_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            config, output = Path(tmp) / 'config.json', Path(tmp) / 'output.json'
            command = [sys.executable, ROOT / 'scripts/render.py', '--config', config, '--output', output]
            config.write_text('{"projectId":"99",' + json.dumps(self.config)[1:])
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)
            self.assertFalse(output.exists())
            config.write_text(json.dumps(self.config))
            subprocess.run(command, capture_output=True, check=True)
            self.assertEqual(json.loads(output.read_text())['rules'], self.rules)
            output.write_text('keep')
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)
            self.assertEqual(output.read_text(), 'keep')


if __name__ == '__main__':
    unittest.main()
