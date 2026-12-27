const find = (selector, root = document) => root.querySelector(selector);
const all = selector => [...document.querySelectorAll(selector)];
const ruler = find('.ruler');
const years = all('.ruler a');
const chapters = all('.chapter');
const gallery = find('#gallery');
const viewer = find('#viewer');
const photos = all('figure:has(img)');
const thumbnails = find('.thumbnails');
let currentYear = 0;
let currentPhoto = 0;
const enlarge = document.documentElement.lang === 'hu' ? 'Fotó nagyítása: ' : 'Enlarge photo: ';

// Keep the active year visible within the narrow, scrollable ruler.
function followStory() {
  const marker = window.innerHeight * .34;
  let index = chapters.findLastIndex(section => section.getBoundingClientRect().top <= marker);
  if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2) {
    index = years.length - 1;
  }
  index = Math.max(0, index);
  if (currentYear === index) return;
  years[currentYear].removeAttribute('aria-current');
  currentYear = index;
  const link = years[index];
  link.setAttribute('aria-current', 'location');
  ruler.scrollLeft += link.getBoundingClientRect().left - ruler.getBoundingClientRect().left
    + (link.offsetWidth - ruler.clientWidth) / 2;
}

window.addEventListener('scroll', followStory, { passive: true });
window.addEventListener('resize', followStory);
window.addEventListener('pageshow', followStory);
window.addEventListener('hashchange', followStory);

function openDialog(dialog) {
  dialog.showModal();
  dialog.scrollTop = 0;
}

// On touch screens a tap on the cover photo straightens it and the contact note and zooms them in,
// instead of opening About (About and its links are in the menu).
const touch = matchMedia('(hover: none)');
const printWrap = find('.print-wrap');
all('[data-open]').forEach(button => {
  button.addEventListener('click', () => {
    if (touch.matches && button.classList.contains('print')) { printWrap.classList.toggle('zoom'); return; }
    openDialog(document.getElementById(button.dataset.open));
  });
});
document.addEventListener('click', event => {
  if (printWrap && !printWrap.contains(event.target)) printWrap.classList.remove('zoom');
});
window.addEventListener('scroll', () => printWrap && printWrap.classList.remove('zoom'), { passive: true });
all('[data-close], #overview a').forEach(button => {
  button.addEventListener('click', () => button.closest('dialog').close());
});
all('dialog').forEach(dialog => {
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const rect = dialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right ||
        event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  });
});

// The essay figures are the source for both the index and full-size views.
function caption(figure) {
  return find('figcaption', figure).lastChild.textContent;
}
function showPhoto(index) {
  currentPhoto = (index + photos.length) % photos.length;
  const photo = photos[currentPhoto];
  const image = find('img', photo).cloneNode();
  image.loading = 'eager';
  find('.frame').replaceChildren(image);
  find('.viewer-caption').textContent = caption(photo);
  find('.count').textContent = find('figcaption span', photo).textContent + ' / ' + photos.length;
  if (!viewer.open) openDialog(viewer);
}

photos.forEach((figure, index) => {
  const original = find('img', figure);
  original.style.maxWidth = original.getAttribute('width') + 'px';
  original.style.maxHeight = original.getAttribute('height') + 'px';
  const zoom = document.createElement('button');
  zoom.setAttribute('aria-label', enlarge + original.alt);
  const thumb = document.createElement('button');
  thumb.append(original.cloneNode(), caption(figure));
  thumbnails.append(thumb);
  original.replaceWith(zoom);
  zoom.append(original);
  for (const button of [zoom, thumb]) {
    button.addEventListener('click', () => showPhoto(index));
  }
});

find('.view-index').addEventListener('click', () => {
  viewer.close();
  if (!gallery.open) openDialog(gallery);
  const thumb = thumbnails.children[currentPhoto];
  thumb.focus({preventScroll: true});
  thumb.scrollIntoView({block: 'center', behavior: 'instant'});
});
find('.prev', viewer).addEventListener('click', () => showPhoto(currentPhoto - 1));
find('.next', viewer).addEventListener('click', () => showPhoto(currentPhoto + 1));
viewer.addEventListener('keydown', event => {
  if (event.key === 'ArrowLeft') showPhoto(currentPhoto - 1);
  if (event.key === 'ArrowRight') showPhoto(currentPhoto + 1);
});

const covers = [
  ['p74', 'Craft Conference, 2026'],
  ['p45', 'Craft Conference, 2023'],
  ['p41', 'Craft Conference, 2022'],
  ['p21', 'Compass, 2025'],
  ['p25', 'Compass, 2026']
];
let cover = 0;
function switchCover(direction) {
  cover = (cover + direction + covers.length) % covers.length;
  const [id, label] = covers[cover];
  const image = find('#' + id + ' img').cloneNode();
  image.loading = 'eager';
  find('.backdrop').replaceChildren(image);
  find('.cover-caption span').textContent = label;
}
find('.cover .prev').addEventListener('click', () => switchCover(-1));
find('.cover .next').addEventListener('click', () => switchCover(1));
find('.cover-caption').addEventListener('click', () => {
  showPhoto(photos.indexOf(document.getElementById(covers[cover][0])));
});

function onSwipe(area, change) {
  let start;
  area.addEventListener('touchstart', event => {
    start = event.touches.length === 1 ? event.touches[0] : null;
  }, {passive: true});
  area.addEventListener('touchend', event => {
    if (!start) return;
    const dx = event.changedTouches[0].clientX - start.clientX;
    const dy = event.changedTouches[0].clientY - start.clientY;
    if (Math.abs(dx) > Math.max(50, Math.abs(dy) * 2)) change(dx < 0 ? 1 : -1);
    start = null;
  }, {passive: true});
}
onSwipe(find('.cover'), switchCover);
onSwipe(find('.frame'), step => showPhoto(currentPhoto + step));
