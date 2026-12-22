#!/usr/bin/env python3
"""Check every route in profiles/*.json (or in the folder given): known provider, model,
template, readOnly flag; implementers on the orchestrator's provider (DESIGN.md H10)."""
import json, pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent
providers = {'claudeAgent', 'codex', 'cursor', 'opencode', 'antigravity'}
roles = {'t3-roadmap-planner', 't3-delivery-owner', 't3-implementation-orchestrator'}
workers = {p.stem for p in (root / 'agents').glob('pl-*.md')}
bad = 0
SHIPPED = {'default', 'codex-planner', 'claude-led', 'claude-only', 'cost-tiered'}
MIRROR = {'default': ('claudeAgent', 'codex'), 'codex-planner': ('codex', 'claudeAgent')}  # H12: (planner, orchestrator)
REQUIRED = ['roles.planner', 'roles.owner', 'roles.orchestrator', 'planning_worker', 'ui_reviewer',
            'implementer.strong', 'implementer.routine', 'implementer.basic', 'implementer.fallback',
            'verifier.by_author']
EFFORT_KEY = {'codex': 'reasoningEffort', 'claudeAgent': 'effort'}
CONSULTANT = {('codex', 'gpt-6.3-astra', 'xhigh'), ('claudeAgent', 'claude-fable-5-2', 'high')}

def routes(node, path):
    if isinstance(node, dict) and 'provider' in node:
        yield path, node
    elif isinstance(node, dict):
        for k, v in node.items():
            yield from routes(v, f'{path}.{k}')

