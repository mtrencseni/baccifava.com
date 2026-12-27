# Brief: an "MB" monogram logo for baccifava.com

baccifava.com is the personal site of Médea Baccifava, co-founder of CraftHub, the company behind
Budapest's Craft and Compass tech conferences. The logo sits in the top-left corner next to her name
("Médea Baccifava" in bold Helvetica Neue), at about 40-88 px tall, and is also the browser-tab icon
(16-32 px). The site's palette is pastel sky blue: background #F3FDFD (light) / #0D1F2B (dark),
text #14303F, accent #2F7FC4, pastel tints #D4FAFA #C3EEFA #AFD5F0 #9DCAEB. It has light and dark modes.

Design **5 distinct monogram logos made only of the letters M and B**. No portrait, no other text,
no extra symbols beyond what the letterforms need. Each one must:
- be a single color: every shape uses `fill="currentColor"` (or `stroke="currentColor"`), no other
  colors, transparent background, so the site can color it per theme and it works on any background
  (light, dark, pastel blue, or over a photo);
- be pure vector paths drawn by you (no <text>, no fonts, no raster images), a square viewBox
  (e.g. `0 0 100 100`), compact clean path data, optically centered;
- read clearly as "MB" at 32 px and look refined at 88 px: confident, elegant, personal, with a
  clear idea (ligature, shared stroke, interlock, negative space, stencil, rounded geometric,
  high-contrast serif, etc.). Make the five genuinely different from each other, not variations
  of one shape. Avoid clichés like a plain letter in a circle unless it has a real idea.

Write them as `mb-1.svg` ... `mb-5.svg` in the current folder (each a standalone
`<svg xmlns="http://www.w3.org/2000/svg" viewBox="...">`), plus `NOTES.md` with one line per logo:
its name and idea. Check your own work visually if you can (e.g. render with python/PIL or a
headless browser), and fix anything that doesn't read as MB. Work only in this folder.
