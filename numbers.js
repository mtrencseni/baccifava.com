// Local snapshot of ../shared/data for direct file viewing. Keep both Stretch
// editions distinct. Each row is [conference, edition, speakers, talks, workshops].
const programs = [
  ["MLOC.JS", "2013", 17, 17, 4],
  ["RAMP", "2013", 15, 14, 0],
  ["Stretch", "2013", 14, 12, 0],
  ["MLOC.JS", "2014", 15, 15, 0],
  ["Stretch", "2014", 17, 17, 0],
  ["Craft", "2014", 55, 53, 5],
  ["Redefine", "2014", 22, 19, 1],
  ["MLOC.JS", "2015", 11, 11, 3],
  ["Stretch", "2015", 21, 17, 2],
  ["Craft", "2015", 59, 53, 11],
  ["Amuse", "2015", 16, 15, 3],
  ["Crunch", "2015", 18, 16, 4],
  ["Stretch", "2016", 19, 15, 2],
  ["Craft", "2016", 75, 70, 20],
  ["Amuse", "2016", 14, 14, 3],
  ["Crunch", "2016", 32, 27, 4],
  ["Stretch", "2017", 18, 16, 3],
  ["Craft", "2017", 87, 70, 27],
  ["Amuse", "2017", 14, 14, 3],
  ["Crunch", "2017", 29, 24, 5],
  ["Stretch", "2018", 21, 18, 1],
  ["Craft", "2018", 99, 70, 29],
  ["Amuse", "2018", 14, 14, 3],
  ["Crunch", "2018", 30, 24, 5],
  ["Impact", "2018", 12, 14, 1],
  ["Craft", "2019", 81, 70, 24],
  ["Amuse", "2019", 15, 14, 3],
  ["Crunch", "2019", 27, 23, 5],
  ["Reinforce", "2019", 21, 15, 5],
  ["Stretch", "2020", 17, 16, 2],
  ["Stretch", "2020-online", 28, 20, 0],
  ["Stretch", "2021", 27, 18, 1],
  ["Craft", "2021", 84, 76, 9],
  ["Amuse", "2021", 10, 12, 0],
  ["Crunch", "2021", 21, 18, 1],
  ["Impact", "2021", 8, 7, 0],
  ["Reinforce", "2021", 27, 24, 1],
  ["Stretch", "2022", 14, 14, 0],
  ["Craft", "2022", 85, 79, 5],
  ["Amuse", "2022", 12, 12, 2],
  ["Crunch", "2022", 20, 16, 1],
  ["Impact", "2022", 5, 6, 0],
  ["Reinforce", "2022", 17, 16, 0],
  ["Craft", "2023", 89, 75, 13],
  ["Compass", "2023", 84, 77, 5],
  ["Craft", "2024", 91, 82, 6],
  ["Craft", "2025", 92, 83, 7],
  ["Compass", "2025", 16, 14, 1],
  ["Craft", "2026", 94, 93, 8],
  ["Compass", "2026", 63, 62, 8],
];

// Selected per_year_primary counts from topics.json, 2013 through 2026 (reversed below).
const subjects = {
  'JavaScript / frontend': [20, 19, 12, 4, 6, 2, 4, 0, 5, 4, 4, 2, 1, 0],
  'Backend / scaling': [12, 7, 8, 13, 12, 15, 12, 3, 12, 8, 6, 3, 7, 6],
  'Leadership': [10, 13, 17, 18, 21, 25, 9, 25, 22, 21, 18, 8, 10, 12],
  'Architecture': [0, 4, 11, 7, 11, 3, 12, 0, 8, 10, 14, 11, 8, 7],
  'UX / design': [0, 19, 19, 19, 17, 24, 15, 1, 12, 16, 18, 2, 0, 5],
  'Data': [0, 7, 20, 32, 22, 32, 27, 1, 21, 17, 21, 5, 9, 9],
  'Product': [1, 5, 6, 8, 4, 10, 7, 2, 12, 9, 18, 2, 3, 6],
  'AI / ML': [0, 0, 0, 1, 9, 8, 28, 1, 26, 19, 21, 16, 32, 97],
};

