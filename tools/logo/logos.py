# Five logo drafts for baccifava.com built from the traced portrait (layers.json).
import json, math
L = json.load(open('layers.json'))
INK, ORANGE, PAPER, DEEP = '#151513', '#ff5425', '#f8f7f2', '#c23a12'
FONT = "font-family='Helvetica Neue,Helvetica,Arial,sans-serif' font-weight='700'"

def face(r, cx=200, cy=200, tones=None, uid='a'):
    """Portrait clipped to a circle of radius r, face centered."""
    s = r / 235
    tones = tones or [('stencil', INK)]
    paths = "".join(f"<path d='{L[k]}' fill='{c}' fill-rule='evenodd'/>" for k, c in tones)
    return (f"<clipPath id='c{uid}'><circle cx='{cx}' cy='{cy}' r='{r}'/></clipPath>"
            f"<g clip-path='url(#c{uid})'><g transform='translate({cx - 336*s:.2f} {cy - 318*s:.2f}) scale({s:.4f})'>{paths}</g></g>")

def arc_text(text, r, uid, start=180, size=20, fill=PAPER, top=True, spacing=3):
    # top: text runs clockwise over the top; bottom: counter-clockwise under
    if top:
        d = f"M{200-r} 200A{r} {r} 0 0 1 {200+r} 200"
    else:
        d = f"M{200-r} 200A{r} {r} 0 0 0 {200+r} 200"
    return (f"<path id='t{uid}' d='{d}' fill='none'/>"
            f"<text {FONT} font-size='{size}' letter-spacing='{spacing}' fill='{fill}' text-anchor='middle'>"
            f"<textPath href='#t{uid}' startOffset='50%'>{text}</textPath></text>")

def ribbon(y, w, label, fill=ORANGE, tail=DEEP, text=PAPER, size=22, uid='r'):
    x0, x1, h = 200 - w/2, 200 + w/2, 40
    tails = (f"<path d='M{x0-30} {y+12}h44v{h}h-44l14 -{h/2}z' fill='{tail}'/>"
             f"<path d='M{x1+30} {y+12}h-44v{h}h44l-14 -{h/2}z' fill='{tail}'/>")
    band = f"<path d='M{x0} {y}Q200 {y+18} {x1} {y}v{h}Q200 {y+h+18} {x0} {y+h}z' fill='{fill}'/>"
    tp = f"<path id='rb{uid}' d='M{x0+10} {y+h/2+7}Q200 {y+h/2+25} {x1-10} {y+h/2+7}' fill='none'/>"
    return (tails + band + tp + f"<text {FONT} font-size='{size}' letter-spacing='2' fill='{text}' text-anchor='middle'>"
            f"<textPath href='#rb{uid}' startOffset='50%'>{label}</textPath></text>")

def wrap(body, vb='0 0 400 400'):
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='{vb}'>{body}</svg>"

designs = {}

# 1. Film-reel crest: sprocket ring like a strip of film, ribbon below.
holes = "".join(
    f"<rect x='-7' y='-5' width='14' height='10' rx='2' fill='{PAPER}' transform='translate({200+172*math.cos(a):.1f} {200+172*math.sin(a):.1f}) rotate({math.degrees(a)+90:.1f})'/>"
    for a in [i * 2*math.pi/36 for i in range(36)])
designs['film'] = ("Film reel crest", wrap(
    f"<circle cx='200' cy='200' r='190' fill='{INK}'/>{holes}"
    f"<circle cx='200' cy='200' r='156' fill='{ORANGE}'/>"
    + face(150, uid='1') +
    f"<circle cx='200' cy='200' r='156' fill='none' stroke='{INK}' stroke-width='6'/>"
    + ribbon(296, 290, 'MÉDEA BACCIFAVA', fill=INK, tail='#3a3a36', size=20, uid='1')))

# 2. Studio emblem: closest to the classic lion roundel; ribbon motto on top, name on the ring.
designs['studio'] = ("Studio emblem", wrap(
    f"<circle cx='200' cy='200' r='192' fill='{INK}'/>"
    f"<circle cx='200' cy='200' r='186' fill='none' stroke='{ORANGE}' stroke-width='2'/>"
    f"<circle cx='200' cy='200' r='142' fill='{PAPER}'/>"
    + face(142, uid='2', tones=[('silhouette', '#d9d7cf'), ('light', '#9c9a92'), ('mid', '#55544f'), ('dark', INK)]) +
    f"<circle cx='200' cy='200' r='142' fill='none' stroke='{ORANGE}' stroke-width='5'/>"
    f"<circle cx='200' cy='200' r='150' fill='none' stroke='{PAPER}' stroke-width='1.5'/>"
    + arc_text('MÉDEA ✶ BACCIFAVA', 176, '2b', size=21, top=False, fill=PAPER, spacing=4)
    + ribbon(38, 190, 'SINCE 2013', size=19, uid='2')))

