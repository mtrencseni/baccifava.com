#!/usr/bin/env python3
"""Build hu/index.html from index.html by exact, counted replacements."""
import sys, re, os
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "index.html")
DST = os.path.join(ROOT, "hu", "index.html")
T = " "  # narrow no-break space (Hungarian thousands separator)

t = open(SRC, encoding="utf-8").read()

MISSING = []
def rep(old, new, n=1):
    """Replace every occurrence; index.html is still changing, so a miss is a warning."""
    global t
    c = t.count(old)
    if c == 0:
        MISSING.append(old[:90])
    t = t.replace(old, new)

def art(word):
    """Hungarian definite article: 'Az' before a vowel sound, else 'A'."""
    return 'Az' if word[:1].upper() in 'AÁEÉIÍOÓÖŐUÚÜŰ' else 'A'
BAN = ['ban', 'ben', 'ben', 'ban', 'ben', 'ben', 'ban', 'ben', 'ban', 'ben']  # 2020-ban, 2021-ben ...

# ---- head, paths, language ----
rep('<html lang="en">', '<html lang="hu">')
rep('<title>Médea Baccifava · Events for humans</title>',
    '<title>Médea Baccifava · Események, embereknek</title>')
rep('content="Médea Baccifava’s photo essay on building a family of tech conferences in Budapest, from MLOC.JS and RAMP at Prezi in 2013 to Craft and Compass."',
    'content="Médea Baccifava fotóesszéje arról, hogyan építettünk fel egy tech konferenciacsaládot Budapesten, a Prezinél 2013-ban indult MLOC.JS-től és RAMP-tól a Craftig és a Compassig."')
rep('<div class="lang" role="group" aria-label="Language"><a href="hu/" hreflang="hu" lang="hu" title="Magyar">HU</a><a href="./" hreflang="en" aria-current="true" title="English">EN</a></div>',
    '<div class="lang" role="group" aria-label="Nyelv"><a href="./" hreflang="hu" aria-current="true" title="Magyar">HU</a><a href="../" hreflang="en" lang="en" title="English">EN</a></div>')

# Every relative URL moves one level up (the language toggle above is already final).
t = re.sub(r'\b(src|href)="(?![a-z]+:|#|\.\.?/|/)([^"]+)"', r'\1="../\2"', t)
# ---- masthead ----
rep('>Skip to the story<', '>Ugrás a történethez<')
rep('<nav aria-label="Main">', '<nav aria-label="Főmenü">')
rep('<a href="#numbers">By the numbers</a>', '<a href="#numbers">Számokban</a>', 2)
rep('<a href="#speakers">Speakers</a>', '<a href="#speakers">Előadók</a>', 2)
rep('href="#y2013">The story</a>', 'href="#y2013">A történet</a>')
rep('<button data-open="about">About</button>', '<button data-open="about">Rólam</button>', 2)
rep('<span class="long">Photo index</span><span class="short">Photos</span>',
    '<span class="long">Fotógaléria</span><span class="short">Fotók</span>')
rep('aria-label="Open navigation and timeline"', 'aria-label="Navigáció és idővonal megnyitása"')
rep('role="radiogroup" aria-label="Color theme"', 'role="radiogroup" aria-label="Színtéma"')
rep('role="radiogroup" aria-label="Color theme (menu)"', 'role="radiogroup" aria-label="Színtéma (menü)"')
rep('aria-label="System" title="System"', 'aria-label="Rendszer" title="Rendszer"', 2)
rep('aria-label="Light" title="Light"', 'aria-label="Világos" title="Világos"', 2)
rep('aria-label="Dark" title="Dark"', 'aria-label="Sötét" title="Sötét"', 2)

# ---- cover ----
rep('alt="A view across the audience toward the brightly lit Craft stage"',
    'alt="Kilátás a közönség fölött a ragyogóan kivilágított Craft-színpad felé"', 2)
rep('<p class="label">Budapest, Hungary <span>/</span> 2013–2027</p>',
    '<p class="label">Budapest <span>/</span> 2013–2027</p>')
rep('<p class="cta-title" id="cta-title">I want to meet you!</p>', '<p class="cta-title" id="cta-title">Találkozzunk!</p>')
rep('<small>Budapest</small>', '<small>Budapest</small>')
rep('<h1 id="title">I build<br>events for<br><span>humans<svg', '<h1 id="title">Események,<br><span>embereknek<svg')
rep('<p class="dek">Hi, I’m Médea. I helped organize our first JavaScript conference in Budapest in 2013. Come meet the people who built CraftHub with me.</p>',
    '<p class="dek">Szia, Médea vagyok. 2013-ban segítettem megszervezni az első budapesti JavaScript-konferenciánkat. Gyere, ismerd meg azokat, akikkel együtt építettük fel a CraftHubot.</p>')
rep('aria-label="About Médea Baccifava, co-founder of CraftHub"', 'aria-label="Bemutatkozás: Médea Baccifava, a CraftHub társalapítója"')
rep('alt="Médea Baccifava smiling"', 'alt="A mosolygó Médea Baccifava"')
rep('<strong>Médea Baccifava</strong>Co-founder of CraftHub</span>', '<strong>Médea Baccifava</strong>A CraftHub társalapítója</span>')
rep('aria-label="Fourteen years in numbers"', 'aria-label="Tizennégy év számokban"')
rep('<span>Fourteen years in numbers</span>', '<span>Tizennégy év számokban</span>')
rep('aria-label="View cover photo"', 'aria-label="Borítókép megnyitása"')
rep('aria-label="Previous cover photo"', 'aria-label="Előző borítókép"')
rep('aria-label="Next cover photo"', 'aria-label="Következő borítókép"')

# ---- numbers ----
rep('<p class="label">The programs <span>/</span> 2013–2026</p>', '<p class="label">A programok <span>/</span> 2013–2026</p>')
rep('<h2 id="numbers-title">By the numbers</h2>', '<h2 id="numbers-title">Számokban</h2>')
rep('</svg>Attendees at <span>Craft 2026</span></dt><dd>2,000+</dd>', f'</svg>Résztvevők <span>a Craft 2026-on</span></dt><dd>2{T}000+</dd>')
rep('</svg>Speakers</dt><dd>1,372</dd>', f'</svg>Előadók</dt><dd>1{T}372</dd>')
rep('</svg>Talks</dt><dd>1,591</dd>', f'</svg>Előadások</dt><dd>1{T}591</dd>')
rep('</svg>Workshops</dt>', '</svg>Workshopok</dt>')
rep('</svg>Listed editions</dt>', '</svg>Listázott alkalmak</dt>')
rep('</svg>Conferences</dt>', '</svg>Konferenciák</dt>')
rep('</svg>Years</dt>', '</svg>Évek</dt>')
rep('<p class="note">The totals include the unconfirmed MLOC.JS 2015 program. We matched speakers by name, so the speaker count is approximate. Craft published its own attendance figure.</p>',
    '<p class="note">Az összesítés a meg nem erősített MLOC.JS 2015 programot is tartalmazza. Az előadókat név alapján párosítottuk, ezért az előadók száma közelítő. A résztvevőszámot a Craft maga tette közzé.</p>')

rep('<h3 id="program-title">On the program</h3>', '<h3 id="program-title">A programban</h3>')
rep('<p>In 2026 we ran 155 talks at just two conferences, up from 43 talks at three in 2013. Our busiest year for speakers was 2021, with 177 appearances across six conferences.</p>',
    '<p>2026-ban mindössze két konferencián 155 előadást tartottunk, míg 2013-ban hármon 43-at. Előadók szempontjából 2021 volt a legsűrűbb évünk: hat konferencián 177 előadói fellépéssel.</p>')
rep('aria-label="Compare programs by"', 'aria-label="Programok összevetése"')
rep('data-metric="speakers">Speakers</button>', 'data-metric="speakers">Előadók</button>')
rep('data-metric="talks">Talks</button>', 'data-metric="talks">Előadások</button>')
rep('aria-live="polite">Speaker appearances by year</p>', 'aria-live="polite">Előadói fellépések évenként</p>')
rep('<p class="note">Open a year for each conference’s counts. Each person counts once per edition. Talks include keynotes and panels. Workshops are separate.</p>',
    '<p class="note">Nyiss le egy évet, hogy lásd a konferenciánkénti számokat. Mindenki alkalmanként egyszer számít. Az előadásokba a keynote-ok és a panelbeszélgetések is beletartoznak. A workshopokat külön számoljuk.</p>')
rep('<p class="note">MLOC.JS 2015 has a lineup, but we can’t confirm the event took place. Craft’s 2018 program lists 16 speakers without sessions. For 2023, we counted 89 speakers on the Craft roster, though its homepage lists 96. Compass totals cover full summits only.</p>',
    '<p class="note">Az MLOC.JS 2015-nek van előadói listája, de nem tudjuk megerősíteni, hogy a rendezvény meg is valósult. A Craft 2018-as programjában 16 olyan előadó szerepel, akinek nincs feltüntetve előadása. 2023-ra a Craft előadói névsorában 89 előadót számoltunk, bár a honlapja 96-ot sorol fel. A Compass számai csak a teljes summitokat tartalmazzák.</p>')

rep('<h3 id="attendance-title">In the audience</h3>', '<h3 id="attendance-title">A nézőtéren</h3>')
rep('<p>Craft has published 2,000+ attendees every year since 2024, and Compass 1,300+ in 2026. The first Stretch, in 2013, had almost 300.</p>',
    f'<p>A Craft 2024 óta minden évben 2{T}000+ résztvevőről számolt be, a Compass 2026-ban 1{T}300+ résztvevőről. Az első, 2013-as Stretchen közel 300-an voltak.</p>')
rep('<p class="chart-label">Published attendee figures</p>', '<p class="chart-label">Közzétett résztvevőszámok</p>')
rep('<b>1,300+</b>', f'<b>1{T}300+</b>', 2)
rep('<b>2,000+</b>', f'<b>2{T}000+</b>', 3)
rep('<b>1,400+</b>', f'<b>1{T}400+</b>')
rep('<b>almost 300</b>', '<b>közel 300</b>')
rep('<p class="note">Each row links to the organizer’s figure. Stretch 2020 refers to February. Most editions have no published count, so there’s no series total.</p>',
    '<p class="note">Minden sor a szervező által közölt adatra mutat. A Stretch 2020 a februári alkalmat jelenti. A legtöbb alkalomhoz nincs közzétett résztvevőszám, ezért a sorozatra nem adunk összesítést.</p>')
