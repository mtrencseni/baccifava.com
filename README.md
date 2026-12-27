# baccifava.com

Source of [baccifava.com](https://baccifava.com), Médea Baccifava's personal site about the CraftHub
conferences in Budapest (MLOC.JS, RAMP, Craft, Stretch, Amuse, Crunch, Impact, Reinforce, Compass),
2013 to today. English at `/`, Hungarian at `/hu/`.

It is a static site: plain HTML, CSS and JavaScript, no framework and no build step for the page itself.
A few Python scripts generate the data-heavy parts of `index.html` and the Hungarian page.

## Layout

| Path | What it is |
|---|---|
| `index.html` | The English page. |
| `hu/index.html` | The Hungarian page. Generated from `index.html` by `tools/make_hu.py`; don't edit by hand. |
| `style.css` | All styles, light and dark themes. |
| `essay.js` | Cover slideshow, photo viewer, dialogs. |
| `numbers.js` | The "By the numbers" charts and the topic table. |
| `map.js` | Hover and tap cards on the world map, Speakers / Companies switch. |
| `theme.js` | System / light / dark switch (default: dark). |
| `logo.svg` | The MB monogram (favicon). The header uses the same shape as an inline `<symbol>`. |
| `shared/` | Photos, Médea's photos, speaker portraits, conference logos, flags. |
| `fonts/` | Caveat (SIL Open Font License), used for the hand-written notes. |
| `data/` | The research data the generators read: speakers, editions, topics, countries, companies. |
| `tools/` | Generators, deploy script and design drafts (see below). |

## Generated sections

Parts of `index.html` are rewritten by scripts. Edit the script, not the generated HTML, then rerun it:

| Script | Rewrites |
|---|---|
| `tools/map/render.py` | The world map, between `<!-- worldmap:begin -->` and `<!-- worldmap:end -->`. Needs `pycountry`. |
| `tools/companies.py` | "Speakers by company", between `<!-- companies:begin -->` and `<!-- companies:end -->`. |
| `tools/names.py` | "A few of our speakers": talk titles, dates and portraits. |
| `tools/bar_logos.py` | Logos in the "Speaker appearances by company" chart. |
| `tools/make_hu.py` | `hu/index.html`, by exact text replacement from `index.html`. It ends with a check that lists any text still in English. |

A full rebuild:

```sh
python3 -m venv .venv && .venv/bin/pip install pycountry
.venv/bin/python tools/map/render.py
python3 tools/companies.py
python3 tools/names.py
python3 tools/bar_logos.py
python3 tools/make_hu.py      # any "EN?" line is a string that still needs a Hungarian translation
```

When you change English text in `index.html`, add the Hungarian translation to `tools/make_hu.py` and
rerun it.

## Checking

`tools/imgcheck.html?page=&w=1440` (served from the site root, e.g. `python3 -m http.server`) loads the
page at a given width and lists any image shown larger than its natural size. Photos must never be
blown up.

## Deploying

`tools/deploy.sh` copies the site to `/var/www/baccifava.com` on the server (with `rsync --delete`, so the
live folder matches this repo) and stamps the CSS and JS links with a content hash so browsers pick up
changes.

## Credits

- Event photos: CraftHub (Flickr and conference sites); Prezi's office photo from the Prezi press kit.
- Speaker portraits: the conference speaker pages.
- Company logos: [Simple Icons](https://simpleicons.org) (CC0).
- Flags: [flag-icons](https://github.com/lipis/flag-icons) (MIT).
- World map: [world-atlas](https://github.com/topojson/world-atlas), Natural Earth (public domain).
- Font: [Caveat](https://fonts.google.com/specimen/Caveat) (SIL Open Font License).
