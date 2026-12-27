#!/usr/bin/env python3
"""Generate the "Speakers by company" wall in index.html from speakers.csv.
Counts people (not talks), using the company each speaker listed at that edition.
Rewrites the block between <!-- companies:begin --> and <!-- companies:end -->."""
import csv, re, collections, html, sys, os
CSV = '/home/mtrencseni/writing/crafthub-research/data/speakers.csv'
PAGE = sys.argv[1] if len(sys.argv) > 1 else '/home/mtrencseni/writing/baccifava-site/index.html'
GROUPS = [
  ('AI and Big Tech', [('OpenAI', r'openai'), ('Anthropic', r'anthropic'), ('NVIDIA', r'nvidia'), ('Google', r'google|deepmind|youtube'),
                ('Meta', r'facebook|\bmeta\b|instagram'), ('Apple', r'\bapple\b'), ('Amazon', r'amazon|\baws\b'), ('Netflix', r'netflix'),
                ('Microsoft', r'microsoft'), ('Tesla', r'tesla')]),
  ('Scale-ups', [('Databricks', r'databricks'), ('Stripe', r'stripe'), ('Airbnb', r'airbnb'), ('Spotify', r'spotify'), ('Uber', r'\buber\b'), ('Shopify', r'shopify'),
                 ('Twitter', r'twitter'), ('LinkedIn', r'linkedin'), ('GitHub', r'github'), ('Slack', r'\bslack\b'), ('Atlassian', r'atlassian'),
                 ('Mozilla', r'mozilla'), ('Docker', r'docker')]),
]
SHOW = 4
import json as _json
_MAN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'shared', 'people', 'manifest.json') if False else '/home/mtrencseni/writing/baccifava-site/shared/people/manifest.json'
FACES = _json.load(open(_MAN)) if os.path.exists(_MAN) else {}
def face(p):
    f = (FACES.get(p) or {}).get('file')
    if f: return f'<img class="mini-av" src="shared/people/{f}" alt="" width="28" height="28" loading="lazy">'
    return f'<span class="mini-av" aria-hidden="true">{"".join(w[0] for w in p.split()[:2]).upper()}</span>'
# Monochrome brand marks from Simple Icons (CC0), stored in tools/logos-co/.
import os
LOGO = {'OpenAI': 'openai', 'Anthropic': 'anthropic', 'NVIDIA': 'nvidia', 'Databricks': 'databricks', 'Google': 'google',
        'Meta': 'meta', 'Apple': 'apple', 'Amazon': 'amazon', 'Netflix': 'netflix', 'Microsoft': 'microsoft', 'Tesla': 'tesla',
        'Stripe': 'stripe', 'Airbnb': 'airbnb', 'Spotify': 'spotify', 'Uber': 'uber', 'Shopify': 'shopify', 'Twitter': 'twitter',
        'LinkedIn': 'linkedin', 'GitHub': 'github', 'Slack': 'slack', 'Atlassian': 'atlassian', 'Mozilla': 'mozilla', 'Docker': 'docker'}
def logo(name):
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logos-co', LOGO.get(name, '') + '.svg')
    if name not in LOGO or not os.path.exists(f): return ''
    d = re.search(r'<path d="([^"]+)"', open(f).read()).group(1)
    return f'<svg class="co-logo" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
rows = list(csv.DictReader(open(CSV)))
def clean(n): return re.sub(r',?\s*(Ph\.?D|PhD|Phd)\.?$', '', n.strip()).replace('Dr. ', '')
out = []
for group, cos in GROUPS:
    tiles = []
    for name, pat in cos:
        people = collections.OrderedDict()
        for r in rows:
            if re.search(pat, r['company'].lower()):
                p = clean(r['name']); people.setdefault(p, set()).add((r['conference'], int(r['year'])))
        if not people: continue
        def last(p): return max(y for _, y in people[p])
        order = sorted(people, key=lambda p: (-last(p), p))
        def li(p):
            by = collections.defaultdict(list)
            for c, y in sorted(people[p], key=lambda x: (-x[1], x[0])): by[c].append(y)
            ev = '; '.join(f"{c} {', '.join(map(str, sorted(set(ys), reverse=True)))}" for c, ys in by.items())
            return f'<li>{face(p)}<div><strong>{html.escape(p)}</strong> <span>{html.escape(ev)}</span></div></li>'
        shown, rest = order[:SHOW], order[SHOW:]
        more = (f'<details><summary>and {len(rest)} more</summary><ul>{"".join(li(p) for p in rest)}</ul></details>' if rest else '')
        n = len(people)
        tiles.append(f'<div class="co"><h4>{logo(name)}{name}</h4><p class="co-n"><b>{n}</b> speaker{"s" if n != 1 else ""}</p><ul>{"".join(li(p) for p in shown)}</ul>{more}</div>')
    out.append(f'<p class="co-group">{group}</p><div class="co-wall">{"".join(tiles)}</div>')
block = ('<!-- companies:begin -->\n      <section class="chart known" aria-labelledby="known-title">\n'
         '        <div class="split"><h3 id="known-title">Speakers by company</h3>'
         '<p>Engineers, researchers and leaders from AI labs, Big Tech and scale-ups spoke in Budapest. '
         'We grouped speakers by the company they listed at the time, most recent first.</p></div>\n        '
         + '\n        '.join(out) +
         '\n      </section>\n      <!-- companies:end -->')
h = open(PAGE).read()
if '<!-- companies:begin -->' in h:
    h = re.sub(r'<!-- companies:begin -->.*?<!-- companies:end -->', lambda m: block, h, flags=re.S)
else:
    anchor = '      <ul class="names">'
    assert anchor in h
    h = h.replace(anchor, '      ' + block + '\n' + anchor, 1)
open(PAGE, 'w').write(h)
print('ok')
