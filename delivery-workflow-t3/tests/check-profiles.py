#!/usr/bin/env python3
"""Check every route in profiles/*.json: known provider, model, template, readOnly flag."""
import json, pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent
providers = {'claudeAgent', 'codex', 'cursor', 'opencode', 'antigravity'}
roles = {'t3-roadmap-planner', 't3-delivery-owner', 't3-implementation-orchestrator'}
workers = {p.stem for p in (root / 'agents').glob('pl-*.md')}
bad = 0

def routes(node, path):
    if isinstance(node, dict) and 'provider' in node:
        yield path, node
    elif isinstance(node, dict):
        for k, v in node.items():
            yield from routes(v, f'{path}.{k}')

for f in sorted((root / 'profiles').glob('*.json')):
    prof = json.loads(f.read_text())
    if prof.get('rollover') not in ('automatic', 'manual'):
        print(f'{f.name}: rollover must be automatic or manual'); bad += 1
    for path, r in routes(prof, f.stem):
        errs = []
        if r['provider'] not in providers: errs.append(f"provider {r['provider']}")
        if not r.get('model'): errs.append('no model')
        if not isinstance(r.get('options', {}), dict): errs.append('options not an object')
        if r.get('template') not in roles | workers: errs.append(f"template {r.get('template')}")
        if not isinstance(r.get('readOnly'), bool): errs.append('readOnly not boolean')
        if r.get('template') in ('pl-verifier', 'pl-planner', 'pl-ui-reviewer') and r.get('readOnly') is not True:
            errs.append('read-only template on a writable route')
        for e in errs:
            print(f'{path}: {e}'); bad += 1
    # Adjudicator independence: never the raising model, and outside the provider
    # of every author whose work that model reviews (unless that review route is
    # itself same-provider, i.e. already degraded, as in claude-only).
    author_provider = {'anthropic': 'claudeAgent', 'openai': 'codex'}
    v = prof.get('verifier', {})
    reviews = [(a, r) for a, rows in v.get('by_author', {}).items() for r in rows.values()]
    reviews += list(v.get('chunk_review', {}).items())
    for raiser, adj in v.get('adjudicator', {}).items():
        if adj['model'] == raiser:
            print(f'{f.stem}.verifier.adjudicator.{raiser}: adjudicator is the raising model'); bad += 1
        for a, r in reviews:
            ap = author_provider.get(a)
            if r['model'] == raiser and ap and r['provider'] != ap and adj['provider'] == ap:
                print(f'{f.stem}.verifier.adjudicator.{raiser}: shares the {a} author\'s provider'); bad += 1
print('profiles ok' if not bad else f'{bad} profile problems')
sys.exit(1 if bad else 0)
