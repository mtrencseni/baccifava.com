# Review round {{N}} of 3: find and fix text that sounds like AI slop

This folder is baccifava.com, the personal site of Médea Baccifava, co-founder of CraftHub (Budapest
tech conferences, 2013 to today). The main page is `index.html`, written mostly in her first-person
voice ("we", "I"). The owner wants every line to sound like a real person wrote it: warm, plain,
confident, specific. {{PREV}}

Read all visible English text in `index.html` (headings, paragraphs, captions, chart labels and notes,
alt text, aria-labels, dialog text, list items), plus the English text templates in
`tools/companies.py`, `tools/names.py`, `tools/map/render.py` and the English strings in `map.js`,
`numbers.js`, `essay.js`.

Flag anything that reads like AI-generated filler, for example:
- stock phrases and empty intensifiers ("a testament to", "vibrant", "seamless", "journey", "elevate",
  "delve", "tapestry", "in today's fast-paced world", "more than just", "not just X but Y",
  "from X to Y" used as a flourish, "whether you're...", "the heart of", "truly", "game-changer");
- mannered rhythm: triplets for their own sake, "X. Y. Z." fragments, colon-then-reveal sentences,
  rhetorical questions, tidy summary sentences that restate the paragraph;
- vague claims with no fact behind them, and hedges or disclaimers (the owner removed all of these;
  don't add any);
- anything that sounds like marketing copy or a press release instead of Médea talking;
- em dashes (banned), British spelling (use American), "load-bearing".

Then FIX them directly in `index.html` with minimal, surgical edits: plainer, more concrete wording in
her voice. Rules:
- Never change facts, numbers, names, dates, talk titles, quotes, links, ids, classes or markup
  structure. Don't add new claims. Don't remove sections. Keep "[Médea: ...]" placeholders.
- Text inside `<!-- companies:begin -->...<!-- companies:end -->` and `<!-- worldmap:begin -->...end`
  and the `<ul class="names">` list is generated: change wording there by editing the template strings
  in `tools/companies.py` / `tools/names.py` and re-running `python3 tools/companies.py` /
  `python3 tools/names.py`. For `tools/map/render.py`, `map.js`, `numbers.js` and `essay.js`, do NOT
  edit (another agent is working in them); list suggestions for them in your report instead.
- Don't touch `hu/`, `tools/make_hu.py`, `style.css`, or anything outside this folder.
- Be selective: fix what a sharp human editor would fix, leave what already sounds natural.

Write `tools/review/round-{{N}}.md`: a table of every change (before → after → why), then a short list
of suggestions for the files you weren't allowed to edit, then anything you flagged but deliberately
left alone and why. Keep it concise.
