import json
D = json.load(open('designs.json'))
notes = {
 'film': 'A strip of film wrapped around her, name on a black ribbon. The most "movie studio" of the five.',
 'studio': 'Closest to the classic lion roundel: a grayscale portrait in a ring, "SINCE 2013" ribbon on top, her name around the bottom.',
 'seal': 'A round seal: her name over the top, "Co-founder of CraftHub" under it, ink stencil in the middle.',
 'laurel': 'Laurel branches and a ribbon with her surname. Festive, award-like.',
 'sunburst': 'Stage-light rays around the portrait, no text. The simplest, and the one that holds up best at tiny sizes.',
}
cards = "".join(f"""<article><div class="big">{s}</div><h2><span>{i+1}</span>{t}</h2><p>{notes[k]}</p>
<div class="mast"><span class="m">{s}</span>Médea Baccifava</div>
<div class="mast night"><span class="m">{s}</span>Médea Baccifava</div></article>""" for i, (k, (t, s)) in enumerate(D.items()))
open('logo-drafts.html', 'w').write(f"""<title>Médea Logo Drafts</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>
/* Layout: a five-up contact sheet of emblems, each shown large and at the real masthead size. */
:root {{ --paper:#f8f7f2; --ink:#151513; --orange:#ff5425; --line:#d3d2cb; --muted:#585852; --night:#101113;
  --sans:"Helvetica Neue",Helvetica,Arial,sans-serif; --mono:"SFMono-Regular",Consolas,"Liberation Mono",monospace; color-scheme: light }}
body {{ background:var(--paper); color:var(--ink); font:16px/1.45 var(--sans);
  padding-block:40px 64px; padding-left:max(16px, env(safe-area-inset-left, 0px)); padding-right:max(16px, env(safe-area-inset-right, 0px)) }}
header {{ max-width:1500px; margin:0 auto 32px }}
.label {{ font:500 13px/1.5 var(--mono); letter-spacing:.075em; text-transform:uppercase; color:var(--muted) }}
.label::before {{ content:""; display:inline-block; width:24px; height:2px; background:var(--orange); vertical-align:middle; margin-right:10px }}
h1 {{ font-size:clamp(36px,5vw,64px); line-height:1; margin:.3em 0 .3em; letter-spacing:-.03em; text-wrap:balance }}
header p {{ max-width:62ch; margin:0; color:var(--muted) }}
main {{ max-width:1500px; margin:0 auto; display:grid; grid-template-columns:repeat(auto-fill,minmax(260px,1fr)); gap:32px 24px }}
article {{ display:flex; flex-direction:column; gap:10px; min-width:0 }}
.big svg {{ width:100%; height:auto; display:block }}
h2 {{ font-size:22px; margin:8px 0 0; display:flex; gap:10px; align-items:baseline }}
h2 span {{ font:500 14px var(--mono); color:var(--orange) }}
p {{ margin:0; color:var(--muted); font-size:15px }}
.mast {{ display:flex; align-items:center; gap:10px; font-weight:700; padding:10px 12px; border:1px solid var(--line); background:var(--paper); color:var(--ink) }}
.mast.night {{ background:var(--night); color:var(--paper); border-color:var(--night) }}
.m svg {{ width:40px; height:40px; display:block }}
</style>
<header><p class="label">baccifava.com <span>/</span> logo drafts</p><h1>Pick a logo</h1>
<p>Five emblems traced from Médea's portrait, in the site's orange and ink. Each one is shown large, then at its real size in the top-left corner of the site, on the light and the dark background. Tell me the number you like (or mix: "3 with the rays of 5").</p></header>
<main>{cards}</main>""")
