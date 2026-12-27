#!/usr/bin/env python3
"""Render the speakers world map (static SVG markup) into index.html between
<!-- worldmap:begin --> and <!-- worldmap:end -->, from data/speaker_countries.csv."""
import json, math, csv, collections, re, sys, html
import pycountry
SITE = '/home/mtrencseni/writing/baccifava-site'
CSV = '/home/mtrencseni/writing/crafthub-research/data/speaker_countries.csv'
topo = json.load(open(f'{SITE}/tools/map/countries-110m.json'))
sx, sy = topo['transform']['scale']; tx, ty = topo['transform']['translate']
arcs = []
for a in topo['arcs']:
    x = y = 0; pts = []
    for dx, dy in a:
        x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
    arcs.append(pts)
def arc(i): return arcs[i] if i >= 0 else arcs[~i][::-1]
def ring(r):
    pts = []
    for i in r:
        p = arc(i); pts.extend(p if not pts else p[1:])
    return pts
# Equal Earth projection
A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
M = math.sqrt(3) / 2
def proj(lon, lat):
    l, p = math.radians(lon), math.radians(lat)
    t = math.asin(M * math.sin(p)); t2 = t * t; t6 = t2 ** 3
    x = l * math.cos(t) / (M * (A1 + 3 * A2 * t2 + t6 * (7 * A3 + 9 * A4 * t2)))
    y = t * (A1 + A2 * t2 + t6 * (A3 + A4 * t2))
    return x, y
W = 1000; S = W / (2 * proj(180, 0)[0]); TOP = proj(0, 84)[1]; BOT = proj(0, -58)[1]
H = round((TOP - BOT) * S)
def P(lon, lat):
    x, y = proj(lon, lat); return (x * S + W / 2, (TOP - y) * S)