// Visible strings for the English (default) and Hungarian pages.
const strings = {
  en: {
    programs: year => `${year} programs`,
    edition: 'Edition', speakers: 'Speakers', talks: 'Talks', workshops: 'Workshops',
    february: 'Feb.', online: 'Online',
    chapter: year => `Read the ${year} chapter`,
    speakersByYear: 'Speaker appearances by year', talksByYear: 'Talks by year',
    topicsTable: (from, to) => `Sessions by topic, ${from} to ${to}`,
    topic: 'Topic', topics: {}
  },
  hu: {
    programs: year => `${year} programjai`,
    edition: 'Alkalom', speakers: 'Előadók', talks: 'Előadások', workshops: 'Workshopok',
    february: 'febr.', online: 'online',
    // Suffix by last digit: 2013-as, 2014-es, 2015-ös, 2016-os, 2020-as ...
    chapter: year => `Tovább a ${year}-${['as', 'es', 'es', 'as', 'es', 'ös', 'os', 'es', 'as', 'es'][year % 10]} fejezethez`,
    speakersByYear: 'Előadói fellépések évenként', talksByYear: 'Előadások évenként',
    topicsTable: (from, to) => `Programpontok témánként, ${from}–${to}`,
    topic: 'Téma',
    topics: {
      'Backend / scaling': 'Backend / skálázás', 'Leadership': 'Vezetés',
      'Architecture': 'Architektúra', 'Data': 'Adat', 'Product': 'Termék'
    }
  }
};
const text = document.documentElement.lang === 'hu' ? strings.hu : strings.en;

// Small line icons for the topic rows (24x24, stroke = currentColor)
const topicIcons = {
  'JavaScript / frontend': '<path d="M8 7 3 12l5 5M16 7l5 5-5 5M14 4l-4 16"/>',
  'Backend / scaling': '<rect x="3" y="4" width="18" height="6" rx="1.5"/><rect x="3" y="14" width="18" height="6" rx="1.5"/><path d="M7 7h.01M7 17h.01"/>',
  'Leadership': '<path d="m12 3 2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/>',
  'Architecture': '<path d="M3 21h18M5 21V10M19 21V10M9 21v-7M15 21v-7M2 10l10-6 10 6z"/>',
  'UX / design': '<path d="M12 21a9 9 0 1 1 9-9c0 2-1.5 3-3.5 3H15a2 2 0 0 0-1.5 3.3A2.2 2.2 0 0 1 12 21z"/><circle cx="7.5" cy="11" r="1"/><circle cx="11" cy="7" r="1"/><circle cx="16" cy="8.5" r="1"/>',
  'Data': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
  'Product': '<path d="M21 8 12 3 3 8v8l9 5 9-5zM3 8l9 5 9-5M12 13v8"/>',
  'AI / ML': '<rect x="5" y="7" width="14" height="12" rx="3"/><path d="M12 7V3M9 3h6M9.5 12h.01M14.5 12h.01M9.5 15.5h5M2 12v3M22 12v3"/>',
};
const topicIcon = name => topicIcons[name] ? `<svg class="topic-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${topicIcons[name]}</svg>` : '';

const colors = {
  Craft: '#2f7fc4', Compass: '#28609a', Stretch: '#3fa7a0', Amuse: '#b57bc8',
  Crunch: '#9dcaeb', Impact: '#e2b24a', Reinforce: '#6c7fd1',
  'MLOC.JS': '#5e7684', RAMP: '#8fa9b8', Redefine: '#8cc7a1'
};
const brands = Object.keys(colors);
// Most recent first: the charts start with 2026.
const calendar = [...new Set(programs.map(row => Number(row[1].slice(0, 4))))].sort((a, b) => b - a);
for (const name in subjects) subjects[name].reverse();
const key = name => `<i style="background:${colors[name]}" aria-hidden="true"></i>`;
const logoed = ['Craft', 'Compass', 'Stretch', 'Amuse', 'Crunch', 'Impact', 'Reinforce'];
find('.legend').innerHTML = brands.map(name => logoed.includes(name)
  ? `<span>${key(name)}<i class="lg-logo lg-${name.toLowerCase()}" style="background:${colors[name]}" role="img" aria-label="${name}"></i></span>`
  : `<span>${key(name)}${name}</span>`).join('');

