// Speaker world map: a hover / tap card per country, built from the JSON in #map-data.
(() => {
  const data = JSON.parse(document.getElementById('map-data')?.textContent || '{}');
  const cdata = JSON.parse(document.getElementById('map-data-co')?.textContent || '{}');
  let mode = 'speakers';
  const section = document.querySelector('.worldmap'), card = section?.querySelector('.map-card');
  if (!section || !card) return;
  const hu = document.documentElement.lang === 'hu';
  const T = hu ? { sp: 'előadó', of: 'az összesből', since: 'először', top: 'Néhány előadó', co: 'Cégek', rank: 'helyezés' }
               : { sp: 'speakers', sp1: 'speaker', of: 'of all speakers', since: 'since', top: 'Some of the speakers', co: 'Companies', rank: 'rank' };
  const total = Object.values(data).reduce((a, d) => a + d.n, 0);
  const fmt = n => n.toLocaleString(hu ? 'hu-HU' : 'en-US');
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const initials = n => n.split(/\s+/).filter(Boolean).map(w => w[0]).slice(0, 2).join('').toUpperCase();
  let faces = {};
  const base = document.querySelector('link[rel=icon]')?.getAttribute('href')?.replace(/logo\.svg$/, '') || '';
  fetch(base + 'shared/people/manifest.json').then(r => r.ok ? r.json() : {}).then(m => { faces = m || {}; }).catch(() => {});
  const avatar = n => faces[n]?.file
    ? `<img class="mc-face" src="${base}shared/people/${esc(faces[n].file)}" alt="" width="40" height="40" loading="lazy">`
    : `<span class="mc-face mc-initials" aria-hidden="true">${esc(initials(n))}</span>`;
  const TC = hu ? { cos: 'cég', apps: 'előadói fellépés', top: 'Top cégek', of: 'az összes cégből' }
                : { cos: 'companies', co1: 'company', apps: 'speaker appearances', top: 'Top companies', of: 'of all companies' };
  const ctotal = Object.values(cdata).reduce((a, d) => a + d.n, 0);
  function renderCo(iso) {
    const d = cdata[iso]; if (!d) return false;
    const share = d.n / ctotal * 100, mx = d.t[0]?.a || 1;
    card.innerHTML = `
      <div class="mc-head"><span class="mc-country">${d.fl ? `<img class="flag" src="${base}shared/flags/${esc(d.fl)}.svg" alt="" width="20" height="15">` : ''}${esc(d.c)}</span><span class="mc-rank">#${d.r}</span></div>
      <div class="mc-big"><b>${fmt(d.n)}</b> ${d.n === 1 && TC.co1 ? TC.co1 : TC.cos}</div>
      <div class="mc-bar" aria-hidden="true"><i style="width:${Math.max(share, 1.5).toFixed(1)}%"></i></div>
      <div class="mc-meta">${share < 1 ? share.toFixed(1) : Math.round(share)}% ${TC.of} · ${fmt(d.a)} ${TC.apps}</div>
      <p class="mc-label">${TC.top}</p>
      <ul class="mc-cos">${d.t.map(c => `<li>${c.l ? `<svg class="mc-logo" viewBox="0 0 24 24" aria-hidden="true"><path d="${esc(c.l)}"/></svg>` : `<span class="mc-logo mc-mono" aria-hidden="true">${esc(c.n.replace(/[^A-Za-z0-9]/g, '').slice(0, 2).toUpperCase() || '·')}</span>`}<strong>${esc(c.n)}</strong><span class="mc-cbar"><i style="width:${(c.a / mx * 100).toFixed(0)}%"></i></span><em>${c.a}</em></li>`).join('')}</ul>`;
    return true;
  }
  function render(iso) {
    if (mode === 'companies') return renderCo(iso);
    const d = data[iso]; if (!d) return false;
    const share = d.n / total * 100;
    card.innerHTML = `
      <div class="mc-head"><span class="mc-country">${d.fl ? `<img class="flag" src="${base}shared/flags/${esc(d.fl)}.svg" alt="" width="20" height="15">` : ''}${esc(d.c)}</span><span class="mc-rank" title="${T.rank}">#${d.r}</span></div>
      <div class="mc-big"><b>${fmt(d.n)}</b> ${d.n === 1 && T.sp1 ? T.sp1 : T.sp}</div>
      <div class="mc-bar" aria-hidden="true"><i style="width:${Math.max(share, 1.5).toFixed(1)}%"></i></div>
      <div class="mc-meta">${share < 1 ? share.toFixed(1) : Math.round(share)}% ${T.of}${d.f ? ` · ${hu ? `${d.f} óta` : `${T.since} ${d.f}`}` : ''}</div>
      <p class="mc-label">${T.top}</p>
      <ul class="mc-people">${d.p.map(p => `<li>${avatar(p.n)}<span><strong>${esc(p.n)}</strong><small>${esc(hu && p.wh || p.w)}</small></span><em>${esc(p.e)}</em></li>`).join('')}</ul>
      ${d.co.length ? `<p class="mc-label">${T.co}</p><div class="mc-chips">${d.co.map(c => `<span>${esc(c)}</span>`).join('')}</div>` : ''}`;
    return true;
  }
  let current = null, pinned = false;
  function place(x, y) {
    const r = section.getBoundingClientRect(), w = card.offsetWidth, h = card.offsetHeight;
    let left = x - r.left + 18, top = y - r.top + 18;
    if (left + w > r.width) left = x - r.left - w - 18;
    if (left < 0) left = Math.max(0, (r.width - w) / 2);
    const vb = window.innerHeight - r.top;  // keep inside the viewport vertically
    if (top + h > vb - 8) top = Math.max(y - r.top - h - 18, -r.top + 8);
    card.style.left = left + 'px'; card.style.top = top + 'px';
  }
  function show(path, x, y) {
    const iso = path.dataset.iso;
    if (mode + iso !== current) { if (!render(iso)) return; current = mode + iso; card.classList.remove('in'); void card.offsetWidth; }
    card.hidden = false; card.classList.add('in'); place(x, y);
    section.querySelectorAll('path.on').forEach(p => p.classList.remove('on'));
    section.querySelectorAll(`path[data-iso="${iso}"]`).forEach(p => p.classList.add('on'));
  }
  function hide() { card.hidden = true; current = null; pinned = false; section.querySelectorAll('path.on').forEach(p => p.classList.remove('on')); }
  section.querySelectorAll('path[data-iso]').forEach(p => { p.querySelector('title')?.remove(); p.setAttribute('tabindex', '0'); p.setAttribute('role', 'button'); p.setAttribute('aria-label', data[p.dataset.iso]?.c || ''); });
  section.addEventListener('pointermove', e => {
    if (e.pointerType !== 'mouse' || pinned) return;
    const p = e.target.closest?.('path[data-iso]');
    p ? show(p, e.clientX, e.clientY) : hide();
  });
  section.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse' && !pinned) hide(); });
  section.addEventListener('click', e => {
    const p = e.target.closest?.('path[data-iso]');
    if (p) { pinned = e.pointerType !== 'mouse' || pinned; show(p, e.clientX, e.clientY); e.stopPropagation(); }
  });
  section.addEventListener('focusin', e => {
    const p = e.target.closest?.('path[data-iso]'); if (!p) return;
    const b = p.getBoundingClientRect(); show(p, b.left + b.width / 2, b.top + b.height / 2);
  });
  document.addEventListener('click', e => { if (!card.contains(e.target)) hide(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') hide(); });
  // Speakers | Companies switch: recolor countries, swap summary, legend label and top-15 list
  section.querySelectorAll('[data-map]').forEach(b => b.addEventListener('click', e => {
    e.stopPropagation(); mode = b.dataset.map; hide();
    section.querySelectorAll('[data-map]').forEach(x => x.setAttribute('aria-pressed', x === b));
    section.querySelectorAll('[data-mode]').forEach(el => { el.hidden = el.dataset.mode !== mode; });
    section.querySelectorAll('path[data-iso]').forEach(p => { p.setAttribute('class', 'm' + (mode === 'companies' ? p.dataset.tc : p.dataset.ts)); });
  }));
})();
