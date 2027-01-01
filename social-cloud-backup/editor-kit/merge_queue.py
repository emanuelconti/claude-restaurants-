#!/usr/bin/env python3
"""Two sessions put films in the queue at the same time: queue.json is merged item by item, never line by line (1 January 2027: a text conflict stopped a push).

    python3 editor-kit/merge_queue.py        in the middle of a merge that stopped on queue.json: writes the merged queue and adds it. publish.sh calls it by itself

What each side changed, added or took away since their common start is kept. If both touched the same item differently it stops and names it: somebody has to look.
"""
import json
import subprocess
import sys

NAME = 'social-cloud-backup/queue.json'


def items(queue):
    return queue if isinstance(queue, list) else queue['items']


def merged(base, ours, theirs):
    """(the queue, the ids both sides changed in two different ways)."""
    b, o, t = ({i['id']: i for i in items(q)} for q in (base, ours, theirs))
    mine = {i for i in o if o[i] != b.get(i)} | {i for i in b if i not in o}
    other = {i for i in t if t[i] != b.get(i)} | {i for i in b if i not in t}
    clash = sorted(i for i in mine & other if o.get(i) != t.get(i))
    out = [o[i['id']] if i['id'] in mine and i['id'] in o else i for i in items(theirs) if i['id'] not in mine or i['id'] in o]
    order, there = [i['id'] for i in items(ours)], {i['id'] for i in out}
    for n, one in enumerate(items(ours)):                                   # what is new on our side goes after the item it follows in our own list
        if one['id'] in mine and one['id'] not in there:
            before = next((x for x in reversed(order[:n]) if x in there), None)
            at = next((k for k, i in enumerate(out) if i['id'] == before), -1) + 1
            out.insert(at, one)
            there.add(one['id'])
    return (out if isinstance(theirs, list) else dict(theirs, items=out)), clash


def main():
    def git(*a):
        return subprocess.run(['git', *a], capture_output=True, text=True, check=True).stdout
    root = git('rev-parse', '--show-toplevel').strip()
    start = git('-C', root, 'merge-base', 'HEAD', 'MERGE_HEAD').strip()
    texts = [git('-C', root, 'show', f'{ref}:{NAME}') for ref in (start, 'HEAD', 'MERGE_HEAD')]
    queue, clash = merged(*map(json.loads, texts))
    if clash:
        sys.exit(f'queue.json: both sides changed {", ".join(clash)}: look at them, then merge by hand')
    indent = next((len(line) - len(line.lstrip(' ')) for line in texts[2].split('\n')[1:2]), 0) or None
    with open(f'{root}/{NAME}', 'w') as f:
        f.write(json.dumps(queue, ensure_ascii=False, indent=indent) + '\n' * texts[2].endswith('\n'))
    git('-C', root, 'add', '--sparse', NAME)
    print(f'queue.json: {len(items(queue))} items, both sides kept')


if __name__ == '__main__':
    main()