rep('<p class="note">* Compass advertised 400+ ahead of the 2025 summit.</p>',
    '<p class="note">* A Compass a 2025-ös summit előtt 400+ résztvevőt hirdetett.</p>')

rep('<h3 id="topics-title">What we talked about</h3>', '<h3 id="topics-title">Miről beszéltünk</h3>')
rep('<p>In 2026, AI and machine learning had 97 sessions, up from one in 2016. Before that came UX, data and product, and before those, Craft for software development. We started in 2013 with JavaScript, scaling and leadership.</p>',
    '<p>2026-ban a mesterséges intelligencia és a gépi tanulás 97 programpontot kapott, 2016-ban még csak egyet. Előtte a UX, az adat és a termék volt soron, azok előtt pedig a Craft a szoftverfejlesztéssel. 2013-ban JavaScripttel, skálázással és vezetéssel kezdtünk.</p>')
rep('<p class="chart-label">Sessions by topic <span>/</span> 2026–2013</p>', '<p class="chart-label">Programpontok témánként <span>/</span> 2026–2013</p>')
rep('<p class="note">Darker cells mean more sessions. These eight topics use one primary tag per titled session, including workshops. We estimated tags from title keywords or conference themes. The counts include the unconfirmed MLOC.JS 2015 program.</p>',
    '<p class="note">A sötétebb cella több programpontot jelent. Ez a nyolc téma minden címmel ellátott programponthoz egyetlen elsődleges címkét rendel, a workshopokat is beleértve. A címkéket a címek kulcsszavaiból vagy a konferenciák témáiból becsültük. A számok a meg nem erősített MLOC.JS 2015 programot is tartalmazzák.</p>')

# ---- speakers ----
rep('<p class="label">Our speakers <span>/</span> 2013–2026</p>', '<p class="label">Előadóink <span>/</span> 2013–2026</p>')
rep('<h3 id="names-title">Some of the names</h3><p>A few of the people who spoke on our stages, and what they are known for.</p>',
    '<h3 id="names-title">Néhány név</h3><p>Néhányan azok közül, akik a színpadjainkon előadtak, és hogy miről ismerheted őket.</p>')
rep('<h2 id="speakers-title">Who came to Budapest</h2>', '<h2 id="speakers-title">Kik jöttek el Budapestre</h2>')
rep('<h3 id="company-title">Where speakers worked</h3>', '<h3 id="company-title">Hol dolgoztak az előadók</h3>')
rep('<p>ThoughtWorks topped the list with 31 appearances. Speakers from Google, Microsoft, Meta, Amazon, Netflix and Apple made 86 appearances between them.</p>',
    '<p>A listát a ThoughtWorks vezeti 31 fellépéssel. A Google, a Microsoft, a Meta, az Amazon, a Netflix és az Apple előadói együtt 86 alkalommal léptek fel.</p>')
rep('<p class="chart-label">Speaker appearances by company</p>', '<p class="chart-label">Előadói fellépések cégenként</p>')
rep('<p class="note">Selected companies as listed at each edition. Google includes DeepMind and YouTube, Meta includes Facebook, Amazon includes AWS and Wise includes TransferWise. Of 1,792 speaker appearances, 1,638 list a company.</p>',
    f'<p class="note">Válogatott cégek, úgy, ahogy az egyes alkalmakon szerepeltek. A Google-be beleszámít a DeepMind és a YouTube, a Metába a Facebook, az Amazonba az AWS, a Wise-ba pedig a TransferWise. Az 1{T}792 előadói fellépésből 1{T}638-nál szerepel cég.</p>')

# Generic speaker descriptions (names list and the per-year "On stage" boxes)
t = re.sub(r'>(Co-author|Author|Writer) of <i>([^<]+)</i>',
           lambda m: f'>{art(m[2])} <i>{m[2]}</i> ' + {'Co-author': 'társszerzője', 'Author': 'szerzője', 'Writer': 'írója'}[m[1]], t)
rep('>Creator of Hadoop and Lucene<', '>A Hadoop és a Lucene megalkotója<')
t = re.sub(r'>Creator of ([^<]+)<', lambda m: f'>{art(m[1])} {m[1]} megalkotója<', t)
rep('>Popularized JSON<', '>A JSON népszerűsítője<')
rep('>Web accessibility expert<', '>Webes akadálymentességi szakértő<')
rep('>Co-founder of Honeycomb<', '>A Honeycomb társalapítója<')
rep('>Former Netflix cloud architect<', '>Korábban a Netflix felhőarchitektje<')
rep('>AWS, led the Lambda team<', '>AWS, a Lambda csapatának vezetője volt<')
rep('>Airbnb, creator of Airflow<', '>Airbnb, az Airflow megalkotója<')
rep('>Uber, later <i>The Pragmatic Engineer</i><', '>Uber, később <i>The Pragmatic Engineer</i><')
# Per-year boxes
rep('aria-label="Our first year, 2013"', 'aria-label="Az első évünk, 2013"')
rep('<p class="label">Our first year</p>', '<p class="label">Az első évünk</p>')
rep('<li><b>February</b>', '<li><b>Február</b>')
rep('<li><b>July</b>', '<li><b>Július</b>')
rep('<li><b>December</b>', '<li><b>December</b>')
rep('<span>JavaScript at scale · sold out</span>', '<span>Nagy léptékű JavaScript · teltház</span>')
rep('<span>Backends from one user to 100 million · people from 13 countries</span>', '<span>Backendek egy felhasználótól 100 millióig · résztvevők 13 országból</span>')
rep('<span>For people learning to lead teams</span>', '<span>Azoknak, akik most tanulnak csapatot vezetni</span>')
t = re.sub(r'(aria-label="|<p class="label">)On stage in (\d{4})', lambda m: f'{m[1]}A színpadon {m[2]}-{BAN[int(m[2]) % 10]}', t)

# ---- story nav ----
rep('aria-label="Jump to a year"', 'aria-label="Ugrás egy évre"')
rep('aria-label="Open full timeline"><svg class="icon list" aria-hidden="true"><use href="#list"/></svg> <span>Timeline</span>',
    'aria-label="Teljes idővonal megnyitása"><svg class="icon list" aria-hidden="true"><use href="#list"/></svg> <span>Idővonal</span>')
rep('<article aria-label="The CraftHub story">', '<article aria-label="A CraftHub története">')
t = re.sub(r'</b> speaker appearances <span>·</span> <b>(\d+)</b> talks <svg', r'</b> előadói fellépés <span>·</span> <b>\1</b> előadás <svg', t)
rep('<b>91</b> speakers <span>·</span> <b>82</b> talks <svg', '<b>91</b> előadó <span>·</span> <b>82</b> előadás <svg')

# Captions and dates
rep(' · Undated</figcaption>', ' · Dátum nélkül</figcaption>', 6)
for en, hu in [("January","január"),("February","február"),("March","március"),("April","április"),("May","május"),("June","június"),("October","október"),("November","november"),("December","december")]:
    t = re.sub(rf' · {en} (\d{{4}})</figcaption>', rf' · \1. {hu}</figcaption>', t)
rep(' · 2020 archive</figcaption>', ' · 2020-as archívum</figcaption>')
rep(' · 2021 archive</figcaption>', ' · 2021-es archívum</figcaption>')
rep(' · Archive</figcaption>', ' · Archívum</figcaption>')

# 2013
rep('<h2>It started at Prezi.</h2>', '<h2>Minden a Prezinél kezdődött.</h2>')
rep('<p>I was on the organizing team at Prezi when we joined forces with LogMeIn and Ustream. Together, we put on two sold-out conferences at Design Terminal in Budapest.</p>',
    '<p>A Prezi szervezőcsapatában dolgoztam, amikor összefogtunk a LogMeIn-nel és az Ustreammel. Közösen két teltházas konferenciát rendeztünk a budapesti Design Terminalban.</p>')
rep('<p>In February, MLOC.JS brought developers together to talk about writing JavaScript at scale. In July, RAMP took on the other side of the problem. How do you build a backend that can grow from one user to 100 million?</p>',
    '<p>Februárban az MLOC.JS azért hozta össze a fejlesztőket, hogy a nagy léptékű JavaScript-fejlesztésről beszélgessenek. Júliusban a RAMP a probléma másik oldalát vette elő. Hogyan építesz olyan backendet, amely egyetlen felhasználóról 100 millióra tud nőni?</p>')
rep('<p>People came from 13 countries for RAMP. By December, we had a third conference, Stretch, for people learning to lead teams.</p>',
    '<p>A RAMP-ra 13 országból érkeztek résztvevők. Decemberre már egy harmadik konferenciánk is volt, a Stretch, azoknak, akik most tanulnak csapatot vezetni.</p>')
rep('alt="The empty sunlit hall at Design Terminal on Erzsébet tér"', 'alt="A Design Terminal üres, napfényes csarnoka az Erzsébet téren"')
rep('Design Terminal, Budapest · 2013 venue</figcaption>', 'Design Terminal, Budapest · 2013-as helyszín</figcaption>')

# 2014
rep('<h2>The first Craft</h2>', '<h2>Az első Craft</h2>')
rep('<p>Prezi’s House of Ideas became an early home for the series when we held MLOC.JS there in February. In April, Prezi and Ustream opened the doors at Bálna Budapest for our first conference on the craft of building software.</p>',
    '<p>A Prezi House of Ideas korán a sorozat egyik otthona lett, amikor februárban ott rendeztük az MLOC.JS-t. Áprilisban a Prezi és az Ustream a Bálna Budapestben tárta ki a kapukat első olyan konferenciánk előtt, amely a szoftverkészítés mesterségéről szólt.</p>')
rep('<p>Eric Evans, Douglas Crockford and Dan North were among our first speakers. That October, Prezi hosted Redefine, a design conference at the Uránia National Film Theatre.</p>',
    '<p>Első előadóink között volt Eric Evans, Douglas Crockford és Dan North. Abban az évben októberben a Prezi az Uránia Nemzeti Filmszínházban rendezte meg a Redefine-t, egy designkonferenciát.</p>')
