#!/usr/bin/env python3
"""Make data/tips.json from the Wayback Machine's copies of the gas mileage pages (stdlib only)."""
import gzip, html, json, re, urllib.request
from pathlib import Path

root = Path(__file__).resolve().parent.parent
STAMP = '20261201'
PAGES = [  # key, page, heading to start at, heading or text to stop before
    ('driving', 'driveHabits.shtml', 'Drive Sensibly', None),
    ('maintain', 'maintain.shtml', 'Address Engine Issues Promptly', None),
    ('planning', 'planning.shtml', None, None),
    ('hot', 'hotweather.shtml', None, None),
    ('cold', 'coldweather.shtml', None, None),
    ('factors', 'factors.shtml', None, None),
]
# parts of the old pages that were interactive widgets or notes about them
DROP = re.compile(r'^(Personalize|Select|Fuel Price|Click "|What is the penalty|Step \d|I will use|I pay|I usually|Note: Cost savings|'
                  r'Understanding the Charts|Cost/|Cost per|Savings|\* Average|Visit our|Find out how|\$)', re.I)
out = {}
for key, page, start, _ in PAGES:
    src = f'https://web.archive.org/web/{STAMP}id_/https://www.fueleconomy.gov/feg/{page}'
    raw = urllib.request.urlopen(urllib.request.Request(src, headers={'User-Agent': 'archive-explorer-build'}), timeout=120).read()
    if raw[:2] == b'\x1f\x8b':
        raw = gzip.decompress(raw)
    s = raw.decode('utf-8', 'replace')
    s = s[s.find('<h1'):]
    s = re.sub(r'<(script|style|noscript|select|form|table|sup)\b[\s\S]*?</\1>|<!--[\s\S]*?-->', '', s)
    s = re.sub(r'<div class="panel-heading">([^<]*)</div>', r'<h2>\1</h2>', s)
    title = html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>([\s\S]*?)</h1>', s)[1])).strip()
    blocks, on = [], start is None
    for tag, body in re.findall(r'<(h2|h3|h4|p|li)\b[^>]*>([\s\S]*?)(?=</\1>|<(?:h2|h3|h4|p|li|ul|ol)\b)', s):
        text = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', body)).split())
        text = re.sub(r' ([,.;:)])', r'\1', text)
        if re.search(r'Also In This Section|Related Topics|^The Study$|^Gas Mileage Tips$|^Your Mileage Will Vary$', text):
            break
        if text == start:
            on = True
        if not on or len(text) < 3 or re.search(r'^(more…|Close|Additional Resources)$|View Data Sources|SAE|ORNL|NHTSA|Energy and Environmental Analysis|Ricardo Inc|doi:|\\b(19|20)\\d\\d\\.\\s', text) or DROP.search(text):
            continue
        kind = 'h' if tag.startswith('h') else tag
        if start and kind == 'p' and len(text) < 60 and not text.endswith('.'):
            kind = 'h'
        blocks.append([kind, text])
    out[key] = dict(title=title, page=page, stamp=STAMP, blocks=blocks)
    print(key, len(blocks))
(root / 'data' / 'tips.json').write_text(json.dumps(out, indent=1, ensure_ascii=False))
