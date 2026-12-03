#!/usr/bin/env python3
"""Check relative Markdown links and #anchors across the plugin's skills and docs."""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
link = re.compile(r'\[[^\]]*\]\(([^)\s]+)\)')

def anchors(path):
    out = set()
    for line in path.read_text().splitlines():
        m = re.match(r'#+\s+(.*)', line)
        if m:
            a = re.sub(r'[^\w\- ]', '', m.group(1).strip().lower()).replace(' ', '-')
            out.add(a)
    return out

bad = 0
for md in sorted(root.rglob('*.md')):
    text = re.sub(r'```.*?```', '', md.read_text(), flags=re.S)
    for target in link.findall(text):
        if target.startswith(('http://', 'https://', 'mailto:')):
            continue
        file_part, _, anchor = target.partition('#')
        dest = (md.parent / file_part).resolve() if file_part else md
        if not dest.exists():
            print(f'MISSING  {md.relative_to(root)} -> {target}'); bad += 1
        elif anchor and dest.suffix == '.md' and anchor not in anchors(dest):
            print(f'ANCHOR   {md.relative_to(root)} -> {target}'); bad += 1
print('links ok' if not bad else f'{bad} broken links')
sys.exit(1 if bad else 0)
