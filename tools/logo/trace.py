# Trace Médea's portrait into vector layers for the logo drafts.
import cv2, numpy as np, potrace, json, sys
src = cv2.imread('../../shared/medea/medea-portrait-crafthub-02.jpg', cv2.IMREAD_GRAYSCALE)
h, w = src.shape
color = cv2.cvtColor(src, cv2.COLOR_GRAY2BGR)
mask = np.zeros((h, w), np.uint8)
bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(color, mask, (60, 60, w - 120, h - 60), bgd, fgd, 6, cv2.GC_INIT_WITH_RECT)
fg = np.where((mask == 1) | (mask == 3), 255, 0).astype(np.uint8)
fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(fg)
fg = np.where(lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]), 255, 0).astype(np.uint8)
cv2.imwrite('fg.png', fg)
g = cv2.createCLAHE(2.0, (8, 8)).apply(src)
g = cv2.bilateralFilter(g, 9, 40, 9)
cv2.imwrite('g.png', g)

def path_d(bitmap, turd=6, alpha=1.0):
    bm = potrace.Bitmap(~bitmap.astype(bool))  # potracer fills values below blacklevel
    plist = bm.trace(turdsize=turd, alphamax=alpha, opttolerance=0.3)
    out = []
    for curve in plist:
        s = curve.start_point
        d = [f"M{s.x:.1f} {s.y:.1f}"]
        for seg in curve.segments:
            if seg.is_corner:
                d.append(f"L{seg.c.x:.1f} {seg.c.y:.1f}L{seg.end_point.x:.1f} {seg.end_point.y:.1f}")
            else:
                d.append(f"C{seg.c1.x:.1f} {seg.c1.y:.1f} {seg.c2.x:.1f} {seg.c2.y:.1f} {seg.end_point.x:.1f} {seg.end_point.y:.1f}")
        out.append("".join(d) + "Z")
    return "".join(out)

inside = fg > 0
layers = {"silhouette": path_d(inside, 40)}
for name, t in (("dark", 70), ("mid", 115), ("light", 160)):
    layers[name] = path_d((g < t) & inside, 10)
# Stencil with a face-aware threshold: lower inside the face so the eyes stay eyes, higher in the hair.
yy, xx = np.mgrid[0:h, 0:w]
d = np.sqrt(((xx - 328) / 105.0) ** 2 + ((yy - 325) / 125.0) ** 2)
t = np.clip(72 + (d - 0.8) * 120, 72, 122)
dm = np.sqrt(((xx - 320) / 62.0) ** 2 + ((yy - 381) / 26.0) ** 2)  # mouth: keep lips and teeth readable
t = np.where(dm < 1, np.maximum(t, 100), t)
layers["stencil"] = path_d((g < t) & inside, 10)
# edge lines for a line-art version
e = cv2.Canny(cv2.GaussianBlur(g, (5, 5), 0), 40, 110)
e = cv2.dilate(e, np.ones((2, 2), np.uint8)) > 0
layers["edges"] = path_d(e & inside, 14)
layers["size"] = [w, h]
json.dump(layers, open('layers.json', 'w'))
print({k: len(v) for k, v in layers.items() if k != 'size'})