rep('<aside>[Médea: Opening day at Craft]</aside>', '<aside>[Médea: A Craft nyitónapja]</aside>')
rep('alt="Stage lights cast the Craft audience in deep blue"', 'alt="A színpadi fények mélykékbe borítják a Craft közönségét"')

# 2015
rep('<h2>Two openings in October</h2>', '<h2>Két premier októberben</h2>')
rep('<p>In April, we took Craft to Várkert Bazár. Then we booked the same three October dates for two new conferences at Millenáris Park.</p>',
    '<p>Áprilisban a Várkert Bazárba vittük a Craftot. Aztán ugyanarra a három októberi napra két új konferenciát szerveztünk a Millenáris Parkba.</p>')
rep('<p>Amuse was for people designing the user experience. Crunch brought together the people working with data.</p>',
    '<p>Az Amuse azoknak szólt, akik a felhasználói élményt tervezik. A Crunch az adatokkal dolgozókat hozta össze.</p>')
rep('<small class="note">The counts include the announced MLOC.JS program. We haven’t confirmed that it ran.</small>',
    '<small class="note">A számok tartalmazzák a meghirdetett MLOC.JS programot. Azt nem erősítettük meg, hogy a konferencia meg is valósult.</small>')
rep('alt="Várkert Bazár and its long terraces under a blue sky"', 'alt="A Várkert Bazár és hosszú teraszai kék ég alatt"')
rep('Várkert Bazár · Craft 2015 venue</figcaption>', 'Várkert Bazár · a Craft 2015 helyszíne</figcaption>')
rep('alt="A speaker in front of a slide about AI as a design material"', 'alt="Egy előadó egy dia előtt, amely az AI-ról mint designanyagról szól"')
rep('alt="An audience facing a Crunch presentation"', 'alt="A közönség egy Crunch-előadást figyel"')

# 2016
rep('<h2>Into the roundhouse</h2>', '<h2>Irány a körfűtőház</h2>')
rep('<p>For our third Craft, we moved to the Hungarian Railway History Park. The tracks fan out from a turntable into a semicircle of doors. Behind those doors was our new conference hall.</p>',
    '<p>A harmadik Craftunkkal a Magyar Vasúttörténeti Parkba költöztünk. A sínek egy fordítókorongtól legyezőként futnak szét egy félkörben álló kapusorig. Ezek mögött a kapuk mögött volt az új konferenciatermünk.</p>')
rep('<p>Martin Fowler, Jez Humble and Sam Newman were on the program that April. We’ve held every in-person Craft since then at the park.</p>',
    '<p>Azon az áprilisi Crafton Martin Fowler, Jez Humble és Sam Newman is a programban szerepelt. Azóta minden személyes részvételű Craftot itt, a parkban rendeztünk meg.</p>')
rep('alt="The roundhouse and railway tracks from above"', 'alt="A körfűtőház és a sínek felülről"')
rep('Hungarian Railway History Park · 2018 venue archive</figcaption>', 'Magyar Vasúttörténeti Park · 2018-as helyszínarchívum</figcaption>')

# 2017
rep('<h2>Back in the fall</h2>', '<h2>Ősszel újra</h2>')
rep('<p>In April the hall filled up for Craft. Six months later we were back, this time with Amuse and Crunch. At Amuse, the lineup included Val Head and Léonie Watson. Over at Crunch, Charles Smith from Netflix was speaking.</p>',
    '<p>Áprilisban megtelt a csarnok a Craftra. Hat hónappal később visszatértünk, ezúttal az Amuse-zal és a Crunch-csal. Az Amuse előadói között ott volt Val Head és Léonie Watson. A Crunchon a Netflixtől Charles Smith adott elő.</p>')
rep('<p>Stretch kept its December dates at Uránia.</p>', '<p>A Stretch maradt a decemberi időpontjánál az Urániában.</p>')
rep('alt="The steel roof and high windows above an Amuse talk"', 'alt="Acél tetőszerkezet és magas ablakok egy Amuse-előadás fölött"')

# 2018
rep('<h2>Three on one ticket</h2>', '<h2>Három konferencia, egy jegy</h2>')
rep('<p>On October 29 we added a third conference to the bill at the railway park. Impact put product management on the program, with speakers including Marty Cagan and Casey Winters. One ticket now covered Impact, Amuse and Crunch.</p>',
    '<p>Október 29-én egy harmadik konferenciával bővült a kínálat a vasúttörténeti parkban. Az Impact a termékmenedzsmentet hozta be a programba, többek között Marty Cagan és Casey Winters előadásával. Egyetlen jeggyel immár az Impactre, az Amuse-ra és a Crunchra is be lehetett jutni.</p>')
rep('alt="Rows of people under the iron trusses of the railway hall"', 'alt="Sorokban ülő emberek a vasúti csarnok vas tartószerkezete alatt"')
rep('Amuse · 2018 venue archive</figcaption>', 'Amuse · 2018-as helyszínarchívum</figcaption>')

# 2019
rep('<h2>AI at the movies</h2>', '<h2>AI a moziban</h2>')
rep('<p>In March we brought artificial intelligence and machine learning to Uránia for the first Reinforce. The workshops took place at Ericsson House, followed by two days of talks in the theater.</p>',
    '<p>Márciusban az első Reinforce-szal elhoztuk a mesterséges intelligenciát és a gépi tanulást az Urániába. A workshopokat az Ericsson House-ban tartottuk, ezeket két nap előadás követte a moziteremben.</p>')
rep('<p>By May we were back at the railway park for Craft, with Bjarne Stroustrup and Martin Fowler. In October, Amuse and Crunch shared the hall again.</p>',
    '<p>Májusban már ismét a vasúttörténeti parkban voltunk a Crafttal, Bjarne Stroustruppal és Martin Fowlerrel. Októberben az Amuse és a Crunch újra közös csarnokba költözött.</p>')
rep('alt="The ornate vaulted ceiling above a Reinforce talk at Uránia"', 'alt="Díszes boltíves mennyezet egy Reinforce-előadás fölött az Urániában"')
rep('alt="A woman in glasses watching a Reinforce talk"', 'alt="Szemüveges nő egy Reinforce-előadást figyel"')
rep('alt="Blue lights illuminate the roundhouse during Amuse and Crunch"', 'alt="Kék fények világítják meg a körfűtőházat az Amuse és a Crunch idején"')
rep('>Amuse and Crunch · 2019. október<', '>Amuse és Crunch · 2019. október<')

# 2020
rep('<h2>A company of our own</h2>', '<h2>Saját cég</h2>')
rep('<p>Seven years after MLOC.JS, Gergely Hodicska, Károly Varga and I founded CraftHub. We became an independent company, a spin-off of Prezi and IBM Budapest Lab, formerly Ustream.</p>',
    '<p>Hét évvel az MLOC.JS után Hodicska Gergellyel és Varga Károllyal megalapítottuk a CraftHubot. Önálló cég lettünk, a Prezi és az IBM Budapest Lab (korábban Ustream) spin-offja.</p>')
rep('<p>We held Stretch at Uránia in February. Then COVID-19 changed the calendar. We postponed Reinforce, canceled Amuse and Crunch, and went a year without a Craft conference. We ran our first online hackathon, and in December, we brought Stretch back for a second edition, this time online.</p>',
    '<p>Februárban az Urániában tartottuk a Stretchet. Aztán a COVID-19 felforgatta a naptárat. A Reinforce-ot elhalasztottuk, az Amuse-t és a Crunchot lemondtuk, és egy évig Craft konferencia nélkül maradtunk. Megrendeztük az első online hackathonunkat, decemberben pedig egy második alkalommal visszahoztuk a Stretchet, ezúttal online.</p>')
rep('alt="A speaker on the green-lit stage at Uránia"', 'alt="Egy előadó a zöld fényben úszó színpadon az Urániában"')
rep('alt="Médea in the center of the team beside a Stretch Online sign"', 'alt="Médea a csapat közepén, egy Stretch Online tábla mellett"')
rep('>Médea and the Stretch Online team · ', '>Médea és a Stretch Online csapata · ')

# 2021
rep('<h2>Craft goes online</h2>', '<h2>Online a Craft</h2>')
rep('<p>Reinforce went online in March. On May 27, we opened the first online Craft, with sessions running into June. CraftHack and Hack&amp;Heal also made their online debuts.</p>',
    '<p>Márciusban a Reinforce online költözött. Május 27-én megnyitottuk az első online Craftot, amelynek programja júniusba is átnyúlt. A CraftHack és a Hack&amp;Heal is ekkor mutatkozott be először online.</p>')
rep('<p>Impact, Amuse and Crunch returned in October. We closed the year with an online Stretch in December.</p>',
    '<p>Októberben visszatért az Impact, az Amuse és a Crunch. Az évet decemberben egy online Stretch-csel zártuk.</p>')
rep('alt="Médea leaning over the table at left with the CraftHub team"', 'alt="Médea bal oldalt az asztal fölé hajol, körülötte a CraftHub csapata"')
rep('>Médea with the Hack&amp;Heal team · ', '>Médea a Hack&amp;Heal csapatával · ')

# 2022
rep('<h2>Back on the rails</h2>', '<h2>Újra a síneken</h2>')
rep('<p>In June, Craft returned to the railway park, complete with rides on the miniature train. For the first time, people could join us there or online. CraftHack and Hack&amp;Heal went hybrid too.</p>',
    '<p>Júniusban a Craft visszatért a vasúttörténeti parkba, a kisvonatos körutakkal együtt. Először lehetett választani: a helyszínen vagy online tartani velünk. A CraftHack és a Hack&amp;Heal is hibrid lett.</p>')
