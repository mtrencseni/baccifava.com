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
def the(n): return ('the ' + n) if n in ('United States', 'United Kingdom', 'Netherlands', 'Czech Republic', 'Philippines', 'United Arab Emirates') else n
def tone(n):
    if not n: return 0
    return 1 + sum(n >= t for t in (2, 5, 10, 25, 60, 150))  # 1..7
paths = []
for g in topo['objects']['countries']['geometries']:
    name = g['properties']['name']
    if name == 'Antarctica' or not g.get('arcs'): continue
    code = a3(g.get('id')) or {'Kosovo': 'XKX', 'N. Cyprus': 'CYP', 'Somaliland': 'SOM'}.get(name)
    n = counts.get(code, 0)
    label = f"{html.escape(names.get(code, name))}: {n} speaker{'s' if n != 1 else ''}" if n else html.escape(name)
    paths.append(f'<path class="m{tone(n)}" d="{d_of(g)}"><title>{label}</title></path>')
ex0, ey0 = P(-11, 71); ex1, ey1 = P(41, 34)
ex0 = P(-11, 50)[0]; ex1 = P(41, 50)[0]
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
          <figure class="map europe"><p class="chart-label">Europe</p><svg viewBox="{ex0:.1f} {ey0:.1f} {ex1-ex0:.1f} {ey1-ey0:.1f}" role="img" aria-label="Europe, zoomed in"><use href="#world-countries"/><circle class="bud" cx="{bx:.1f}" cy="{by:.1f}" r="2.2"/><text class="bud-l" x="{bx + 3.5:.1f}" y="{by + 1.6:.1f}">Budapest</text></svg></figure>
          <div><p class="chart-label">Top 15 countries</p><ul class="company-bars country-bars">{rows}</ul></div>
        </div>
        <p class="note">Countries are our best guess for where each speaker was based, from what we know about them and the company they listed. Hover a country for its count.</p>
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
