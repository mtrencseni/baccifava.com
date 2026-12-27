# Round 3

Changed wording in `index.html`. The table quotes the affected phrases.

| Where | Before | After | Why |
| --- | --- | --- | --- |
| Page description | building a family of tech conferences in Budapest, from MLOC.JS and RAMP at Prezi in 2013 to Craft and Compass | organizing tech conferences in Budapest, including MLOC.JS and RAMP with the Prezi team in 2013 and Craft and Compass today | Drop the “family” metaphor and name the team. |
| Attendance note | the organizer’s figure | the organizer’s attendance count | Say what the link leads to. |
| 2013 alt | Prezi’s Budapest office: long rows of desks and plants under a white vaulted ceiling with tall arched windows | Prezi’s Budapest office has tall arched windows, a white vaulted ceiling and long rows of desks and plants | The windows belong to the office. |
| 2013 caption | Prezi’s office in Budapest, where our first conferences began | Prezi’s Budapest office, where I helped plan our first conferences | Distinguish the office from the venue. |
| 2014 | our first conference on the craft of building software | the first Craft, our conference on software development | Give the conference its name. |
| 2014 | were among our first speakers | spoke at Craft | Make clear which event the three spoke at. |
| 2018 | Impact was about product management, and Marty Cagan and Casey Winters were among the speakers. | Marty Cagan and Casey Winters spoke at Impact, our conference on product management. | Vary the repeated speaker introduction. |
| 2020 | We became an independent company, a spin-off of | We set it up as an independent spin-off of | Keep the founders as the subject. |
| 2024 | put on two smaller events instead, an AI session in October and a UX session in November | held two smaller sessions instead, one on AI in October and one on UX in November | Name the format once. |
| 2026 | We held this year’s Craft talks on June 4 and 5 at the Hungarian Railway Museum, with a reported 2,000+ attendees. | Craft reported 2,000+ attendees this year. We held the talks on June 4 and 5 at the Hungarian Railway Museum. | Say who reported attendance. |
| 2026 alt | A speaker in a red hat projected on the screen at Craft | The screen at Craft shows a speaker in a red hat | Clarify what’s on the screen. |
| 2026 | a former railway works | a former railroad workshop | Use American phrasing. |
| 2013 timeline | Our first conferences at Prezi | Planning our first conferences at Prezi | The first two took place at Design Terminal. |
| About | and our head of relationships | and head of relationships | Drop the awkward switch from “I” to “our.” |
| About | I was part of the team at Prezi that organized MLOC.JS in Budapest in 2013. | As part of the Prezi team, I helped organize MLOC.JS in Budapest in 2013. | Say what Médea did. |
| About | When I say “we” in this essay, I mean the team that’s been building these conferences with me | When I say “we” here, I mean the team that’s put on these conferences with me | Make the aside more conversational. |

## Suggestions for read-only files

- `tools/map/render.py` · “Our speakers worked for {n} companies headquartered in {k} countries” avoids assuming employers sent them. In company view, describe the shading as “Number of companies headquartered in each country.”
- `map.js` · Change “Top companies” to “Companies by speaker appearances.” Use “1 speaker appearance” for a single appearance and “first appearance in” for the earliest year.
- `numbers.js` · In tooltips, show “Stretch 2020 (online)” in place of “Stretch 2020-online.”
- `essay.js` · Keep “Enlarge photo” and the event labels. They’re clear as written.

## Deliberately left alone

- “AI at the movies” fits the talks at Uránia. “From one user to 100 million” describes the actual scaling problem.
- The generated map still says “The most came from.” The revised template already names the country with the most speakers, ready for the next map build.
- The lists in `tools/companies.py` distinguish jobs from employers. “Presented at” in `tools/names.py` makes the talk entries easy to scan.
- “Theatre” and “Labour” are parts of proper names. “Crafting the future of software delivery” quotes the screen.
