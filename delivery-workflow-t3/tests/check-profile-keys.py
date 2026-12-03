#!/usr/bin/env python3
"""Every `verifier.`/`implementer.`/`roles.` key the skills name exists in profiles/default.json.

Brace shorthand is expanded: `implementer.{strong,routine}` checks both keys.
`--self-test` confirms that known typos (plain and inside braces) are reported.
"""
import json, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
prof = json.loads((root / 'profiles' / 'default.json').read_text())
key = re.compile(r'`((?:verifier|implementer|roles)\.[A-Za-z0-9_.<>\[\]{}, -]+?)`')
retired = {'verifier.dual_review'}  # named only to say it is ignored


def expand(k):
    """Expand the first {a,b} group recursively: a.{x,y}.z -> a.x.z, a.y.z."""
    m = re.search(r'\{([^{}]*)\}', k)
    if not m:
        return [k]
    return [e for alt in m.group(1).split(',')
            for e in expand(k[:m.start()] + alt.strip() + k[m.end():])]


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


def unknown(text):
    """Yield (line number, key) for each named key absent from the profile."""
    for n, line in enumerate(text.splitlines(), 1):
        for k in key.findall(line):
            for e in expand(k):
                if e not in retired and not exists(prof, e.replace('[', '.').replace(']', '')):
                    yield n, e


if '--self-test' in sys.argv:
    good = '`implementer.{strong,routine,basic,fallback}` `verifier.by_author.<author>.{ordinary,high_impact}`'
    typo = '`verifier.by_autor.anthropic.ordinary` `implementer.{strong,rutine}`'
    got = [k for _, k in unknown(typo)]
    ok = not list(unknown(good)) and got == ['verifier.by_autor.anthropic.ordinary', 'implementer.rutine']
    print('self-test ok' if ok else f'self-test FAILED: good={list(unknown(good))} typo={got}')
    sys.exit(0 if ok else 1)

bad = 0
for f in sorted((root / 'skills').rglob('*.md')):
    for n, k in unknown(f.read_text()):
        print(f'{f.relative_to(root)}:{n}: unknown profile key {k}'); bad += 1
print('profile keys ok' if not bad else f'{bad} unknown profile keys')
sys.exit(1 if bad else 0)