rep('alt="Médea shaking hands onstage and presenting a check to Kyiv Support"', 'alt="Médea a színpadon kezet fog, és átad egy csekket a Kyiv Supportnak"')
rep('>Médea presenting the grand prize to Kyiv Support · Hack&amp;Heal 2022<', '>Médea átadja a fődíjat a Kyiv Supportnak · Hack&amp;Heal 2022<')
rep('alt="Hack&amp;Heal participants and staff waving, with Médea kneeling in pink"', 'alt="Integető Hack&amp;Heal-résztvevők és stábtagok, köztük a rózsaszínben térdelő Médea"')
rep('>Médea with participants and staff · ', '>Médea a résztvevőkkel és a stábbal · ')
rep('alt="A line of attendees riding a miniature train in the railway park"', 'alt="Kisvonaton utazó résztvevők sora a vasúttörténeti parkban"')
rep('alt="The audience lit up by the stage at Craft"', 'alt="A színpad fényei megvilágítják a Craft közönségét"')
rep('alt="Organizers standing with the giant Craft letters on the lawn"', 'alt="Szervezők az óriási Craft-betűk mellett a gyepen"')
rep('>The organizing team · Craft 2022<', '>A szervezőcsapat · Craft 2022<')
rep('<h3>A week at CEU</h3>', '<h3>Egy hét a CEU-n</h3>')
rep('<p>At the Budapest campus of Central European University, Crunch opened on October 3. Impact followed on the 5th, and the Amuse talks rounded out the week. In November we went back to Uránia for Stretch.</p>',
    '<p>A Közép-európai Egyetem (CEU) budapesti kampuszán október 3-án nyitott a Crunch. 5-én az Impact következett, a hetet pedig az Amuse előadásai zárták. Novemberben a Stretch-csel visszatértünk az Urániába.</p>')
rep('alt="The pink Crunch sign on the edge of the stage"', 'alt="A rózsaszín Crunch-felirat a színpad szélén"')
rep('alt="Large illuminated Impact letters onstage"', 'alt="Nagy, világító Impact-betűk a színpadon"')
rep('alt="A speaker at Amuse, framed by blue and orange lights"', 'alt="Egy előadó az Amuse-on, kék és narancssárga fények között"')
rep('alt="Two attendees laughing together with a laptop"', 'alt="Két résztvevő együtt nevet egy laptop mellett"')
rep('alt="The Stretch stage seen from the audience at Uránia"', 'alt="A Stretch színpada a nézőtérről az Urániában"')

# 2023
rep('<h2>Five become Compass</h2>', '<h2>Ötből lett a Compass</h2>')
rep('<p>We paired Craft with CraftHack for the first time in May. That fall we brought five conferences together in a single event.</p>',
    '<p>Májusban először rendeztük meg a Craftot a CraftHackkel együtt. Azon az őszön öt konferenciát vontunk össze egyetlen rendezvénnyé.</p>')
rep('alt="CraftHack participants beside a vintage railway car"', 'alt="CraftHack-résztvevők egy régi vasúti kocsi mellett"')
rep('alt="Craft volunteers in orange shirts on the main stage"', 'alt="Narancssárga pólós Craft-önkéntesek a nagyszínpadon"')
rep('>The team onstage · Craft 2023<', '>A csapat a színpadon · Craft 2023<')
rep('<p>On October 5 and 6, Stretch, Reinforce, Amuse, Crunch and Impact merged into <strong>Compass Tech Summit</strong>. Engineering leadership, AI, UX, data and product management now shared one program.</p>',
    '<p>Október 5-én és 6-án a Stretch, a Reinforce, az Amuse, a Crunch és az Impact egyesült, így jött létre a <strong>Compass Tech Summit</strong>. A mérnöki vezetés, az AI, a UX, az adat és a termékmenedzsment ettől kezdve egy programon osztozott.</p>')
rep('alt="A wide view of the audience at Compass Tech Summit"', 'alt="Nagy látószögű kép a Compass Tech Summit közönségéről"')
rep('alt="An attendee listening at Compass with a notebook on her lap"', 'alt="Egy résztvevő figyel a Compasson, ölében jegyzetfüzettel"')
rep('alt="Three speakers seated on the Compass stage"', 'alt="Három előadó ül a Compass színpadán"')
rep('alt="Smiling faces in the Compass audience"', 'alt="Mosolygó arcok a Compass közönségében"')

# 2024
rep('<h2>Ten years of Craft</h2>', '<h2>Tíz év Craft</h2>')
rep('<p>A decade after Bálna Budapest, we held the tenth Craft at the railway museum. Gergely Orosz, Kelly Shortridge and Richard Wiseman were among the speakers.</p>',
    '<p>Tíz évvel a Bálna Budapest után a vasúti múzeumban rendeztük meg a tizedik Craftot. Az előadók között volt Gergely Orosz, Kelly Shortridge és Richard Wiseman.</p>')
rep('<p>We postponed the Compass summit and put on two smaller events instead, an AI session in October and a UX session in November.</p>',
    '<p>A Compass summitot elhalasztottuk, helyette két kisebb rendezvényt tartottunk: októberben egy AI sessiont, novemberben egy UX sessiont.</p>')
rep('alt="A packed railway hall at the tenth Craft"', 'alt="Zsúfolásig megtelt vasúti csarnok a tizedik Crafton"')
rep('alt="An attendee smiling from a bumper car"', 'alt="Egy résztvevő mosolyog egy dodzsemből"')
rep('alt="A speaker wearing glasses on the Craft stage"', 'alt="Szemüveges előadó a Craft színpadán"')
rep('alt="A talk in a wood-paneled lecture hall"', 'alt="Előadás egy faburkolatos előadóteremben"')
rep('alt="A presentation at the Compass UX Session"', 'alt="Prezentáció a Compass UX Sessionön"')

# 2025
rep('<h2>From the workshop to the main stage</h2>', '<h2>A workshopoktól a nagyszínpadig</h2>')
rep('<p>At the end of May, Craft’s workshops gave way to two days of talks at the railway museum, with Kent Beck, Charity Majors and Chip Huyen on the bill.</p>',
    '<p>Május végén a vasúti múzeumban a Craft workshopjai után két nap előadás következett. A fellépők között ott volt Kent Beck, Charity Majors és Chip Huyen.</p>')
rep('alt="A group with laptops gathered around a workshop table"', 'alt="Laptopos csoport egy workshopasztal körül"')
rep('alt="A presenter in a bright blue floral blouse beneath the orange Craft emblem"', 'alt="Élénkkék, virágmintás blúzos előadó a narancssárga Craft-embléma alatt"')
rep('alt="Hands raised during a talk at Craft"', 'alt="Feltartott kezek egy Craft-előadáson"')
rep('<h3>Two days at Uránia</h3>', '<h3>Két nap az Urániában</h3>')
rep('<p>Compass returned as the AI &amp; Data Summit. We gave each subject a day of its own, AI on November 12 and data on November 13. A separate UX session followed two weeks later.</p>',
    '<p>A Compass AI &amp; Data Summit néven tért vissza. Mindkét témának saját napot adtunk: november 12-én az AI-nak, november 13-án az adatnak. Két héttel később egy külön UX session következett.</p>')
rep('alt="The vaulted ceiling at Uránia above the Compass stage"', 'alt="Az Uránia boltíves mennyezete a Compass színpada fölött"')
rep('alt="A close view of the audience seated at Uránia"', 'alt="Közeli kép az Urániában ülő közönségről"')
rep('alt="The Compass sign in front of two speakers onstage"', 'alt="A Compass-felirat két előadó előtt a színpadon"')

# 2026
rep('<h2>Two railway halls</h2>', '<h2>Két vasúti csarnok</h2>')
rep('<p>Today we run two conferences, Craft and Compass. We held this year’s Craft talks on June 4 and 5 at the Hungarian Railway Museum, with a reported 2,000+ attendees.</p>',
    f'<p>Ma két konferenciát szervezünk, a Craftot és a Compasst. Az idei Craft előadásait június 4-én és 5-én tartottuk a Magyar Vasúttörténeti Parkban, a közölt adatok szerint 2{T}000+ résztvevővel.</p>')
rep('alt="Guests walking under the colorful Craft entrance arch"', 'alt="Vendégek sétálnak át a színes Craft-bejárati kapu alatt"')
rep('alt="A close-up of patterned Craft lanyards and badges"', 'alt="Közeli kép mintás Craft-nyakpántokról és -kitűzőkről"')
rep('alt="Two attendees holding up their Craft passes for a photo"', 'alt="Két résztvevő a fotóhoz feltartja a Craft-belépőjét"')
rep('alt="A speaker in a red hat projected on the screen at Craft"', 'alt="Piros kalapos előadó a kivetítőn a Crafton"')
rep('<h3>Across Budapest</h3>', '<h3>Budapest másik oldalán</h3>')
rep('<p>On October 1 and 2, we opened Compass AI &amp; Tech Summit at Eiffel Art Studios, a former railway works. Compass reported 1,300+ attendees under its glass roof.</p>',
    f'<p>Október 1-jén és 2-án az Eiffel Műhelyházban, egy egykori vasúti műhelyben nyitottuk meg a Compass AI &amp; Tech Summitot. A Compass közlése szerint 1{T}300+ résztvevő gyűlt össze az üvegteteje alatt.</p>')
rep('alt="The crowd beneath the long glass roof of Eiffel Art Studios"', 'alt="Tömeg az Eiffel Műhelyház hosszú üvegteteje alatt"')
rep('alt="A multicolored sign pointing to the stages at Compass"', 'alt="Tarka útjelző tábla a Compass színpadai felé"')
rep('alt="A CraftHub team member talking with two guests"', 'alt="A CraftHub csapatának egyik tagja két vendéggel beszélget"')
rep('alt="Two women smiling among attendees wearing headphones"', 'alt="Két mosolygó nő fejhallgatós résztvevők között"')

# 2027
rep('<p class="label">Craft announced</p>', '<p class="label">Meghirdetve: Craft</p>')
rep('<h2>See you at Craft.</h2>', '<h2>Találkozunk a Crafton.</h2>')

# ---- footer & dialogs ----
rep('<svg class="icon grid" aria-hidden="true"><use href="#grid"/></svg> Photo index</button>',
    '<svg class="icon grid" aria-hidden="true"><use href="#grid"/></svg> Fotógaléria</button>', 2)
