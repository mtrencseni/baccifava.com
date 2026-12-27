import json
D = json.load(open('designs.json'))
cells = "".join(f"""<div class=c><div class=big>{s}</div><b>{i+1}. {t}</b>
<div class=mast><span class=m>{s}</span> Médea Baccifava</div>
<div class=mast dark><span class=m>{s}</span> Médea Baccifava</div></div>""" for i, (k, (t, s)) in enumerate(D.items()))
open('sheet.html','w').write(f"""<!doctype html><meta charset=utf-8><style>
body{{margin:0;padding:24px;background:#f8f7f2;font:16px Helvetica,Arial,sans-serif;display:grid;grid-template-columns:repeat(5,1fr);gap:24px}}
.big svg{{width:100%;height:auto}} .mast{{display:flex;align-items:center;gap:8px;font-weight:700;padding:8px;margin-top:8px;border:1px solid #ddd}}
.mast[dark]{{background:#101113;color:#f8f7f2}} .m svg{{width:40px;height:40px;display:block}} b{{display:block;margin-top:8px}}</style>{cells}""")
