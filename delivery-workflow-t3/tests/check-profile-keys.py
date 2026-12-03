#!/usr/bin/env python3
"""Every `verifier.`/`implementer.`/`roles.` key the skills name exists in profiles/default.json."""
import json, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
prof = json.loads((root / 'profiles' / 'default.json').read_text())
key = re.compile(r'`((?:verifier|implementer|roles)\.[A-Za-z0-9_.<>\[\] -]+?)`')
retired = {'verifier.dual_review'}  # named only to say it is ignored
bad = 0

def exists(node, path):
    """Match a dotted path against nested keys; keys may contain dots (model ids)."""
    if not path:
        return True
    if not isinstance(node, dict):
        return False
    m = re.match(r'<[^>]*>', path)
    if m:  # placeholder: any key at this level that satisfies the rest
        rest = path[m.end():].lstrip('.')
        return any(exists(v, rest) for v in node.values())
    return any(exists(v, path[len(k):].lstrip('.')) for k, v in node.items()
               if path == k or path.startswith(k + '.'))

for f in sorted((root / 'skills').rglob('*.md')):
    for n, line in enumerate(f.read_text().splitlines(), 1):
        for k in key.findall(line):
            if k not in retired and not exists(prof, k.replace('[', '.').replace(']', '')):
                print(f'{f.relative_to(root)}:{n}: unknown profile key {k}'); bad += 1
print('profile keys ok' if not bad else f'{bad} unknown profile keys')
sys.exit(1 if bad else 0)