rep('<a href="#top">Back to top <svg', '<a href="#top">Vissza az elejére <svg')
rep('<h2 id="years-title">Explore</h2>', '<h2 id="years-title">Tartalom</h2>')
rep('aria-label="Close timeline"', 'aria-label="Idővonal bezárása"')
rep('<nav class="shortcuts" aria-label="Sections">', '<nav class="shortcuts" aria-label="Szakaszok">')
rep('<a href="#top">Welcome</a>', '<a href="#top">Köszöntő</a>')
for en, hu in [
    ("Our first conferences at Prezi", "Első konferenciáink a Prezinél"),
    ("The first Craft", "Az első Craft"),
    ("Amuse and Crunch debut", "Bemutatkozik az Amuse és a Crunch"),
    ("Craft moves to the railway park", "A Craft a vasúttörténeti parkba költözik"),
    ("Two more conferences move in", "Még két konferencia költözik be"),
    ("Impact joins the fall program", "Az Impact csatlakozik az őszi programhoz"),
    ("Reinforce opens at Uránia", "Az Urániában nyit a Reinforce"),
    ("CraftHub spins off during COVID-19", "A CraftHub önállóvá válik a COVID-19 idején"),
    ("Our first online Craft", "Az első online Craftunk"),
    ("A hybrid return", "Hibrid visszatérés"),
    ("Five conferences merge into Compass", "Öt konferencia egyesül Compass néven"),
    ("Ten years of Craft, Compass postponed", "Tíz év Craft, a Compass elhalasztva"),
    ("Compass returns to the stage", "A Compass visszatér a színpadra"),
    ("Two railway venues in Budapest", "Két vasúti helyszín Budapesten"),
    ("Announced for 2027", "Meghirdetve 2027-re"),
]:
    rep(f"<span><strong>{en}</strong>", f"<span><strong>{hu}</strong>")
rep('<h2 id="about-title">About</h2>', '<h2 id="about-title">Rólam</h2>')
rep('aria-label="Close about"', 'aria-label="Bemutatkozás bezárása"')
rep('alt="Médea in a CraftHub T-shirt"', 'alt="Médea CraftHub-pólóban"')
rep('<p>I’m a co-founder of CraftHub and our head of relationships. I was part of the team at Prezi that organized MLOC.JS in Budapest in 2013.</p>',
    '<p>A CraftHub társalapítója vagyok, és nálunk én felelek a kapcsolatokért. A Prezinél annak a csapatnak a tagja voltam, amely 2013-ban megszervezte Budapesten az MLOC.JS-t.</p>')
rep('<p>In 2020, Gergely Hodicska, Károly Varga and I founded CraftHub. When I say “we” in this essay, I mean the team that’s been building these conferences with me since the beginning.</p>',
    '<p>2020-ban Hodicska Gergellyel és Varga Károllyal megalapítottuk a CraftHubot. Amikor ebben az esszében azt írom, hogy „mi”, azt a csapatot értem, amely a kezdetektől velem együtt építi ezeket a konferenciákat.</p>')
rep('>Meet the team <svg', '>Ismerd meg a csapatot <svg')
rep('>CraftHub history <svg', '>A CraftHub története <svg')
rep('>CraftHub photo archive <svg', '>A CraftHub fotóarchívuma <svg')
rep('/team/">Team <svg', '/team/">Csapat <svg')
rep('/our-story/">History <svg', '/our-story/">Történet <svg')
rep('/albums">Photos <svg', '/albums">Fotók <svg')
rep('<h2 id="gallery-title">Photo index</h2>', '<h2 id="gallery-title">Fotógaléria</h2>')
rep('aria-label="Close photo index"', 'aria-label="Fotógaléria bezárása"')
rep('<dialog id="viewer" aria-label="Photo viewer">', '<dialog id="viewer" aria-label="Fotónézegető">')
rep('aria-label="Close photo"', 'aria-label="Fotó bezárása"')
rep('aria-label="Previous photo"', 'aria-label="Előző fotó"')
rep('aria-label="Next photo"', 'aria-label="Következő fotó"')


# ---- companies block (generated by tools/companies.py) ----
rep('<h3 id="known-title">From the companies you know</h3><p>Engineers, researchers and leaders from the AI labs, Big Tech and the best-known scale-ups came to Budapest to speak. Most recent first, with the company each speaker listed at the time.</p>',
    '<h3 id="known-title">Cégek, amelyeket ismersz</h3><p>Az AI-laborok, a Big Tech és a legismertebb scale-upok mérnökei, kutatói és vezetői jöttek el Budapestre előadni. Elöl a legutóbbiak; mindenkinél azt a céget tüntetjük fel, amelyet akkor megadott.</p>')
rep('<p class="co-group">AI and Big Tech</p>', '<p class="co-group">AI és Big Tech</p>')
rep('<p class="co-group">Scale-ups</p>', '<p class="co-group">Scale-upok</p>')
a, b = t.index('<!-- companies:begin -->'), t.index('<!-- companies:end -->')
blk = t[a:b]
blk, n1 = re.subn(r'<p class="co-n"><b>(\d+)</b> speakers?</p>', r'<p class="co-n"><b>\1</b> előadó</p>', blk)
blk, n2 = re.subn(r'<summary>and (\d+) more</summary>', r'<summary>és még \1</summary>', blk)
print("companies:", n1, "counts,", n2, "summaries")
t = t[:a] + blk + t[b:]

rep('Compass AI and UX Sessions', 'Compass AI és UX Session', 2)

# ---- world map block (generated by tools/map/render.py) ----
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from countries_hu import HU as COUNTRY
rep('<span class="flair">with flair <svg', '<span class="flair">stílusosan <svg')
if '<!-- worldmap:begin -->' in t:
    a, b = t.index('<!-- worldmap:begin -->'), t.index('<!-- worldmap:end -->')
    blk = t[a:b]
    unknown = set()
    def cname(n):
        if n not in COUNTRY: unknown.add(n); return n
        return COUNTRY[n]
    def title(m):
        name, rest = m[1], m[2]
        if rest:
            return f'<title>{cname(name)}: {re.match(r": (\d+)", rest)[1]} előadó</title>'
        return f'<title>{cname(name)}</title>'
    blk = re.sub(r'<title>([^<:]+)(: \d+ speakers?)?</title>', title, blk)
    blk = re.sub(r'<li><span>((?:<img [^>]*>)?)([^<]+)</span>', lambda m: f'<li><span>{m[1]}{cname(m[2])}</span>', blk)  # optional flag
    for o, n in [
        ('<h3 id="map-title">Where our speakers came from</h3>', '<h3 id="map-title">Honnan érkeztek az előadóink</h3>'),
        ('<p>1,367 speakers from 45 countries. The most came from the United States, Hungary and the United Kingdom.</p>',
         f'<p>1{T}367 előadó 45 országból. A legtöbben az Egyesült Államokból, Magyarországról és az Egyesült Királyságból érkeztek.</p>'),
        ('<desc id="map-desc">World map shaded by the number of speakers from each country.</desc>',
         '<desc id="map-desc">Világtérkép, az egyes országokból érkezett előadók száma szerint színezve.</desc>'),
        ('<em class="lab">Speakers</em>', '<em class="lab">Előadók</em>'),
        ('<p class="chart-label">Europe</p>', '<p class="chart-label">Európa</p>'),
        ('aria-label="Europe, zoomed in"', 'aria-label="Európa, nagyítva"'),
        ('<p class="chart-label">Top 15 countries</p>', '<p class="chart-label">Top 15 ország</p>'),
        ('<p class="note">Countries are our best guess for where each speaker was based, from what we know about them and the company they listed. Hover or tap a country to see who came from there.</p>',
         '<p class="note">Az ország a legjobb becslésünk arra, hol élt az adott előadó, abból, amit tudunk róla, és a cégből, amelyet megadott. Vidd az egeret egy ország fölé, vagy koppints rá, és megmutatjuk, kik jöttek onnan.</p>'),
        ('<p class="note">Countries are our best guess for where each speaker was based, from what we know about them and the company they listed. Hover a country for its count.</p>',
         '<p class="note">Az ország a legjobb becslésünk arra, hol élt az adott előadó, abból, amit tudunk róla, és a cégből, amelyet megadott. Vidd az egeret egy ország fölé, hogy lásd a számot.</p>'),
    ]:
        if o not in blk: MISSING.append(o[:90])
        blk = blk.replace(o, n)
    blk = re.sub(r'"c":\s*"([^"]+)"', lambda m: f'"c":"{cname(m[1])}"', blk)
    if unknown: print("UNKNOWN COUNTRIES:", sorted(unknown))
    t = t[:a] + blk + t[b:]

# ---- Médea photos (shared/medea-flickr), the "On every stage" strip and the new cover ----
def tr(en, hu):
    """Replace an alt/caption text wherever it occurs. '&' may appear as &amp; or &amp;amp;
    and '"' as &quot; in the English source; the Hungarian side is written correctly escaped."""
    pat = re.escape(en).replace('\\&', '&').replace('&', '&amp;(?:amp;)?').replace('"', '(?:"|&quot;)')
    global t
    t, k = re.subn(pat, hu.replace('&', '&amp;'), t)
    if not k: MISSING.append(en[:90])
rep('<p class="label">On every stage</p>', '<p class="label">Minden színpadon</p>')
rep('<h2 id="stages-title">Hosting Craft, Compass, Stretch, Impact and more</h2>',
    '<h2 id="stages-title">Házigazdaként a Crafton, a Compasson, a Stretchen, az Impacton és máshol is</h2>')
