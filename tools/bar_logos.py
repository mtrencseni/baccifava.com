#!/usr/bin/env python3
"""Put a monochrome logo (Simple Icons, tools/logos-co/) in front of each company in the
"Where speakers worked" bar chart; companies without a logo get a two-letter badge. Idempotent."""
import re, os
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = f'{SITE}/index.html'
SLUG = {'ThoughtWorks': 'thoughtworks', 'Google': 'google', 'Microsoft': 'microsoft', 'Meta': 'meta', 'Prezi': 'prezi', 'IBM': 'ibm',
        'Ericsson': 'ericsson', 'Spotify': 'spotify', 'Twitter': 'twitter', 'Wise': 'wise', 'Uber': 'uber', 'GitHub': 'github',
        'Morgan Stanley': 'morganstanley', 'Amazon': 'amazon', 'Netflix': 'netflix', 'Apple': 'apple'}
def mark(name):
    f = f'{SITE}/tools/logos-co/{SLUG.get(name, "")}.svg'
    if name in SLUG and os.path.exists(f):
        d = re.search(r'<path d="([^"]+)"', open(f).read()).group(1)
        return f'<svg class="bar-logo" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
    letters = ''.join(w[0] for w in re.findall(r'[A-Za-z]+', name))[:2].upper()
    return f'<span class="bar-logo bar-mono" aria-hidden="true">{letters}</span>'
h = open(PAGE).read()
s = h.index('<ul class="company-bars">', h.index('<section class="chart split companies"')); e = h.index('</ul>', s)
block = re.sub(r'<li>(?:<svg class="bar-logo".*?</svg>|<span class="bar-logo[^"]*"[^>]*>[^<]*</span>)?<span>([^<]+)</span>',
               lambda m: f'<li>{mark(m.group(1))}<span>{m.group(1)}</span>', h[s:e])
open(PAGE, 'w').write(h[:s] + block + h[e:])
print(block.count('bar-logo"'), 'logos,', block.count('bar-mono'), 'badges')
