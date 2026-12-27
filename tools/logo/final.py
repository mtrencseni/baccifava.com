# The chosen logo: the seal without text, one color on a transparent background.
# Writes logo.svg (favicon, fixed blue) and prints the <symbol> body used inline in index.html (currentColor).
import json
L = json.load(open('tools/logo/layers.json'))
r_out, r_in, r_face = 196, 176, 162
s = r_face / 235
inner = (f"<clipPath id='logo-clip'><circle cx='200' cy='200' r='{r_face}'/></clipPath>"
         f"<path d='M200 {200-r_out}a{r_out} {r_out} 0 1 0 0.01 0zM200 {200-r_in}a{r_in} {r_in} 0 1 0 0.01 0z' fill-rule='evenodd'/>"
         f"<g clip-path='url(#logo-clip)'><path transform='translate({200-336*s:.2f} {200-318*s:.2f}) scale({s:.4f})' fill-rule='evenodd' d='{L['stencil']}'/></g>")
open('logo.svg', 'w').write(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 400' fill='#2f7fc4'>{inner}</svg>\n")
open('tools/logo/symbol.txt', 'w').write(f'<symbol id="logo" viewBox="0 0 400 400" fill="currentColor">{inner}</symbol>')