for en, hu in [
    ('A packed hall facing the Craft stage, with the craft letters and orange flower set',
     'Zsúfolt terem a Craft színpada előtt, a craft betűkkel és a narancssárga virágos díszlettel'),
    ('Médea on stage at Craft 2024, the 10th edition, with the CRAFT 10 timeline backdrop',
     'Médea a színpadon a tizedik Crafton, 2024-ben, a CRAFT 10 idővonalas háttér előtt'),
    ('Médea hosting Stretch 2022 behind the stretch letters', 'Médea házigazdaként a Stretch 2022-n, a stretch betűk mögött'),
    ('Médea hosting Impact 2022 on stage, yellow Impact shirt', 'Médea házigazdaként az Impact 2022 színpadán, sárga Impact-pólóban'),
    ('Médea hosting Craft 2023 on the main stage, wide shot under the giant craft letters',
     'Médea házigazdaként a Craft 2023 nagyszínpadán, nagy látószögű kép az óriási craft betűk alatt'),
    ('Médea on stage in front of the red BOSCH letters, Compass AI & Tech Summit 2026',
     'Médea a színpadon a piros BOSCH betűk előtt, Compass AI & Tech Summit 2026'),
    ('Médea presenting a winner check at JunctionX Budapest, October 2021',
     'Médea átadja a nyertesek csekkjét a JunctionX Budapesten, 2021 októberében'),
    ('Médea (center) with two colleagues in front of the X logo wall, JunctionX Budapest 2021',
     'Médea (középen) két kollégájával az X logós fal előtt, JunctionX Budapest 2021'),
    ('Médea hosting Crunch 2022 on the red stage in a Crunch shirt', 'Médea házigazdaként a Crunch 2022 piros színpadán, Crunch-pólóban'),
    ('Médea hosting Impact 2022 next to the giant dice letters', 'Médea házigazdaként az Impact 2022-n, az óriási dobókocka-betűk mellett'),
    ('Médea hosting Amuse 2022 next to the glowing amuse letters', 'Médea házigazdaként az Amuse 2022-n, a világító amuse betűk mellett'),
    ('Médea on the Stretch 2022 stage, wide shot with the stretch letters and screen',
     'Médea a Stretch 2022 színpadán, nagy látószögű kép a stretch betűkkel és a kivetítővel'),
    ('Hack&Heal 2022 organizer team in turquoise shirts holding the Hack&Heal sign at the photo wall; Médea in the middle',
     'A Hack&Heal 2022 türkiz pólós szervezőcsapata a Hack&Heal táblával a fotófalnál; középen Médea'),
    ('Médea hosting Compass Tech Summit 2023', 'Médea házigazdaként a Compass Tech Summit 2023-on'),
    ('Médea on stage at Compass Tech Summit 2023, with a family selfie on the big screen',
     'Médea a színpadon a Compass Tech Summit 2023-on, a kivetítőn egy családi szelfivel'),
    ('Médea hosting Craft 2023, close-up in a craft hub shirt with the C letter behind',
     'Médea házigazdaként a Craft 2023-on, közeli kép craft hub pólóban, mögötte a C betű'),
    ('Médea hosting Craft 2024 in front of the big red 10 backdrop', 'Médea házigazdaként a Craft 2024-en, a nagy piros 10-es háttér előtt'),
    ('Médea in a bumper car at the Craft 2024 funfair', 'Médea dodzsemben a Craft 2024 vidámparkjában'),
    ('CraftHub team on stage at the Compass AI Session powered by Bosch, 2024',
     'A CraftHub csapata a színpadon a Compass AI Session powered by Bosch rendezvényen, 2024'),
    ('Médea presenting the CraftHub team at Craft 2025', 'Médea bemutatja a CraftHub csapatát a Craft 2025-ön'),
    ('Médea opening Craft 2025 in front of the "Crafting the future of software delivery" screen',
     'Médea megnyitja a Craft 2025-öt a „Crafting the future of software delivery” feliratú kivetítő előtt'),
    ('Médea (left, pink shirt) beside the speakers in the Craft 2025 Tech Leaders Lounge',
     'Médea (balra, rózsaszín ingben) az előadók mellett a Craft 2025 Tech Leaders Lounge-ban'),
    ('Médea hosting Craft 2026 on the stage with the orange and blue flower set',
     'Médea házigazdaként a Craft 2026 színpadán, a narancssárga-kék virágos díszlet előtt'),
    ('Craft 2026 crew group photo in the hexagon arch; Médea in the group',
     'A Craft 2026 stábjának csoportképe a hatszögletű kapuban; Médea is köztük'),
    ('Médea hosting the AI Stage at Compass AI & Tech Summit 2026',
     'Médea az AI Stage házigazdájaként a Compass AI & Tech Summit 2026-on'),
]:
    tr(en, hu)

# "Presented at Craft, April 2014:" lines in the names list (talk titles in <q> stay English)
AT = {'Craft': 'a Crafton', 'Compass': 'a Compasson', 'Stretch': 'a Stretchen', 'Crunch': 'a Crunchon',
      'Amuse': 'az Amuse-on', 'Impact': 'az Impacton', 'Reinforce': 'a Reinforce-on', 'MLOC.JS': 'az MLOC.JS-en',
      'RAMP': 'a RAMP-on', 'Redefine': 'a Redefine-on'}
MONTH_IN = {'January': 'januárjában', 'February': 'februárjában', 'March': 'márciusában', 'April': 'áprilisában',
            'May': 'májusában', 'June': 'júniusában', 'July': 'júliusában', 'August': 'augusztusában',
            'September': 'szeptemberében', 'October': 'októberében', 'November': 'novemberében', 'December': 'decemberében'}
def presented(m):
    conf, month, year = m[1], m[2], m[3]
    if conf not in AT or month not in MONTH_IN: MISSING.append('presented: ' + m[0]); return m[0]
    return f'Előadása {AT[conf]}, {year} {MONTH_IN[month]}:'
t = re.sub(r'Presented at ([^,<]+), (\w+) (\d{4}):', presented, t)

# Short chart notes (current wording)
rep('<p class="note">Open a year for each conference’s counts.</p>', '<p class="note">Nyiss le egy évet, hogy lásd a konferenciánkénti számokat.</p>')
rep('<p class="note">Each row links to the organizer’s figure.</p>', '<p class="note">Minden sor a szervező által közölt adatra mutat.</p>')
rep('<p class="note">Darker cells mean more sessions.</p>', '<p class="note">A sötétebb cella több programpontot jelent.</p>')
rep('<p class="note">Hover or tap a country to see who came from there.</p>',
    '<p class="note">Vidd az egeret egy ország fölé, vagy koppints rá, és megmutatjuk, kik jöttek onnan.</p>')
rep('<p class="note">Google includes DeepMind and YouTube, Meta includes Facebook, Amazon includes AWS.</p>',
    '<p class="note">A Google-be beleszámít a DeepMind és a YouTube, a Metába a Facebook, az Amazonba az AWS.</p>')

