#!/usr/bin/env python3
"""Render disabled, single-project Jira Cloud Automation rules without network access."""

import argparse
import json
from pathlib import Path
import re
import sys


TEMPLATE = Path(__file__).resolve().parents[1] / 'templates' / 'merged.json'
PHASES = {'needs-planning', 'blocked', 'ready', 'implementing', 'in-review', 'done'}
KEY = '<EPIC_ID>'
NUMBER = '{{pullRequest.url.substringAfterLast("/")}}'


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError('duplicate JSON key')
    return result


def fields(obj, names):
    if not isinstance(obj, dict) or obj.keys() != names:
        raise ValueError(f'expected exactly: {", ".join(sorted(names))}')


def check(value, pattern, name):
    if not isinstance(value, str) or not re.fullmatch(pattern, value):
        raise ValueError(f'invalid {name}')


def validate(config):
    fields(config, {'projectKey', 'projectId', 'repository', 'approvalBranch',
                    'specBranch', 'implementationBranch', 'types'})
    project = config['projectKey']
    check(project, r'[A-Z][A-Z0-9_]*', 'project key')
    check(config['projectId'], r'[1-9][0-9]*', 'project ID')
    check(config['repository'], r'[a-zA-Z0-9]+(?:-[a-zA-Z0-9]+)*/[a-zA-Z0-9_.-]+', 'GitHub owner/repo')
    if config['repository'].split('/')[1] in ('.', '..'):
        raise ValueError('invalid repository name')

    # Deliberately support a strict subset of literal Git refs, not template expressions.
    base, spec, impl = (config[k] for k in ('approvalBranch', 'specBranch', 'implementationBranch'))
    for name, branch in [('approval', base), ('spec', spec), ('implementation', impl)]:
        if not isinstance(branch, str) or branch.count(KEY) != (0 if name == 'approval' else 1):
            raise ValueError(f'expected a literal approval branch and one {KEY} in each work branch')
        ref = branch.replace(KEY, project + '-1')
        check(ref, r'[a-zA-Z0-9_][a-zA-Z0-9_.+/-]*', name + ' branch')
        if ('..' in ref or ref.startswith('refs/') or ref.endswith('.') or ref == 'HEAD'
                or any(not p or p.startswith('.') or p.endswith('.lock') for p in ref.split('/'))):
            raise ValueError(f'invalid {name} branch')
    # Test fixed prefixes as well as keys that could coincide with the approval ref.
    for key in [project + '-1', *re.findall(project + r'-[1-9][0-9]*', base)]:
        refs = [base, spec.replace(KEY, key), impl.replace(KEY, key)]
        for i, ref in enumerate(refs):
            if re.fullmatch(re.escape(refs[2]) + r'-amend-[0-9]+', ref):
                raise ValueError('conflicting amendment pattern')
            for other in refs[:i]:
                if ref == other or ref.startswith(other + '/') or other.startswith(ref + '/'):
                    raise ValueError('conflicting branches')

    types = config['types']
    if not isinstance(types, dict) or 'Epic' not in types or types.keys() - {'Epic', 'Task'}:
        raise ValueError('expected Epic and optionally Task')
    for name, info in types.items():
        fields(info, {'id', 'statuses'})
        check(info['id'], r'[1-9][0-9]*', name + ' type ID')
        fields(info['statuses'], PHASES)
        for phase, sid in info['statuses'].items():
            check(sid, r'[1-9][0-9]*', name + ' ' + phase + ' status ID')
    if len({info['id'] for info in types.values()}) != len(types):
        raise ValueError('Epic and Task must have different type IDs')


def exact(expression):
    # Java Pattern: force case sensitivity even if the comparator ignores case.
    return r'(?-i)\A' + expression + r'\z'


