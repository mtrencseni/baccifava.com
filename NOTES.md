# How we built CraftHub

## Round 2

Médea welcomes visitors beside her framed founders portrait. The railway hall cover, cover controls, 15 year chapters, sticky ruler, photo index and viewer remain. The portrait opens About with the current CraftHub team photo.

The 50 indexed photos include four new high-confidence images of Médea with the Stretch Online and Hack&Heal teams, presenting the 2022 grand prize and with participants. The 2020 and 2021 team images use archive dates inferred in the manifest. The only possible family photo is medium confidence and the child is unidentified, so I left it out.

Small venue images sit beside the text at their original aspect ratios. The index and viewer inherit the size limits from the photo dimensions. The cover rotation uses only photos at least 1,920 pixels wide. This draft uses the five original conference logos in the Compass chapter and no separate Compass/CraftHub lockup.

## Reading the numbers

Open index.html directly with the shared folder alongside this folder. No build step or external libraries are needed. The header and timeline menu link to both new sections. Each chapter count opens that year’s conference breakdown. The speaker selection links back to the story.

- numbers.js contains a compact snapshot of editions.json and eight primary topic series from topics.json. Keep conference and edition as the key. Stretch 2020 and 2020-online are separate programs, confirmed by the newer dataset. Compass counts full summits only, including the five merged tracks once in 2023.
- The 50 listed editions cover 10 conferences in 14 calendar years through 2026. Totals include the announced MLOC.JS 2015 lineup, the one incomplete record. Whether it ran remains unconfirmed. The 2027 announcement contributes no counts.
- Chapter and chart figures count a speaker once per edition. The 1,372 distinct speakers are an estimate based on name matching across 1,792 appearances. The archive has 1,591 talks including keynotes and panels, plus a separate count of 246 workshops and masterclasses. Some titles are missing. Craft 2018 lists 16 people without sessions. Craft 2023 lists 89 speakers on the roster and 96 on the homepage. The chart follows the roster.
- The nine attendance rows link to their published sources. The headline belongs to Craft 2026. The Compass 2025 figure was advertised in advance. No cumulative attendance is inferred.
- The heatmap uses title keywords and conference themes, so tags are approximate. It splits into two seven-year tables on phones.
- The 14 featured speakers are a selection from heavy_hitters.json, checked against speakers.csv. Company bars count appearances using the affiliation at the time. Only 1,638 appearances list a company.

## Next

Replace the single marked 2014 prompt with Médea’s opening-day memory. Ask her for dated photos from the early years and a confirmed photo with Adrian. Look for a post-event source for MLOC.JS 2015 and additional published attendance figures. Refresh the static chapter counts, charts and speaker selection together when the archive changes.
