# Round 1

Line numbers refer to `index.html`. The table quotes the changed phrases. Photo edits apply to both captions and alt text unless marked otherwise.

| Line | Before | After | Why |
| --- | --- | --- | --- |
| 73 | On every stage | On stage | Drop the sweeping “every.” |
| 73 | Stretch, Impact and more | Stretch and Impact | Name the events shown. |
| 74 | hosting Impact 2022 on stage, yellow Impact shirt | on stage in her yellow Impact shirt, hosting Impact 2022 | Connect the shirt to Médea. |
| 74 | on the main stage, wide shot under the giant craft letters | Wide shot of Médea hosting Craft 2023 under the giant craft letters on the main stage | Turn camera notes into a caption. |
| 74, 499, alt only | Compass AI `&amp;` Tech Summit | Compass AI & Tech Summit | Fix the literal entity in both accessible names. |
| 92 | at just two conferences | at two conferences | The numbers make the comparison. |
| 102 | Open a year for each conference’s counts. | Select a year to see the numbers for each conference. | Give a clearer instruction. |
| 109 | Craft has published 2,000+ attendees … and Compass 1,300+ | Craft has reported 2,000+ attendees … Compass reported 1,300+ | Give each figure a clear source. |
| 131 | Before that came UX, data and product, and before those, Craft … | We started in 2013 … Then we added Craft … We had one session on AI and machine learning in 2016 and 97 in 2026. | Tell it in order. |
| 163, `tools/companies.py` | From the companies you know | Speakers by company | Avoid guessing which brands readers know. Updated the generator’s description too. |
| 163, `tools/companies.py` | the AI labs, Big Tech and the best-known scale-ups came to Budapest to speak. Most recent first … | AI labs, Big Tech and scale-ups spoke in Budapest. We grouped speakers by the company they listed at the time, most recent first. | Cut the sales pitch and explain the grouping. |
| 193 | Google includes … Meta includes … Amazon includes … | We counted DeepMind and YouTube under Google, Facebook under Meta and AWS under Amazon. | Explain the counting rule in Médea’s voice. |
| 196 | Some of the names | A few of our speakers | Say who’s listed. |
| 196 | A few of the people who spoke on our stages, and what they are known for. | What they’re known for and what they talked about. | Point to the talks without repeating the heading. |
| 242 | when we joined forces with … Together, we put on | We worked with … to put on | Cut the partnership cliché. |
| 243 | MLOC.JS brought developers together … RAMP took on the other side … How do you build …? | At MLOC.JS in February, developers talked … RAMP in July was about building a backend … | Keep the problem and lose the rhetorical setup. |
| 262 | became an early home … opened the doors | We held MLOC.JS … we were at Bálna Budapest, where Prezi and Ustream put on … | Give the venues directly. |
| 276 | people designing the user experience. Crunch brought together the people working with data. | people who designed user experiences, and Crunch was for people who worked with data. | Say who each event was for. |
| 318 | the lineup included … Over at Crunch … was speaking | Val Head and Léonie Watson spoke at Amuse, and Charles Smith from Netflix spoke at Crunch. | Put the speakers first. |
| 339 | to the bill … Impact put product management on the program | at the railway park. Impact was about product management | Drop the showbiz phrasing. |
| 359 | we brought artificial intelligence and machine learning to Uránia … The workshops took place … | we held the first Reinforce … We started with workshops at Ericsson House, then moved to Uránia … | Follow the actual order of venues. |
| 382 | Then COVID-19 changed the calendar. We postponed | Because of COVID-19, we postponed | Go straight to what changed. |
| 382 | hackathon, and in December, we brought Stretch back for a second edition | hackathon. In December we held Stretch again | Separate the two events. |
| 394 | also made their online debuts | We also held CraftHack and Hack&Heal online for the first time. | Cut the launch language. |
| 395 | We closed the year with an online Stretch in December. | We held Stretch online in December. | December already says when. |
| 399 | a winner check | a prize check | Use idiomatic English. |
| 407 | Craft returned … complete with rides on the miniature train | we were back … miniature train rides and all | Keep the train and lose the brochure tone. |
| 415 | Crunch opened … the Amuse talks rounded out the week | We opened Crunch … we finished the week with the Amuse talks | Give the team the verbs. |
| 420 | Médea on the Stretch 2022 stage, wide shot with … | Wide shot of Médea on the Stretch 2022 stage with … | Fold in the camera note. |
| 420 | Hack&Heal 2022 organizer team … Médea in the middle | The Hack&Heal 2022 organizers … with Médea in the middle | Smooth the caption and fix both double-escaped ampersands in the alt text. |
| 428 | That fall we brought five conferences together in a single event. | Removed | The next paragraph gives the dates, all five names and the new event. |
| 445 | Médea hosting Craft 2023, close-up in … the C letter behind | Close-up of Médea hosting Craft 2023 in … the letter C behind her | Clearer description of the photo. |
| 460 | funfair | carnival | American usage. |
| 467 | From the workshop to the main stage | Workshops and the main stage | Drop the stock opening. |
| 468 | Craft’s workshops gave way to … on the bill | we started Craft with workshops. Then came two days of talks at the railway museum with … | Say what happened in order. |
| 495 | we opened … Compass reported 1,300+ attendees under its glass roof | we held … under the glass roof of Eiffel Art Studios … Compass reported 1,300+ attendees | Attach the roof to the venue and avoid a two-day opening. |
| 499 | Craft 2026 crew group photo in the hexagon arch … Médea in the group | Médea with the Craft 2026 crew in the hexagonal arch | Cut the repeated “group.” |
| 531 | Amuse and Crunch debut | Our first Amuse and Crunch | Use the team’s voice. |
| 538 | A hybrid return | Craft in person and online | Spell out the choice. |
| 541 | Compass returns to the stage | Compass returns as the AI & Data Summit | Say how Compass came back. |

## Suggestions for read-only files

- In `tools/map/render.py`, replace “The most came from …” with “The United States had the most speakers, followed by Hungary and the United Kingdom.” Keep the three country names dynamic.
- In `map.js`, “First appearance in” would make the year clearer than “since,” which suggests continuous participation.
- Keep the labels in `numbers.js` and `essay.js`. They already describe the chart or action directly.

## Deliberately left alone

- The cover introduction was being edited concurrently. I left it intact. “Grew CraftHub” would sound more conversational than “scaled CraftHub.”
- “With flair” beside the heart reads as a personal aside. “Back on the rails” fits the actual railway park.
- “Presented at” in `tools/names.py` introduces a talk title. The repeated format helps readers scan the list.
- “Reported” keeps the attendance figures tied to their sources. “Listed editions” describes what the chart counts.
- “Theatre” and “Labour” belong to proper names. The wording on the Craft 2025 screen is a quote.