# Copy-edited prose (current wording of index.html); tr() matches text whether or not '&' is escaped
for en, hu in [
    ('Hi, I’m Médea. I started MLOC.JS in 2013 with 17 speakers, and then scaled CraftHub to 1,300+ speakers and 30,000+ attendees by 2026. Come meet the people who built CraftHub with me!',
     f'Szia, Médea vagyok. 2013-ban 17 előadóval elindítottam az MLOC.JS-t, aztán 2026-ra 1{T}300+ előadóig és 30{T}000+ résztvevőig növeltem a CraftHubot. Gyere, ismerd meg azokat, akik velem együtt építették fel a CraftHubot!'),
    ('<p class="label">On stage</p>', '<p class="label">Színpadon</p>'),
    ('Hosting Craft and Compass', 'Házigazdaként a Crafton és a Compasson'),
    ('Médea moderating a panel at Craft 2026', 'Médea panelbeszélgetést moderál a Craft 2026-on'),
    ('Médea with attendees at the Craft 2026 networking party', 'Médea résztvevőkkel a Craft 2026 networking partiján'),
    ('Médea with the Compass AI &amp; Tech Summit 2026 crew', 'Médea a Compass AI &amp; Tech Summit 2026 csapatával'),
    ('Médea with the Compass AI & Tech Summit 2026 crew', 'Médea a Compass AI & Tech Summit 2026 csapatával'),
    ('Médea on stage in her yellow Impact shirt, hosting Impact 2022', 'Médea sárga Impact-pólójában a színpadon, az Impact 2022 házigazdájaként'),
    ('Wide shot of Médea hosting Craft 2023 under the giant craft letters on the main stage',
     'Nagy látószögű kép Médeáról, a Craft 2023 házigazdájáról, az óriási craft betűk alatt a nagyszínpadon'),
    ('In 2026 we ran 155 talks at two conferences, up from 43 talks at three in 2013. Our busiest year for speakers was 2021, with 177 appearances across six conferences.',
     '2026-ban két konferencián 155 előadást tartottunk, míg 2013-ban hármon 43-at. Előadók szempontjából 2021 volt a legsűrűbb évünk: hat konferencián 177 előadói fellépéssel.'),
    ('Select a year to see the numbers for each conference.', 'Válassz ki egy évet, hogy lásd a konferenciánkénti számokat.'),
    ('Craft has reported 2,000+ attendees every year since 2024. Compass reported 1,300+ in 2026. The first Stretch, in 2013, had almost 300.',
     f'A Craft 2024 óta minden évben 2{T}000+ résztvevőről számolt be. A Compass 2026-ban 1{T}300+ résztvevőről. Az első, 2013-as Stretchen közel 300-an voltak.'),
    ('We started in 2013 with JavaScript, scaling and leadership. Then we added Craft for software development, followed by conferences on UX, data and product. We had one session on AI and machine learning in 2016 and 97 in 2026.',
     '2013-ban JavaScripttel, skálázással és vezetéssel kezdtünk. Aztán jött a Craft a szoftverfejlesztésnek, majd a UX-ről, az adatról és a termékről szóló konferenciák. AI-ról és gépi tanulásról 2016-ban egy programpontunk volt, 2026-ban 97.'),
    ('Speakers by company', 'Előadók cégenként'),
    ('Engineers, researchers and leaders from AI labs, Big Tech and scale-ups spoke in Budapest. We grouped speakers by the company they listed at the time, most recent first.',
     'AI-laborok, a Big Tech és scale-upok mérnökei, kutatói és vezetői adtak elő Budapesten. Az előadókat az akkor megadott cégük szerint csoportosítottuk, a legutóbbiakkal kezdve.'),
    ('We counted DeepMind and YouTube under Google, Facebook under Meta and AWS under Amazon.',
     'A DeepMindot és a YouTube-ot a Google-höz, a Facebookot a Metához, az AWS-t az Amazonhoz számoltuk.'),
    ('A few of our speakers', 'Néhány előadónk'),
    ('What they’re known for and what they talked about.', 'Miről ismertek, és miről beszéltek nálunk.'),
    ('I was on the organizing team at Prezi. We worked with LogMeIn and Ustream to put on two sold-out conferences at Design Terminal in Budapest.',
     'A Prezi szervezőcsapatában dolgoztam. A LogMeIn-nel és az Ustreammel közösen két teltházas konferenciát rendeztünk a budapesti Design Terminalban.'),
    ('At MLOC.JS in February, developers talked about writing JavaScript at scale. RAMP in July was about building a backend that could grow from one user to 100 million.',
     'Februárban az MLOC.JS-en a fejlesztők a nagy léptékű JavaScript-fejlesztésről beszélgettek. A júliusi RAMP arról szólt, hogyan lehet olyan backendet építeni, amely egyetlen felhasználóról 100 millióra tud nőni.'),
    ('We held MLOC.JS at Prezi’s House of Ideas in February. In April we were at Bálna Budapest, where Prezi and Ustream put on our first conference on the craft of building software.',
     'Februárban a Prezi House of Ideasben rendeztük az MLOC.JS-t. Áprilisban a Bálna Budapestben voltunk, ahol a Prezi és az Ustream megrendezte első konferenciánkat a szoftverkészítés mesterségéről.'),
    ('Amuse was for people who designed user experiences, and Crunch was for people who worked with data.',
     'Az Amuse azoknak szólt, akik felhasználói élményt terveztek, a Crunch pedig azoknak, akik adatokkal dolgoztak.'),
    ('In April the hall filled up for Craft. Six months later we were back, this time with Amuse and Crunch. Val Head and Léonie Watson spoke at Amuse, and Charles Smith from Netflix spoke at Crunch.',
     'Áprilisban megtelt a csarnok a Craftra. Hat hónappal később visszatértünk, ezúttal az Amuse-zal és a Crunch-csal. Az Amuse-on Val Head és Léonie Watson adott elő, a Crunchon pedig Charles Smith a Netflixtől.'),
    ('On October 29 we added a third conference at the railway park. Impact was about product management, and Marty Cagan and Casey Winters were among the speakers. One ticket now covered Impact, Amuse and Crunch.',
     'Október 29-én egy harmadik konferenciával bővültünk a vasúttörténeti parkban. Az Impact a termékmenedzsmentről szólt, az előadók között volt Marty Cagan és Casey Winters. Egyetlen jeggyel immár az Impactre, az Amuse-ra és a Crunchra is be lehetett jutni.'),
    ('In March we held the first Reinforce, our conference on artificial intelligence and machine learning. We started with workshops at Ericsson House, then moved to Uránia for two days of talks in the theater.',
     'Márciusban megrendeztük az első Reinforce-ot, a mesterséges intelligenciáról és a gépi tanulásról szóló konferenciánkat. Workshopokkal kezdtünk az Ericsson House-ban, aztán két nap előadásra átköltöztünk az Uránia mozitermébe.'),
    ('We held Stretch at Uránia in February. Because of COVID-19, we postponed Reinforce, canceled Amuse and Crunch, and went a year without a Craft conference. We ran our first online hackathon. In December we held Stretch again, this time online.',
     'Februárban az Urániában tartottuk a Stretchet. A COVID-19 miatt elhalasztottuk a Reinforce-ot, lemondtuk az Amuse-t és a Crunchot, és egy évig Craft konferencia nélkül maradtunk. Megrendeztük az első online hackathonunkat. Decemberben újra megtartottuk a Stretchet, ezúttal online.'),
    ('Reinforce went online in March. On May 27, we opened the first online Craft, with sessions running into June. We also held CraftHack and Hack&Heal online for the first time.',
     'Márciusban a Reinforce online költözött. Május 27-én megnyitottuk az első online Craftot, amelynek programja júniusba is átnyúlt. A CraftHacket és a Hack&Heal-t is ekkor rendeztük meg először online.'),
    ('Impact, Amuse and Crunch returned in October. We held Stretch online in December.',
     'Októberben visszatért az Impact, az Amuse és a Crunch. Decemberben online tartottuk a Stretchet.'),
    ('Médea presenting a prize check at JunctionX Budapest, October 2021', 'Médea átad egy díjcsekket a JunctionX Budapesten, 2021 októberében'),
    ('In June we were back at the railway park for Craft, miniature train rides and all. For the first time, people could join us there or online. CraftHack and Hack&Heal went hybrid too.',
     'Júniusban a Crafttal visszatértünk a vasúttörténeti parkba, kisvonatozással együtt. Először lehetett választani: a helyszínen vagy online tartani velünk. A CraftHack és a Hack&Heal is hibrid lett.'),
    ('We opened Crunch on October 3 at Central European University’s Budapest campus. Impact followed on the 5th, and we finished the week with the Amuse talks. In November we went back to Uránia for Stretch.',
     'Október 3-án a Közép-európai Egyetem (CEU) budapesti kampuszán nyitottuk meg a Crunchot. 5-én az Impact következett, a hetet pedig az Amuse előadásaival zártuk. Novemberben a Stretch-csel visszatértünk az Urániába.'),
    ('Wide shot of Médea on the Stretch 2022 stage with the stretch letters and screen',
     'Nagy látószögű kép Médeáról a Stretch 2022 színpadán, a stretch betűkkel és a kivetítővel'),
    ('The Hack&Heal 2022 organizers in turquoise shirts holding the Hack&Heal sign at the photo wall, with Médea in the middle',
     'A Hack&Heal 2022 türkiz pólós szervezői a Hack&Heal táblával a fotófalnál, középen Médea'),
    ('We paired Craft with CraftHack for the first time in May.', 'Májusban először rendeztük meg a Craftot a CraftHackkel együtt.'),
    ('Close-up of Médea hosting Craft 2023 in a craft hub shirt with the letter C behind her',
     'Közeli kép Médeáról, a Craft 2023 házigazdájáról, craft hub pólóban, mögötte a C betű'),
    ('Médea in a bumper car at the Craft 2024 carnival', 'Médea dodzsemben a Craft 2024 vidámparkjában'),
    ('Workshops and the main stage', 'Workshopok és nagyszínpad'),
    ('At the end of May we started Craft with workshops. Then came two days of talks at the railway museum with Kent Beck, Charity Majors and Chip Huyen.',
     'Május végén workshopokkal kezdtük a Craftot. Ezután két nap előadás következett a vasúti múzeumban, ahol Kent Beck, Charity Majors és Chip Huyen is fellépett.'),
    ('On October 1 and 2, we held Compass AI & Tech Summit under the glass roof of Eiffel Art Studios, a former railway works. Compass reported 1,300+ attendees.',
     f'Október 1-jén és 2-án az Eiffel Műhelyház üvegteteje alatt, egy egykori vasúti műhelyben rendeztük meg a Compass AI & Tech Summitot. A Compass 1{T}300+ résztvevőről számolt be.'),
    ('Médea with the Craft 2026 crew in the hexagonal arch', 'Médea a Craft 2026 stábjával a hatszögletű kapuban'),
]:
    tr(en, hu)

# Text review rounds 1-3 (current wording of index.html)
rep('<p class="map-sum" data-mode="speakers">1,367 speakers from 45 countries. The United States had the most speakers, followed by Hungary and the United Kingdom.</p>',
    f'<p class="map-sum" data-mode="speakers">1{T}367 előadó 45 országból. A legtöbb előadó az Egyesült Államokból érkezett, utána Magyarországról és az Egyesült Királyságból.</p>')
rep('<p class="map-sum" data-mode="companies" hidden>873 companies from 44 countries sent speakers. Most are headquartered in the United States, the United Kingdom and Germany.</p>',
    '<p class="map-sum" data-mode="companies" hidden>873 cég küldött előadót 44 országból. A legtöbbjük székhelye az Egyesült Államokban, az Egyesült Királyságban és Németországban van.</p>')
rep('aria-label="Show on the map"', 'aria-label="Megjelenítés a térképen"')
rep('data-map="speakers">Speakers</button>', 'data-map="speakers">Előadók</button>')
rep('data-map="companies">Companies</button>', 'data-map="companies">Cégek</button>')
rep('<em class="lab" data-mode="speakers">Speakers</em>', '<em class="lab" data-mode="speakers">Előadók</em>')
rep('<em class="lab" data-mode="companies" hidden>Companies</em>', '<em class="lab" data-mode="companies" hidden>Cégek</em>')
rep('<p class="chart-label">Top 15 countries by speakers</p>', '<p class="chart-label">Top 15 ország előadók szerint</p>')
rep('<p class="chart-label">Top 15 countries by companies</p>', '<p class="chart-label">Top 15 ország cégek szerint</p>')
rep('<p class="note">Hover or tap a country to see who came from there, or switch to companies.</p>',
    '<p class="note">Vidd az egeret egy ország fölé, vagy koppints rá, és megmutatjuk, kik jöttek onnan. A cégeket is megnézheted.</p>')
rep('>Timeline<', '>Idővonal<')
rep('On October 5 and 6, we combined Stretch, Reinforce, Amuse, Crunch and Impact into <strong>Compass Tech Summit</strong>. The program covered engineering leadership, AI, UX, data and product management.',
    'Október 5-én és 6-án összevontuk a Stretchet, a Reinforce-ot, az Amuse-t, a Crunchot és az Impactet: így lett a <strong>Compass Tech Summit</strong>. A program a mérnöki vezetést, az AI-t, a UX-et, az adatot és a termékmenedzsmentet ölelte fel.')