def issue_guards(config, name, kind, source, values):
    info = config['types'][name]
    review = name == 'Epic' and kind == 'implementation'
    labels = ['epic', 'task', 'epic-started', 'epic-review-ready']
    required = {name.lower()}
    if review:
        required.add('epic-review-ready')
    # Search for quoted elements, not substring matches (epic vs epic-started).
    label_checks = ''.join('(?%s.*"drjr-skills:%s")' % ('=' if label in required else '!', label)
                           for label in labels)
    checks = [
        ('issue.project.id', config['projectId']),
        ('issue.project.key', config['projectKey']),
        ('issue.key', config['projectKey'] + '-[1-9][0-9]*'),
        ('issue.issueType.id', info['id']),
        ('issue.status.id', info['statuses'][source]),
        ('issue.status.statusCategory.key', 'new' if kind == 'spec' else 'indeterminate'),
        ('issue.resolution.id', ''),
        ('issue.labels.asJsonStringArray', label_checks + r'\[.*\]'),
        ('pullRequest.sourceBranch', values['sourcePattern']),
        ('issue.properties.drjrMerge.kind', kind),
        ('issue.properties.drjrMerge.url', values['urlPattern']),
        ('issue.properties.drjrMerge.head', '[0-9a-f]{40}'),
    ]
    return [
        {'component': 'CONDITION', 'type': 'jira.comparator.condition',
         'value': {'first': '{{' + field + '}}', 'operator': 'REGEX_MATCHES', 'second': exact(pattern)}}
        for field, pattern in checks
    ]


def make_rule(template, config, name, kind, source, target, index):
    repo = re.escape(config['repository'])
    prefix = r'https://github\.com/' + repo + '/pull/'
    branch = config[kind + 'Branch']
    source_pattern = '{{issue.key}}'.join(map(re.escape, branch.split(KEY)))
    values = {
        'projectKey': config['projectKey'], 'projectId': config['projectId'],
        'repository': config['repository'], 'issueType': name, 'kind': kind,
        'from': source, 'to': target, 'destinationId': config['types'][name]['statuses'][target],
        'sourcePattern': source_pattern, 'sourceRegex': exact(source_pattern),
        'baseRegex': exact(re.escape(config['approvalBranch'])), 'repoRegex': exact(repo),
        'prRegex': exact(prefix + '[1-9][0-9]*'), 'urlPattern': prefix + NUMBER,
        'urlRegex': exact(prefix + NUMBER),
    }
    guards = issue_guards(config, name, kind, source, values)

    def expand(obj):
        if isinstance(obj, dict):
            return {k: expand(v) for k, v in obj.items()}
        if isinstance(obj, list):
            return [expand(v) for v in obj]
        if isinstance(obj, str):
            return re.sub(r'@@(\w+)@@', lambda m: values[m[1]], obj)
        return obj

    steps = []
    for step in template['components']:
        steps.extend(guards if step == '@@issueGuards@@' else [step])
    rule = expand({**template, 'components': steps})
    rule['id'] = index
    for i, part in enumerate([rule['trigger'], *rule['components']]):
        part.update(id=str(1000 * index + i), parentId=None, conditionParentId=None,
                    conditions=[], children=[], connectionId=None)
        part.setdefault('schemaVersion', 1)
    return rule


def render(config):
    validate(config)
    bundle = json.loads(TEMPLATE.read_text(encoding='utf-8'))
    template, = bundle['rules']
    rules, skipped = [], []
    for name, info in config['types'].items():
        ids = info['statuses']
        for kind, source, target in [('spec', 'needs-planning', 'ready'),
                                     ('implementation', 'in-review', 'done')]:
            if kind == 'spec' and name != 'Epic':
                continue
            if ids[source] == ids[target]:
                skipped.append(f'{name} {kind}: same status (no-op)')
            elif any(list(ids.values()).count(ids[p]) != 1 for p in (source, target)):
                skipped.append(f'{name} {kind}: ambiguous shared source or destination')
            else:
                rules.append(make_rule(template, config, name, kind, source, target, len(rules) + 1))
    if not rules:
        raise ValueError('no safe rules; manual handoff required: ' + '; '.join(skipped))
    bundle['rules'] = rules
    return bundle, skipped


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path, help='new import file (never overwritten)')
    args = parser.parse_args()
    try:
        config = json.loads(args.config.read_text(encoding='utf-8'), object_pairs_hook=unique_object)
        bundle, skipped = render(config)
        with args.output.open('x', encoding='utf-8') as out:
            json.dump(bundle, out, indent=2)
            out.write('\n')
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    for reason in skipped:
        print('Skipped:', reason, file=sys.stderr)
    print(f"Rendered {len(bundle['rules'])} disabled rule(s). Nothing installed.", file=sys.stderr)


if __name__ == '__main__':
    main()
