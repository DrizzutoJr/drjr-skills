#!/usr/bin/env python3
"""Extract only the confirmed rule inputs from a consuming repository's drjr.md."""

import argparse
import json
from pathlib import Path
import re
import sys


CATEGORIES = {
    'needs-planning': {'new'}, 'blocked': {'new', 'indeterminate'}, 'ready': {'new'},
    'implementing': {'indeterminate'}, 'in-review': {'indeterminate'}, 'done': {'done'},
}


def sections(text, level):
    """Split the documented ATX layout, rejecting ambiguous duplicate headings."""
    result = {}
    active = None
    for line in text.splitlines():
        if line.startswith('#' * level + ' '):
            active = line[level + 1:].strip()
            if active in result:
                raise ValueError('duplicate heading; check the configuration')
            result[active] = []
        elif active and line.strip():
            result[active].append(line.strip())
    return {name: '\n'.join(lines) for name, lines in result.items()}


def setting(section, key, *, code=True):
    prefix = f'- **{key}:** '
    matches = [line[len(prefix):] for line in section.splitlines() if line.startswith(prefix)]
    if len(matches) != 1 or not matches[0]:
        raise ValueError(f'expected one {key} setting')
    value = matches[0]
    if not code:
        return value
    if not re.fullmatch(r'`[^`]+`', value):
        raise ValueError(f'expected backticks around {key}')
    return value[1:-1]


def type_mapping(groups, name):
    candidates = [(m[1], text) for title, text in groups.items()
                  if (m := re.fullmatch(name + r' \(type ID ([1-9][0-9]*)\)', title))]
    if len(candidates) != 1:
        raise ValueError(f'expected one {name} mapping with a type ID')
    type_id, text = candidates[0]
    statuses, metadata = {}, {}
    for line in text.splitlines():
        match = re.fullmatch(r'- ([a-z-]+): (.+) \(status ID ([1-9][0-9]*), category ([a-z]+)\)', line)
        if not match:
            raise ValueError(f'incomplete, disabled or invalid {name} status; manual handoff required')
        state, label, sid, category = match.groups()
        if state in statuses or category not in CATEGORIES.get(state, ()):
            raise ValueError(f'duplicate, unknown or unsafe state in {name}')
        if metadata.setdefault(sid, (label, category)) != (label, category):
            raise ValueError(f'inconsistent metadata for a shared status in {name}')
        statuses[state] = sid
    if statuses.keys() != CATEGORIES.keys():
        raise ValueError(f'incomplete {name} mapping')
    return {'id': type_id, 'statuses': statuses}


def extract(text, include_task=False):
    project = sections(text, 1)['Project']
    matches = re.findall(r'^Jira project: ([A-Z][A-Z0-9_]*) \(site https://[^\s()]+, project ID ([1-9][0-9]*)\)$',
                         project.split('\n## ', 1)[0], re.MULTILINE)
    if len(matches) != 1:
        raise ValueError('expected one verified Jira Cloud project identity')
    key, pid = matches[0]
    config = sections(project, 2)
    groups = sections(config['Jira Statuses'], 3)
    types = {'Epic': type_mapping(groups, 'Epic')}
    if include_task:
        types['Task'] = type_mapping(groups, 'Task')
        if types['Task']['id'] == types['Epic']['id']:
            raise ValueError('Epic and Task must have distinct IDs')
    repository = setting(config['Jira Automation'], 'Repository', code=False)
    if not re.fullmatch(r'[A-Za-z0-9-]+/[A-Za-z0-9._-]+', repository):
        raise ValueError('expected a GitHub owner/repo, not a URL or access instructions')
    return {
        'projectKey': key, 'projectId': pid,
        'repository': repository,
        'approvalBranch': setting(config['Pull Requests'], 'Approval branch'),
        'specBranch': setting(config['Epic Specs'], 'Branch'),
        'implementationBranch': setting(config['Pull Requests'], 'Epic implementation branch'),
        'types': types,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('drjr', type=Path)
    parser.add_argument('--include-task', action='store_true',
                        help='also generate for a Task implementer using the same branch pattern and handoff')
    parser.add_argument('--output', required=True, type=Path, help='new local JSON file')
    args = parser.parse_args()
    try:
        data = extract(args.drjr.read_text(encoding='utf-8'), args.include_task)
        with args.output.open('x', encoding='utf-8') as out:
            json.dump(data, out, indent=2)
            out.write('\n')
    except (ValueError, OSError, KeyError) as exc:
        parser.error(str(exc))
    print('Review the extracted IDs, repository and branches before rendering. Nothing installed.', file=sys.stderr)


if __name__ == '__main__':
    main()