for en, hu in [
    ('Médea Baccifava’s photo essay on organizing tech conferences in Budapest, including MLOC.JS and RAMP with the Prezi team in 2013 and Craft and Compass today.',
     'Médea Baccifava fotóesszéje a budapesti tech konferenciák szervezéséről, a Prezi csapatával 2013-ban rendezett MLOC.JS-től és RAMP-tól a mai Craftig és Compassig.'),
    ('A hall full of people facing the Craft stage with its orange flower and craft letters',
     'Zsúfolásig telt terem a Craft színpada előtt, a narancssárga virággal és a craft betűkkel'),
    ('Each row links to the organizer’s attendance count.', 'Minden sor a szervező által közölt résztvevőszámra mutat.'),
    ('We counted 31 appearances by speakers from ThoughtWorks, the most for any company. Speakers from Google, Microsoft, Meta, Amazon, Netflix and Apple made 86 appearances between them.',
     'A ThoughtWorks előadói 31-szer léptek fel nálunk, ez a legtöbb az összes cég közül. A Google, a Microsoft, a Meta, az Amazon, a Netflix és az Apple előadói együtt 86 alkalommal léptek fel.'),
    ('Prezi’s Budapest office has tall arched windows, a white vaulted ceiling and long rows of desks and plants',
     'A Prezi budapesti irodája magas, íves ablakokkal, fehér boltíves mennyezettel, hosszú asztalsorokkal és növényekkel'),
    ('Prezi’s Budapest office, where I helped plan our first conferences', 'A Prezi budapesti irodája, ahol segítettem megtervezni az első konferenciáinkat'),
    ('We held MLOC.JS at Prezi’s House of Ideas in February. In April we were at Bálna Budapest, where Prezi and Ustream put on the first Craft, our conference on software development.',
     'Februárban a Prezi House of Ideasben rendeztük az MLOC.JS-t. Áprilisban a Bálna Budapestben voltunk, ahol a Prezi és az Ustream megrendezte az első Craftot, a szoftverfejlesztésről szóló konferenciánkat.'),
    ('Eric Evans, Douglas Crockford and Dan North spoke at Craft. That October, Prezi hosted Redefine, a design conference at the Uránia National Film Theatre.',
     'A Crafton Eric Evans, Douglas Crockford és Dan North is előadott. Abban az évben októberben a Prezi az Uránia Nemzeti Filmszínházban rendezte meg a Redefine-t, egy designkonferenciát.'),
    ('Two new conferences in October', 'Két új konferencia októberben'),
    ('Steam locomotives lined up on the turntable in front of the roundhouse at the Hungarian Railway History Park',
     'Gőzmozdonyok sorakoznak a fordítókorongon a körfűtőház előtt a Magyar Vasúttörténeti Parkban'),
    ('The roundhouse at the Hungarian Railway History Park, Craft’s home since 2016',
     'A körfűtőház a Magyar Vasúttörténeti Parkban, 2016 óta a Craft otthona'),
    ('On October 29 we added a third conference at the railway park. Marty Cagan and Casey Winters spoke at Impact, our conference on product management. One ticket now covered Impact, Amuse and Crunch.',
     'Október 29-én egy harmadik konferenciával bővültünk a vasúttörténeti parkban. Az Impacton, a termékmenedzsmentről szóló konferenciánkon Marty Cagan és Casey Winters is előadott. Egyetlen jeggyel immár az Impactre, az Amuse-ra és a Crunchra is be lehetett jutni.'),
    ('Seven years after MLOC.JS, Gergely Hodicska, Károly Varga and I founded CraftHub. We set it up as an independent spin-off of Prezi and IBM Budapest Lab, formerly Ustream.',
     'Hét évvel az MLOC.JS után Hodicska Gergellyel és Varga Károllyal megalapítottuk a CraftHubot. A Prezi és az IBM Budapest Lab (korábban Ustream) önálló spin-offjaként hoztuk létre.'),
    ('Reinforce went online in March. Our first online Craft started on May 27, and the sessions ran into June. We also held CraftHack and Hack&Heal online for the first time.',
     'Márciusban a Reinforce online költözött. Az első online Craftunk május 27-én kezdődött, és a program júniusba is átnyúlt. A CraftHacket és a Hack&Heal-t is ekkor rendeztük meg először online.'),
    ('In June we were back at the railway park for Craft, miniature train rides and all. For the first time, people could join us there or online. We gave CraftHack and Hack&Heal participants the same choice.',
     'Júniusban a Crafttal visszatértünk a vasúttörténeti parkba, kisvonatozással együtt. Először lehetett választani: a helyszínen vagy online tartani velünk. A CraftHack és a Hack&Heal résztvevői is ugyanígy választhattak.'),
    ('Two attendees laughing together, one with a laptop', 'Két nevető résztvevő, egyiküknél laptop'),
    ('Five conferences become Compass', 'Öt konferenciából lett a Compass'),
    ('People smiling in the Compass audience', 'Mosolygó emberek a Compass közönségében'),
    ('We held our tenth Craft at the railway museum, a decade after the first one at Bálna Budapest. Gergely Orosz, Kelly Shortridge and Richard Wiseman were among the speakers.',
     'A tizedik Craftot a vasúti múzeumban rendeztük, tíz évvel azután, hogy az elsőt a Bálna Budapestben tartottuk. Az előadók között volt Gergely Orosz, Kelly Shortridge és Richard Wiseman.'),
    ('We postponed the Compass summit and held two smaller sessions instead, one on AI in October and one on UX in November.',
     'A Compass summitot elhalasztottuk, helyette két kisebb sessiont tartottunk: októberben egyet az AI-ról, novemberben egyet a UX-ről.'),
    ('Compass returned as the AI & Data Summit. We spent November 12 on AI and November 13 on data. A separate UX session followed two weeks later.',
     'A Compass AI & Data Summit néven tért vissza. November 12-e az AI-ról, november 13-a az adatról szólt. Két héttel később egy külön UX session következett.'),
    ('Today we run two conferences, Craft and Compass. Craft reported 2,000+ attendees this year. We held the talks on June 4 and 5 at the Hungarian Railway Museum.',
     f'Ma két konferenciát szervezünk, a Craftot és a Compasst. A Craft idén 2{T}000+ résztvevőről számolt be. Az előadásokat június 4-én és 5-én tartottuk a Magyar Vasúttörténeti Parkban.'),
    ('The screen at Craft shows a speaker in a red hat', 'A Craft kivetítőjén egy piros kalapos előadó'),
    ('On October 1 and 2, we held Compass AI & Tech Summit under the glass roof of Eiffel Art Studios, a former railroad workshop. Compass reported 1,300+ attendees.',
     f'Október 1-jén és 2-án az Eiffel Műhelyház üvegteteje alatt, egy egykori vasúti javítóműhelyben rendeztük meg a Compass AI & Tech Summitot. A Compass 1{T}300+ résztvevőről számolt be.'),
    ('I’m a co-founder of CraftHub and head of relationships. As part of the Prezi team, I helped organize MLOC.JS in Budapest in 2013.',
     'A CraftHub társalapítója vagyok, és én felelek a kapcsolatokért. A Prezi csapatának tagjaként 2013-ban segítettem megszervezni Budapesten az MLOC.JS-t.'),
    ('In 2020, Gergely Hodicska, Károly Varga and I founded CraftHub. When I say “we” here, I mean the team that’s put on these conferences with me since the beginning.',
     '2020-ban Hodicska Gergellyel és Varga Károllyal megalapítottuk a CraftHubot. Amikor itt azt írom, hogy „mi”, azt a csapatot értem, amely a kezdetektől velem együtt rendezi ezeket a konferenciákat.'),
]:
    tr(en, hu)

# hreflang alternates
alt = '  <link rel="alternate" hreflang="en" href="https://baccifava.com/">\n  <link rel="alternate" hreflang="hu" href="https://baccifava.com/hu/">\n'
if 'hreflang="en" href="https://baccifava.com/"' not in t:
    rep('  <link rel="preload" as="image" href="../shared/photos/craft-2023-01.jpg"', alt + '  <link rel="preload" as="image" href="../shared/photos/craft-2023-01.jpg"')

open(DST, "w", encoding="utf-8").write(t)
print("ok", len(t))
for m in MISSING: print("not found:", m)


# ---- Leftover check: visible strings identical to the English page ----
# Prints every text node, alt, aria-label and title in hu/index.html that is also on the
# English page and still contains something other than names, numbers and conference names.
from html.parser import HTMLParser
NAME_TAGS = {'strong', 'h4', 'i', 'code', 'q'}     # names, company names, book and talk titles
ATTRS = ('alt', 'aria-label', 'title', 'content')
KNOWN = set("""Craft Conference Compass Tech Summit AI Data UX Session Sessions Stage Stretch Online Amuse Crunch
Impact Reinforce MLOC.JS RAMP Redefine CraftHack Hack&Heal JunctionX Budapest Médea Baccifava CraftHub Prezi
LogMeIn Ustream IBM Bosch BOSCH powered by & · / , ; : ( ) + * HU EN Magyar English Google Cloud Netflix AWS
Airbnb Uber JavaScript frontend ML ThoughtWorks Wise Morgan Stanley""".split())
IGNORE = {'#f3fdfd', 'December', 'width=device-width, initial-scale=1', 'JavaScript / frontend', 'UX / design', 'AI / ML'}
class Strings(HTMLParser):
    def __init__(self):
        super().__init__(); self.out = []; self.stack = []; self.skip = 0; self.names = set()
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style', 'symbol'): self.skip += 1
        if tag not in ('meta', 'link', 'img', 'br', 'input', 'use', 'path', 'rect', 'circle'): self.stack.append(tag)
        for k, v in attrs:
            if k in ATTRS and v and not (tag == 'meta' and k == 'content' and attrs[0][1] in ('viewport', 'theme-color')):
                self.out.append(f'@{k}: {v.strip()}')
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'symbol'): self.skip -= 1
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag: pass
    def handle_data(self, d):
        d = ' '.join(d.split())
        if not d or self.skip: return
        if self.stack and self.stack[-1] in NAME_TAGS:
            self.names.update(w for w in re.findall(r"[A-Za-zÀ-ž][\w.&'’-]*", d) if w[0].isupper())
        else: self.out.append(d)
def strings(html):
    p = Strings(); p.feed(html); NAMES.update(p.names); return p.out
NAMES = set()
def residue(s):
    body = s.split(': ', 1)[1] if s.startswith('@') else s
    toks = re.findall(r"[A-Za-zÀ-ž][\w.&'’-]*", body)
    if body in COUNTRY.values(): return []                  # country names spelled the same in Hungarian
    return [w for w in toks if w not in KNOWN and not (w[0].isupper() and w in NAMES) and not re.fullmatch(r'[A-Z]{1,3}', w)]
english = set(strings(open(SRC, encoding="utf-8").read()))
left = [s for s in dict.fromkeys(strings(t)) if s in english and s.split(': ', 1)[-1] not in IGNORE and residue(s)]
print(f"leftover English strings: {len(left)}")
for s in left: print("  EN?", s if "-v" in sys.argv else s[:160])
