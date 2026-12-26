import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from export_config import extract


HERE = Path(__file__).resolve().parent
EXAMPLE = json.loads((HERE / 'automation/config.example.json').read_text())
WORKFLOW = json.loads((HERE / 'workflows/reference.json').read_text())
CATEGORIES = {'TODO': 'new', 'IN_PROGRESS': 'indeterminate', 'DONE': 'done'}


def example():
    lines = ['# Project', 'Jira project: OPS (site https://example.atlassian.net, project ID 10042)',
             '## External Systems', '- **Jira:** secret-not-for-export', '## Jira Statuses']
    for name, mapping in EXAMPLE['types'].items():
        lines.append(f"### {name} (type ID {mapping['id']})")
        for state in WORKFLOW['states']:
            sid = mapping['statuses'][state['key']]
            lines.append(f"- {state['key']}: {state['name']} (status ID {sid}, "
                         f"category {CATEGORIES[state['statusCategory']]})")
    lines += ['## Jira Automation', '- **Repository:** example/app', '- **Merge handoff:** disabled',
              '## Epic Specs', '- **Branch:** `<EPIC_ID>/epic-spec-proposal`', '## Pull Requests',
              '- **Approval branch:** `release/next`', '- **Epic implementation branch:** `<EPIC_ID>/implementation`',
              '## Research Sources', '### Other source', '- **Repository:** unrelated/repo']
    return '\n'.join(lines)


class ConfigTests(unittest.TestCase):
    def test_contract(self):
        self.assertEqual(extract(example(), True), EXAMPLE)
        self.assertEqual(list(extract(example())['types']), ['Epic'])
        self.assertNotIn('secret-not-for-export', json.dumps(extract(example())))

    def test_shared_status_preserved_for_renderer(self):
        shared = example().replace('Not Ready (status ID 10101', 'Human Needed (status ID 10100')
        self.assertEqual(extract(shared)['types']['Epic']['statuses']['blocked'], '10100')

    def test_ambiguous_or_unusable(self):
        for before, after in [('ID 10101', 'ID 10100'), ('- blocked:', '- ready:'),
                              ('- ready: Ready', '- ready: disabled\nReady'),
                              ('### Epic', '### Epic (type ID 7)\n### Epic'),
                              ('## Jira Automation', '## Jira Automation\n## Jira Automation'),
                              ('category new', 'category done'), ('ID 10002', 'ID 10001'),
                              ('example/app', 'https://user@example.org/example/app')]:
            with self.subTest(before=before), self.assertRaises(ValueError):
                extract(example().replace(before, after), True)

    def test_round_trip_to_import_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            source, config, rules = [Path(tmp) / f for f in ('example.md', 'config.json', 'rules.json')]
            source.write_text(example())
            export = [sys.executable, HERE / 'export_config.py', source, '--output', config, '--include-task']
            subprocess.run(export, check=True, capture_output=True)
            self.assertNotEqual(subprocess.run(export, capture_output=True).returncode, 0)
            subprocess.run([sys.executable, HERE / 'automation/scripts/render.py', '--config', config,
                            '--output', rules], check=True, capture_output=True)
            self.assertTrue(json.loads(rules.read_text())['rules'])
            self.assertNotIn('secret-not-for-export', rules.read_text())
            self.assertEqual(source.read_text(), example())


if __name__ == '__main__':
    unittest.main()
