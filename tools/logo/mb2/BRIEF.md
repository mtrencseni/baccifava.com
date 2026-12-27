# Brief: a Roman "MB" monogram for baccifava.com (round 2)

baccifava.com is the personal site of Médea Baccifava, co-founder of CraftHub (Budapest's Craft and
Compass tech conferences). She is Italian. The logo sits top left next to her name ("Médea Baccifava"),
at about 40-88 px tall, and is also the browser-tab icon (16-32 px). The site palette is pastel sky blue
(page #F3FDFD, text #14303F, accent #2F7FC4; dark mode #0D1F2B), with light and dark modes.

Round 1 produced modern geometric/monoline MB marks; the owner rejected all of them: too generic, and
not her. This round must be **Roman**: rooted in Italian/Roman letterforms. Look at `references.jpeg`
in this folder (open it with your image-reading ability): a mood board of Roman lettering and type:
Trajan-style inscriptional capitals (the Trajan column), Bembo, Jenson and Old Style Roman, classical
proportions, Roman numerals, calligraphic Roman capitals, carved-stone feel.

Design **5 distinct MB monograms in that spirit**. Ideas to explore (pick your own five, all different):
inscriptional capitals with true Trajan proportions, flared stems and bracketed serifs; a carved
ligature where M and B share a stem; Renaissance/Bembo elegance; an interpunct between the letters
(M·B), as on Roman inscriptions; a laurel or tablet frame only if it stays simple and readable;
a calligraphic swash B; Roman-numeral-like construction. Classical, elegant, confident, a little
personal. No modern geometric sans, no clip-art Roman kitsch (no columns, no helmets, no gold effects).

Each one must:
- be a single color: every shape `fill="currentColor"` (or `stroke="currentColor"`), transparent
  background, so the site can color it for any background (light, dark, pastel blue, over a photo);
- be pure vector paths drawn by you (no <text>, no fonts, no raster images), a square viewBox
  (e.g. `0 0 100 100`), clean path data, optically centered;
- read clearly as "MB" at 32 px and look refined at 88 px+. Serifs and contrast must survive at 32 px
  (don't make hairlines so thin they vanish).

Write `mb-1.svg` ... `mb-5.svg` here (each a standalone `<svg xmlns="http://www.w3.org/2000/svg" viewBox="...">`),
plus `NOTES.md` with one line per logo (name and idea). Render your SVGs to PNG (python/PIL, cairosvg if
available, or a headless browser) and look at them; fix anything that doesn't read as a refined Roman MB.
Work only in this folder.
