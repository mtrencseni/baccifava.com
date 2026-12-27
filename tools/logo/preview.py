import json
L = json.load(open('layers.json'))
def svg(fill_layers, bg='#fff'):
    p = "".join(f'<path d="{L[k]}" fill="{c}" fill-rule="evenodd"/>' for k, c in fill_layers)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 672 672" width="320"><rect width="672" height="672" fill="{bg}"/>{p}</svg>'
open('layers.html','w').write("<body style='display:flex;flex-wrap:wrap;gap:8px'>" +
  svg([("silhouette","#ddd"),("light","#999"),("mid","#555"),("dark","#111")]) +
  svg([("mid","#111")]) + svg([("dark","#111")]) + svg([("edges","#111")]) + "</body>")