folder = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / 'profiles'
for f in sorted(folder.glob('*.json')):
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
    if f.stem in SHIPPED:
        # Required rows: a shipped profile is complete.
        for need in REQUIRED:
            node = prof
            for k in need.split('.'):
                node = node.get(k) if isinstance(node, dict) else None
            if not isinstance(node, dict):
                print(f'{f.stem}.{need}: missing'); bad += 1
            elif need != 'verifier.by_author' and not all(k in node for k in ('provider', 'model', 'template', 'readOnly')):
                print(f'{f.stem}.{need}: not a complete route'); bad += 1
        uses_codex = any(r['provider'] == 'codex' for _, r in routes(prof, ''))
        by_author = prof.get('verifier', {}).get('by_author', {})
        for a in ['anthropic', 'other'] + (['openai'] if uses_codex else []):
            for s in ('ordinary', 'high_impact'):
                r = by_author.get(a, {}).get(s)
                if r is None:
                    print(f'{f.stem}.verifier.by_author.{a}.{s}: missing'); bad += 1
                elif not all(k in r for k in ('provider', 'model', 'template', 'readOnly')):
                    print(f'{f.stem}.verifier.by_author.{a}.{s}: not a complete route'); bad += 1
        roles_ = prof.get('roles', {})
        planner = roles_.get('planner', {}).get('provider')
        owner = roles_.get('owner', {}).get('provider')
        orch = roles_.get('orchestrator', {}).get('provider')
        # H38 recommendations apply only to shipped profiles.
        astra, sol = 'gpt-6.3-astra', 'gpt-6.2-sol'
        opus, sonnet, haiku = 'claude-opus-5-6', 'claude-sonnet-5-6', 'claude-haiku-5-5'
        tiers = [(opus, 'high'), (sonnet, 'high'), (haiku, None), (opus, 'high')]
        if f.stem == 'default':
            tiers = [(astra, 'high'), (sol, 'high'), ('gpt-6-luna', 'max'), (sol, 'high')]
        elif f.stem == 'cost-tiered':
            tiers = [(sonnet, 'high'), (haiku, None), (haiku, None), (opus, None)]
        expected = dict(zip(('implementer.' + t for t in ('strong', 'routine', 'basic', 'fallback')), tiers))
        fable = 'claude-fable-5-2'
        expected['planning_worker'] = (opus, 'high')
        expected['ui_reviewer'] = (sonnet, 'high')
        if f.stem == 'codex-planner':
            expected['planning_worker'] = (astra, 'high')
            expected['ui_reviewer'] = ('gpt-6.1-terra', 'max')
        elif f.stem == 'cost-tiered':
            expected['planning_worker'] = (sonnet, 'high')
            expected['ui_reviewer'] = (haiku, None)
        for author in (('openai',) if uses_codex else ('anthropic', 'other')):
            expected[f'verifier.by_author.{author}.ordinary'] = (opus, 'high')
            expected[f'verifier.by_author.{author}.high_impact'] = (fable, 'high')
            expected[f'verifier.chunk_review.{author}'] = (fable, 'high')
        pairs = {opus: fable, fable: opus}
        if uses_codex:
            pairs.update({astra: sol, sol: astra})
        for raiser, target in pairs.items():
            expected['verifier.adjudicator.' + raiser] = (target, 'high')
        if uses_codex:
            for author in ('anthropic', 'other'):
                prefix = 'verifier.by_author.' + author
                expected[prefix + '.ordinary'] = (sol if f.stem == 'cost-tiered' else astra, 'high')
                expected[prefix + '.high_impact'] = (astra, 'xhigh')
                expected['verifier.chunk_review.' + author] = (astra, 'xhigh')
            expected['verifier.provider_domain.openai'] = (astra, 'xhigh')
        shipped = dict(routes(prof, f.stem))
        for key, (model, effort) in expected.items():
            row = shipped.get(f'{f.stem}.{key}', {})
            provider = 'codex' if model.startswith('gpt-') else 'claudeAgent'
            opts = row.get('options', {})
            if (row.get('provider') != provider or row.get('model') != model
                    or not isinstance(opts, dict) or opts.get(EFFORT_KEY[provider]) != effort):
                print(f'{f.stem}.{key}: expected {model} {effort}'); bad += 1
        for model in {r.get('model') for rows in by_author.values() for r in rows.values() if isinstance(r, dict)}:
            if model and model not in prof['verifier'].get('adjudicator', {}):
                print(f'{f.stem}: missing adjudicator for {model}'); bad += 1
        # A11: shipped planner and owner share a provider.
        if planner != owner:
            print(f'{f.stem}.roles.owner: provider {owner} is not the planner\'s ({planner})'); bad += 1
        if f.stem in MIRROR and (planner, orch) != MIRROR[f.stem]:
            print(f'{f.stem}.roles: planner {planner} and orchestrator {orch}, H12 wants {MIRROR[f.stem][0]} and {MIRROR[f.stem][1]}'); bad += 1
        # H10: workers follow their orchestrator's provider.
        for tier, r in prof.get('implementer', {}).items():
            if r.get('provider') != orch:
                print(f'{f.stem}.implementer.{tier}: provider {r.get("provider")} is not the orchestrator\'s ({orch})'); bad += 1
        # H11: consultants on the other side of the planner and owner, at that side's strongest model.
        others = {r['provider'] for _, r in routes(prof, '') if r['provider'] != planner}
        if others:
            for kind in ('deep', 'outside_view'):
                r = prof.get('consultants', {}).get(kind)
                if not r:
                    print(f'{f.stem}.consultants.{kind}: missing'); bad += 1
                elif r.get('provider') == planner:
                    print(f'{f.stem}.consultants.{kind}: on the planner\'s provider ({planner})'); bad += 1
                elif (r.get('provider'), r.get('model'), r.get('options', {}).get(EFFORT_KEY.get(r.get('provider')), '')) \
                        not in CONSULTANT:
                    print(f'{f.stem}.consultants.{kind}: {r.get("model")} is not the H11 consultant'); bad += 1
    # H18: the optional second opinion and second consultant are read-only
    # pl-verifier / pl-planner routes.
    for key, tmpl in (('verifier', 'pl-verifier'), ('consultants', 'pl-planner')):
        if 'second' not in prof.get(key, {}):
            continue
        r = prof[key]['second']
        if not isinstance(r, dict) or not all(k in r for k in ('provider', 'model', 'template', 'readOnly')):
            print(f'{f.stem}.{key}.second: not a complete route (H18)'); bad += 1
        elif r.get('template') != tmpl or r.get('readOnly') is not True:
            print(f'{f.stem}.{key}.second: must be a read-only {tmpl} route (H18)'); bad += 1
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