# 3. Seal: name and role around the ring, orange stencil in the middle.
designs['seal'] = ("Seal", wrap(
    f"<circle cx='200' cy='200' r='192' fill='{ORANGE}'/>"
    f"<circle cx='200' cy='200' r='136' fill='{PAPER}'/>"
    + face(136, uid='3', tones=[('stencil', INK)]) +
    f"<circle cx='200' cy='200' r='136' fill='none' stroke='{INK}' stroke-width='4'/>"
    f"<circle cx='200' cy='200' r='186' fill='none' stroke='{INK}' stroke-width='2'/>"
    + arc_text('MÉDEA BACCIFAVA', 156, '3a', size=27, fill=INK, spacing=5)
    + arc_text('✶ CO-FOUNDER OF CRAFTHUB ✶', 172, '3b', size=17, fill=INK, top=False, spacing=3)))

# 4. Laurel: portrait between two laurel branches, name ribbon.
def branch(side):
    out, cx, cy, R = [], 200, 200, 168
    angs = [math.radians(100 + i * 13) for i in range(10)]  # from bottom up the left side
    if side > 0: angs = [math.pi - a for a in angs]
    p0, p1 = angs[0], angs[-1]
    out.append(f"<path d='M{cx+R*math.cos(p0):.1f} {cy+R*math.sin(p0):.1f}A{R} {R} 0 0 {1 if side < 0 else 0} {cx+R*math.cos(p1):.1f} {cy+R*math.sin(p1):.1f}' fill='none' stroke='{ORANGE}' stroke-width='4' stroke-linecap='round'/>")
    for i, a in enumerate(angs[1:]):
        x, y = cx + R*math.cos(a), cy + R*math.sin(a)
        tang = math.degrees(a) + (90 if side < 0 else -90)  # direction of growth (upward)
        for k, off in ((0, 38), (1, -38)):
            rot = tang + off * (1 if k == 0 else 1) * (1 if side < 0 else -1) * (1 if k == 0 else -1)
            sc = 1 - i * 0.04
            out.append(f"<ellipse cx='0' cy='-15' rx='{7*sc:.1f}' ry='{16*sc:.1f}' fill='{ORANGE}' transform='translate({x:.1f} {y:.1f}) rotate({rot + 90:.1f})'/>")
    return "".join(out)
designs['laurel'] = ("Laurel", wrap(
    branch(-1) + branch(1) +
    f"<circle cx='200' cy='196' r='138' fill='{INK}'/>"
    + face(130, cy=196, uid='4', tones=[('silhouette', PAPER), ('stencil', INK)]) +
    f"<circle cx='200' cy='196' r='130' fill='none' stroke='{PAPER}' stroke-width='3'/>"
    + ribbon(312, 230, 'BACCIFAVA', fill=ORANGE, tail=DEEP, size=24, uid='4')))

# 5. Sunburst: the minimal mark, rays like a stage spotlight; reads well at favicon size.
rays = "".join(
    f"<path d='M200 200L{200+200*math.cos(a-0.07):.1f} {200+200*math.sin(a-0.07):.1f}L{200+200*math.cos(a+0.07):.1f} {200+200*math.sin(a+0.07):.1f}z' fill='{ORANGE}'/>"
    for a in [i * 2*math.pi/24 for i in range(24)])
designs['sunburst'] = ("Sunburst", wrap(
    f"<clipPath id='o5'><circle cx='200' cy='200' r='196'/></clipPath><g clip-path='url(#o5)'><circle cx='200' cy='200' r='196' fill='{INK}'/>{rays}</g>"
    f"<circle cx='200' cy='200' r='140' fill='{INK}'/>"
    f"<circle cx='200' cy='200' r='130' fill='{PAPER}'/>"
    + face(130, uid='5', tones=[('stencil', INK)]) +
    f"<circle cx='200' cy='200' r='130' fill='none' stroke='{ORANGE}' stroke-width='6'/>"))

for k, (_, s) in designs.items():
    open(f'logo-{k}.svg', 'w').write(s)
json.dump({k: v for k, v in designs.items()}, open('designs.json', 'w'))
print(list(designs))