const annualRows = calendar.map(year => {
  const entries = programs.filter(row => row[1].startsWith(year))
    .sort((a,b) => brands.indexOf(a[0]) - brands.indexOf(b[0]));
  const details = document.createElement('details');
  details.id = 'program-' + year;
  details.innerHTML = `
    <summary><span>${year}</span><svg viewBox="0 0 180 1" preserveAspectRatio="none" aria-hidden="true"></svg><b></b></summary>
    <table aria-label="${text.programs(year)}">
      <thead><tr><th scope="col">${text.edition}</th><th scope="col">${text.speakers}</th><th scope="col">${text.talks}</th><th scope="col">${text.workshops}</th></tr></thead>
      <tbody>${entries.map(([name,edition,speakers,talks,workshops]) => {
        const label = year === 2020 ? (edition === '2020' ? text.february : text.online) : '';
        return `<tr><th scope="row">${key(name)}${name} ${label}</th><td>${speakers}</td><td>${talks}</td><td>${workshops}</td></tr>`;
      }).join('')}</tbody>
    </table>
    <a class="return" href="#y${year}"><svg class="icon up" aria-hidden="true"><use href="#arrow"/></svg>${text.chapter(year)}</a>`;
  find('#stacks').append(details);
  return { entries, details };
});

function drawPrograms(metric) {
  const showSpeakers = metric === 'speakers';
  find('#program .chart-label').textContent = showSpeakers ? text.speakersByYear : text.talksByYear;
  all('.switch button').forEach(button => button.setAttribute('aria-pressed', button.dataset.metric === metric));
  for (const {entries, details} of annualRows) {
    let total = 0;
    find('svg', details).innerHTML = entries.map(([name, edition, speakers, talks]) => {
      const value = showSpeakers ? speakers : talks;
      const start = total;
      total += value;
      return `<rect x="${start}" width="${value}" height="1" fill="${colors[name]}"><title>${name} ${edition}: ${value}</title></rect>`;
    }).join('');
    find('summary b', details).textContent = total;
  }
}
all('.switch button').forEach(button => button.addEventListener('click', () => drawPrograms(button.dataset.metric)));
drawPrograms('speakers');
// Open the most recent year by default so readers notice the rows expand.
if (annualRows[0] && !location.hash) annualRows[0].details.open = true;

// Open the linked year before the browser scrolls to it, including on deep links.
function revealProgram(hash) {
  const row = annualRows.find(({details}) => '#' + details.id === hash);
  if (row) row.details.open = true;
}
all('.year-stats').forEach(link => {
  link.hash = 'program-' + link.closest('.chapter').id.slice(1);
  link.addEventListener('click', () => revealProgram(link.hash));
});
window.addEventListener('hashchange', () => revealProgram(location.hash));
revealProgram(location.hash);

// Keep the numbers as table text. On narrow screens, repeat the topic labels
// and year headings in two blocks so the entire scale stays visible.
const narrowTopics = matchMedia('(max-width: 860px)');
function drawTopics() {
  const block = narrowTopics.matches ? 7 : calendar.length;
  const tables = [];
  for (let i = 0; i < calendar.length; i += block) {
    const range = calendar.slice(i, i + block);
    const heading = range.map(year =>
      `<th scope="col" aria-label="${year}">${narrowTopics.matches ? '’' + String(year).slice(2) : year}</th>`
    ).join('');
    const rows = Object.entries(subjects).map(([name, counts]) => {
      const cells = counts.slice(i, i + block).map(count => {
        const level = [1, 5, 10, 15, 20, 25, 30, 50].filter(limit => count >= limit).length;
        return `<td class="tone-${level}">${count}</td>`;
      }).join('');
      return `<tr><th scope="row">${topicIcon(name)}${text.topics[name] || name}</th>${cells}</tr>`;
    }).join('');
    tables.push(`<table aria-label="${text.topicsTable(range[0], range.at(-1))}">
      <thead><tr><th scope="col">${text.topic}</th>${heading}</tr></thead><tbody>${rows}</tbody></table>`);
  }
  find('#topics').innerHTML = tables.join('');
}
narrowTopics.addEventListener('change', drawTopics);
drawTopics();
