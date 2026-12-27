# Round 2

The table quotes the changed text in `index.html`. The cover photo appears twice.

| Where | Before | After | Why |
| --- | --- | --- | --- |
| Cover and 2026, alt | A packed hall facing the Craft stage, with the craft letters and orange flower set | A hall full of people facing the Craft stage with its orange flower and craft letters | The people face the stage. |
| Cover | 17 speakers, and then scaled CraftHub to 1,300+ speakers and 30,000+ attendees by 2026. | 17 speakers. By 2026, we’d hosted 1,300+ speakers and 30,000+ attendees at our conferences. | Trade startup jargon for what Médea and her team did. |
| Companies | ThoughtWorks topped the list with 31 appearances. | We counted 31 appearances by speakers from ThoughtWorks, the most for any company. | Keep the ranking in Médea’s voice. |
| 2015 | Two openings in October | Two new conferences in October | Say what opened. |
| 2021 | On May 27, we opened the first online Craft, with sessions running into June. | Our first online Craft started on May 27, and the sessions ran into June. | Give the dates without the formal opening. |
| 2022 | CraftHack and Hack&Heal went hybrid too. | We gave CraftHack and Hack&Heal participants the same choice. | Refer back to the choice of attending in person or online. |
| 2022, alt | Two attendees laughing together with a laptop | Two attendees laughing together, one with a laptop | Clarify who has the laptop. |
| 2023 | Five become Compass | Five conferences become Compass | Say what the five were. |
| 2023 | Stretch, Reinforce, Amuse, Crunch and Impact merged into | we combined Stretch, Reinforce, Amuse, Crunch and Impact into | Let Médea describe the decision. |
| 2023 | Engineering leadership, AI, UX, data and product management now shared one program. | The program covered engineering leadership, AI, UX, data and product management. | Describe what was on the program directly. |
| 2023, alt | Smiling faces in the Compass audience | People smiling in the Compass audience | Drop the stock phrase “smiling faces.” |
| 2024 | A decade after Bálna Budapest, we held the tenth Craft at the railway museum. | We held our tenth Craft at the railway museum, a decade after the first one at Bálna Budapest. | Name the event that took place at Bálna Budapest. |
| 2025 | We gave each subject a day of its own, AI on November 12 and data on November 13. | We spent November 12 on AI and November 13 on data. | The dates already show each topic had its own day. |
| Timeline heading | Explore | Timeline | Match the button that opens the dialog. |
| 2017 timeline | Two more conferences move in | Amuse and Crunch move to the railway park | Make the link clear on its own. |
| 2019 timeline | Reinforce opens at Uránia | Our first Reinforce talks at Uránia | The workshops came first at Ericsson House. |

## Suggestions for read-only files

- `tools/map/render.py` · Replace “The most came from …” with “The United States had the most speakers, followed by Hungary and the United Kingdom.” Keep the names dynamic. Shorten the map note to “Select a shaded country to see who spoke.”
- `map.js` · Use “first appearance in” for the earliest year and “Speaker” for a country with one speaker. “Some of the speakers” sounds odd above one name.
- `numbers.js` · Use “Stretch 2020 (online)” in the chart tooltip so readers don’t see the internal “2020-online” label.
- `essay.js` · Keep “Enlarge photo” and the cover labels. They already describe the action and the event.

## Deliberately left alone

- “Come meet the people who built CraftHub with me!” is a personal invitation that fits the photos and the team link.
- The two lists in `tools/companies.py` identify roles and company types. Cutting one would lose information. The repeated “Presented at” in `tools/names.py` helps readers scan the talks.
- “Powered by Bosch” reads like sponsor copy but appears as part of the event name. “Theatre” and “Labour” also belong to names.