def d_of(geom):
    polys = geom['arcs'] if geom['type'] == 'MultiPolygon' else [geom['arcs']]
    out = []
    for poly in polys:
        for r in poly:
            raw = ring(r); seg = []; segs = [seg]
            for k, q in enumerate(raw):
                if k and abs(q[0] - raw[k-1][0]) > 180: seg = []; segs.append(seg)
                seg.append(P(*q))
            closed = len(segs) == 1
            for sg in segs:
                if len(sg) > 1: out.append('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in sg) + ('Z' if closed else ''))
    return ''.join(out)
def a3(num):
    c = pycountry.countries.get(numeric=num.zfill(3)) if num else None
    return c.alpha_3 if c else None
counts = collections.Counter(); names = {}
for r in csv.DictReader(open(CSV)):
    if r['iso_a3']: counts[r['iso_a3']] += 1; names[r['iso_a3']] = r['country']
total = sum(counts.values())
import unicodedata
def key(n):
    n = re.sub(r'^(Dr\.?|Prof\.?)\s+', '', n.strip()); n = re.sub(r',?\s*(Ph\.?D|PhD|MD)\.?$', '', n)
    return unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower().strip()
who = {key(r['name']): r['iso_a3'] for r in csv.DictReader(open(CSV)) if r['iso_a3']}
HH = json.load(open('/home/mtrencseni/writing/crafthub-research/data/heavy_hitters.json'))['heavy_hitters']
why = {key(h['name']): re.split(r'\s*[(;]', h['why'])[0][:70] for h in HH}
apps = collections.defaultdict(set); comp = collections.defaultdict(collections.Counter); first = {}; disp = {}; lastco = {}
for r in csv.DictReader(open('/home/mtrencseni/writing/crafthub-research/data/speakers.csv')):
    k = key(r['name']); iso = who.get(k)
    if not iso: continue
    apps[k].add((r['conference'], int(r['year']))); disp.setdefault(k, re.sub(r'^(Dr\.?|Prof\.?)\s+', '', r['name'].strip()))
    if r['company'].strip(): comp[iso][r['company'].strip()] += 1; lastco[k] = r['company'].strip()
    first[iso] = min(first.get(iso, 9999), int(r['year']))
per = collections.defaultdict(list)
for k, iso in who.items():
    if k in apps: per[iso].append(k)
rank = {c: i + 1 for i, (c, _) in enumerate(counts.most_common())}
detail = {}
for iso, ks in per.items():
    ks.sort(key=lambda k: (k not in why, -len(apps[k]), disp[k]))
    people = []
    for k in ks[:5]:
        ev = sorted(apps[k], key=lambda x: -x[1])
        people.append({'n': disp[k], 'w': why.get(k) or lastco.get(k, ''), 'e': f"{ev[0][0]} {ev[0][1]}" + (f" +{len(ev)-1}" if len(ev) > 1 else '')})
    detail[iso] = {'c': names.get(iso, iso), 'n': counts[iso], 'r': rank[iso], 'f': first.get(iso), 'p': people,
                   'co': [c for c, _ in comp[iso].most_common(4)]}
def the(n): return ('the ' + n) if n in ('United States', 'United Kingdom', 'Netherlands', 'Czech Republic', 'Philippines', 'United Arab Emirates') else n
def tone(n):
    if not n: return 0
    return 1 + sum(n >= t for t in (2, 5, 10, 25, 60, 150))  # 1..7
paths = []; geo = []
for g in topo['objects']['countries']['geometries']:
    name = g['properties']['name']
    if name == 'Antarctica' or not g.get('arcs'): continue
    code = a3(g.get('id')) or {'Kosovo': 'XKX', 'N. Cyprus': 'CYP', 'Somaliland': 'SOM'}.get(name)
    n = counts.get(code, 0)
    label = f"{html.escape(names.get(code, name))}: {n} speaker{'s' if n != 1 else ''}" if n else html.escape(name)
    d = d_of(g)
    attr = f' data-iso="{code}"' if n else ''
    paths.append(f'<path class="m{tone(n)}"{attr} d="{d}"><title>{label}</title></path>')
    geo.append((code, n, d, label))
ex0, ey0 = P(-11, 71); ex1, ey1 = P(41, 34)
ex0 = P(-11, 50)[0]; ex1 = P(41, 50)[0]
def in_eu(d):
    xs = [float(v) for v in re.findall(r'[ML]([-\d.]+) ', d)]; ys = [float(v) for v in re.findall(r'[ML][-\d.]+ ([-\d.]+)', d)]
    return xs and min(xs) < ex1 and max(xs) > ex0 and min(ys) < ey1 and max(ys) > ey0
eu_paths = ''.join(f'<path class="m{tone(n)}"' + (f' data-iso="{c}"' if n else '') + f' d="{d}"><title>{lab}</title></path>' for c, n, d, lab in geo if in_eu(d))
# Budapest marker
bx, by = P(19.04, 47.5)
top = counts.most_common(15)
mx = top[0][1]
rows = ''.join(f'<li><span>{html.escape(names[c])}</span><svg viewBox="0 0 {mx} 1" preserveAspectRatio="none" aria-hidden="true"><rect width="{n}" height="1"/></svg><b>{n}</b></li>' for c, n in top)
ncountries = len(counts)
legend = ''.join(f'<em><i class="m{t}"></i>{lab}</em>' for t, lab in ((1, '1'), (2, '2–4'), (3, '5–9'), (4, '10–24'), (5, '25–59'), (6, '60–149'), (7, '150+')))
block = f'''<!-- worldmap:begin -->
      <section class="chart worldmap" aria-labelledby="map-title">
        <div class="split"><h3 id="map-title">Where our speakers came from</h3>
          <p>{total:,} speakers from {ncountries} countries. The most came from {the(names[top[0][0]])}, {the(names[top[1][0]])} and {the(names[top[2][0]])}.</p></div>
        <figure class="map"><svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="map-title map-desc"><desc id="map-desc">World map shaded by the number of speakers from each country.</desc>
          <g id="world-countries" class="countries">{''.join(paths)}</g>
          <circle class="bud" cx="{bx:.1f}" cy="{by:.1f}" r="5"/>
          <rect class="zoombox" x="{ex0:.1f}" y="{ey0:.1f}" width="{ex1-ex0:.1f}" height="{ey1-ey0:.1f}"/>
        </svg></figure>
        <div class="map-legend"><em class="lab">Speakers</em>{legend}</div>
        <div class="split map-top">
          <figure class="map europe"><p class="chart-label">Europe</p><svg viewBox="{ex0:.1f} {ey0:.1f} {ex1-ex0:.1f} {ey1-ey0:.1f}" role="img" aria-label="Europe, zoomed in"><g class="countries">{eu_paths}</g><circle class="bud" cx="{bx:.1f}" cy="{by:.1f}" r="2.2"/><text class="bud-l" x="{bx + 3.5:.1f}" y="{by + 1.6:.1f}">Budapest</text></svg></figure>
          <div><p class="chart-label">Top 15 countries</p><ul class="company-bars country-bars">{rows}</ul></div>
        </div>
        <div class="map-card" hidden aria-live="polite"></div>
        <script type="application/json" id="map-data">{json.dumps(detail, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')}</script>
        <p class="note">Countries are our best guess for where each speaker was based, from what we know about them and the company they listed. Hover or tap a country to see who came from there.</p>
      </section>
      <!-- worldmap:end -->'''
h = open(f'{SITE}/index.html').read()
if '<!-- worldmap:begin -->' in h:
    h = re.sub(r'<!-- worldmap:begin -->.*?<!-- worldmap:end -->', lambda m: block, h, flags=re.S)
else:
    anchor = '      <!-- companies:begin -->'
    h = h.replace(anchor, '      ' + block + '\n' + anchor, 1)
open(f'{SITE}/index.html', 'w').write(h)
print(total, ncountries, top[:8], f'{len(block)//1024} KB')
