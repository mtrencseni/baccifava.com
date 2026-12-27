#!/usr/bin/env python3
"""Add when and what each speaker in the "Some of the names" list presented (talk title, month, conference),
from speakers.csv and editions.json. Idempotent: rewrites each <li> in <ul class="names">."""
import csv, json, re, html, unicodedata
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
PAGE = os.path.join(ROOT, 'index.html')
MONTHS = dict(jan='January', feb='February', mar='March', apr='April', may='May', jun='June', jul='July',
              aug='August', sep='September', oct='October', nov='November', dec='December')
def norm(n):
    n = re.sub(r'^(Dr\.?|Prof\.?)\s+', '', n.strip())
    return unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()
eds = {(e['conference'], int(e['year'])): e for e in json.load(open(f'{D}/editions.json'))['editions']}
def month(conf, year):
    e = eds.get((conf, year)) or {}
    m = re.search(r'([A-Za-z]{3})[a-z]*\.?\s+\d{4}', e.get('dates') or '')
    return MONTHS.get(m.group(1).lower()) if m else None
rows = list(csv.DictReader(open(f'{D}/speakers.csv')))
import os
MAN = os.path.join(ROOT, 'shared', 'people', 'manifest.json')
faces = json.load(open(MAN)) if os.path.exists(MAN) else {}
def slug(n): return re.sub(r'[^a-z0-9]+', '-', norm(n)).strip('-')
h = open(PAGE).read()
s = h.index('<ul class="names"'); e = h.index('</ul>', s)
def li(m):
    href, name, why = m.group(1), m.group(2), m.group(3)
    conf_year = re.search(r'<span class="event">([^<]+?) <b>(\d{4})</b>', m.group(0))
    conf, year = conf_year.group(1), int(conf_year.group(2))
    talks = [r for r in rows if norm(r['name']) == norm(name) and r['conference'].lower() == conf.lower() and int(r['year']) == year]
    talks = sorted(talks, key=lambda r: r['kind'] != 'talk') or talks
    title = talks[0]['talk'].strip() if talks else ''
    mon = month(talks[0]['conference'] if talks else conf, year)
    when = f'{mon} {year}' if mon else str(year)
    t = f'<span class="talk">Presented at {html.escape(conf)}, {when}' + (f': <q>{html.escape(title)}</q>' if title else '') + '</span>'
    f = (faces.get(name) or {}).get('file')
    av = (f'<span class="avatar" aria-hidden="true"><img src="shared/people/{f}" alt="" width="64" height="64" loading="lazy"></span>' if f else
          f'<span class="avatar" aria-hidden="true">{"".join(w[0] for w in name.split()[:2]).upper()}</span>')
    return (f'<li><a href="{href}">{av}<span class="who"><strong>{name}</strong><span class="why">{why}</span>{t}</span>'
            f'<span class="event">{html.escape(conf)} <b>{year}</b></span></a></li>')
pat = re.compile(r'<li><a href="([^"]+)">(?:<span class="avatar"[^>]*>(?:<img[^>]*>|[^<]*)</span>)?<span(?: class="who")?><strong>([^<]+)</strong>(?:<span class="why">)?(.*?)(?:</span>)?(?:<span class="talk">.*?</span>)?</span><span class="event">.*?</span></a></li>')
block = pat.sub(li, h[s:e])
h = h[:s] + block + h[e:]
open(PAGE, 'w').write(h)
for m in re.finditer(r'<strong>([^<]+)</strong>.*?<span class="talk">(.*?)</span>', block): print(m.group(1), '|', re.sub('<[^>]+>', '', m.group(2)))
