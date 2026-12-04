/* ==========================================================
   Thoddoo Island Life: site settings
   Put the guesthouse WhatsApp number here, digits only with
   country code, e.g. '9607771234'. Until it is set, booking
   buttons open the Booking.com page instead.
   ========================================================== */
const WHATSAPP_NUMBER = '';
const BOOKING_URL = 'https://www.booking.com/hotel/mv/thoddoo-island-life.html';

const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];

/* ---------- WhatsApp links ---------- */
function waLink(text) {
  if (!WHATSAPP_NUMBER) return BOOKING_URL;
  return `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(text || 'Hello Thoddoo Island Life! I would like to ask about a stay.')}`;
}
$$('[data-wa]').forEach(a => {
  a.href = waLink();
  a.target = '_blank';
  a.rel = 'noopener';
});
if (WHATSAPP_NUMBER) {
  $$('.wa-text').forEach(a => (a.textContent = '+' + WHATSAPP_NUMBER.replace(/^(\d{3})(\d{3})(\d+)/, '$1 $2 $3')));
}

/* ---------- Header ---------- */
const header = $('.site-header');
const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 40);
onScroll();
window.addEventListener('scroll', onScroll, { passive: true });

const menuBtn = $('#menuBtn');
menuBtn.addEventListener('click', () => {
  const open = document.body.classList.toggle('menu-open');
  menuBtn.setAttribute('aria-expanded', open);
});
$$('#navLinks a').forEach(a => a.addEventListener('click', () => {
  document.body.classList.remove('menu-open');
  menuBtn.setAttribute('aria-expanded', 'false');
}));

/* Highlight the nav link of the section in view */
const navMap = new Map($$('#navLinks a').map(a => [a.getAttribute('href').slice(1), a]));
const sectionObserver = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (e.isIntersecting && navMap.has(e.target.id)) {
      navMap.forEach(a => a.classList.remove('active'));
      navMap.get(e.target.id).classList.add('active');
    }
  });
}, { rootMargin: '-45% 0px -50% 0px' });
$$('section[id]').forEach(s => sectionObserver.observe(s));

/* ---------- Reveal on scroll ---------- */
const revealer = new IntersectionObserver(entries => {
  entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); revealer.unobserve(e.target); } });
}, { threshold: 0.12 });
$$('.reveal').forEach(el => revealer.observe(el));

/* Play the marine video only while it is on screen */
$$('video[data-autoplay]').forEach(v => {
  new IntersectionObserver(([e]) => { e.isIntersecting ? v.play().catch(() => {}) : v.pause(); }, { threshold: 0.3 }).observe(v);
});

/* ---------- Photos ---------- */
const P = n => `assets/${n}.jpg`;
const ROOM_SETS = {
  room1: ['il80', 'il13', 'il93', 'il58', 'il64', 'il57', 'il72', 'il79', 'il47'],
  room2: ['il63', 'il96', 'il92', 'il04', 'il05', 'il06', 'il60', 'il94', 'il11'],
  room3: ['il09', 'il08', 'il95', 'il07', 'il76', 'il68', 'il69', 'il59'],
};
const ROOM_NAMES = { room1: 'Deluxe Double Room', room2: 'Deluxe Double or Twin Room with Balcony', room3: 'Deluxe Double or Twin Room' };

const GALLERY = {
  rooms: ['il05', 'il80', 'il63', 'il04', 'il09', 'il64', 'il06', 'il58', 'il60', 'il93', 'il07', 'il77', 'il94', 'il57', 'il08', 'il79', 'il92', 'il76', 'il66', 'il68', 'il72', 'il78', 'il95', 'il59'],
  guesthouse: ['il15', 'il13', 'il02', 'il11', 'il14', 'il96', 'il01', 'il47', 'il10', 'il62', 'il48', 'il61', 'il03', 'il26', 'il81'],
  food: ['il75', 'il70', 'il49', 'il24', 'il33', 'il16', 'il23', 'il73', 'il36', 'il71', 'il85', 'il28', 'il89', 'il34', 'il86', 'il40', 'il67', 'il41', 'il90', 'il25', 'il74', 'il32'],
  island: ['thoddoo-lagoon', 'il52', 'il53', 'thoddoo-turtle', 'il29', 'il18', 'il37', 'thoddoo-beach-aerial', 'il17', 'il20', 'thoddoo-farms', 'il51', 'il50', 'il43', 'il56', 'thoddoo-palm-path', 'il45', 'il35', 'il21', 'il54', 'il39', 'thoddoo-sunset-beach', 'il46', 'il19', 'il44', 'il27', 'il12', 'il55', 'il31', 'il38', 'il65', 'thoddoo-farm-lane', 'il87', 'il88', 'il84', 'il22', 'il42', 'thoddoo-speedboat', 'il30', 'thoddoo-aerial', 'thoddoo-palm-sunset', 'thoddoo-lagoon-beach'],
};
const LABEL = { rooms: 'Rooms', guesthouse: 'Guesthouse', food: 'Food & dining', island: 'Island & trips' };

/* ---------- Lightbox ---------- */
const lb = $('#lightbox');
const lbImg = $('img', lb);
const lbCap = $('figcaption', lb);
let lbList = [], lbIdx = 0;
function openLB(list, idx) {
  lbList = list; lbIdx = idx; showLB();
  lb.hidden = false; document.body.style.overflow = 'hidden';
}
function showLB() {
  const item = lbList[lbIdx];
  lbImg.src = P(item.src); lbImg.alt = item.cap;
  lbCap.textContent = `${item.cap} · ${lbIdx + 1} / ${lbList.length}`;
}
function closeLB() { lb.hidden = true; document.body.style.overflow = ''; }
const step = d => { lbIdx = (lbIdx + d + lbList.length) % lbList.length; showLB(); };
$('.lb-close', lb).onclick = closeLB;
$('.lb-prev', lb).onclick = () => step(-1);
$('.lb-next', lb).onclick = () => step(1);
lb.addEventListener('click', e => { if (e.target === lb) closeLB(); });
document.addEventListener('keydown', e => {
  if (lb.hidden) return;
  if (e.key === 'Escape') closeLB();
  if (e.key === 'ArrowLeft') step(-1);
  if (e.key === 'ArrowRight') step(1);
});
let tx = 0;
lb.addEventListener('touchstart', e => (tx = e.touches[0].clientX), { passive: true });
lb.addEventListener('touchend', e => { const dx = e.changedTouches[0].clientX - tx; if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1); });

/* Room galleries */
Object.entries(ROOM_SETS).forEach(([key, list]) => {
  const items = list.map(src => ({ src, cap: ROOM_NAMES[key] }));
  $$(`[data-gallery="${key}"] button`).forEach(b => b.addEventListener('click', () => openLB(items, +b.dataset.index)));
  $$(`[data-open-gallery="${key}"]`).forEach(b => b.addEventListener('click', () => openLB(items, 0)));
});

/* Masonry gallery with filters */
const masonry = $('#masonry');
const moreBtn = $('#moreBtn');
let filter = 'all', shown = 16;
function currentList() {
  if (filter !== 'all') return GALLERY[filter].map(src => ({ src, cap: LABEL[filter] }));
  // interleave categories so "All" shows a mix
  const out = [], keys = Object.keys(GALLERY), max = Math.max(...keys.map(k => GALLERY[k].length));
  for (let i = 0; i < max; i++) keys.forEach(k => GALLERY[k][i] && out.push({ src: GALLERY[k][i], cap: LABEL[k] }));
  return out;
}
function renderGallery() {
  const list = currentList();
  masonry.innerHTML = '';
  list.slice(0, shown).forEach((item, i) => {
    const b = document.createElement('button');
    b.innerHTML = `<img src="${P(item.src)}" alt="${item.cap}" loading="lazy">`;
    b.onclick = () => openLB(list, i);
    masonry.appendChild(b);
  });
  moreBtn.hidden = shown >= list.length;
}
$$('.filters button').forEach(btn => btn.addEventListener('click', () => {
  $$('.filters button').forEach(b => b.classList.remove('on'));
  btn.classList.add('on'); filter = btn.dataset.filter; shown = 16; renderGallery();
}));
moreBtn.addEventListener('click', () => { shown += 16; renderGallery(); });
renderGallery();

/* ---------- Reviews slider ---------- */
const track = $('#rvTrack');
const cards = $$('.rv', track);
const count = $('#rvCount');
const cardStep = () => cards[0].getBoundingClientRect().width + 22;
const updateCount = () => {
  const i = Math.round(track.scrollLeft / cardStep());
  count.textContent = `${Math.min(i + 1, cards.length)} / ${cards.length}`;
};
$('#rvPrev').onclick = () => track.scrollBy({ left: -cardStep(), behavior: 'smooth' });
$('#rvNext').onclick = () => {
  const atEnd = track.scrollLeft + track.clientWidth >= track.scrollWidth - 5;
  track.scrollTo({ left: atEnd ? 0 : track.scrollLeft + cardStep(), behavior: 'smooth' });
};
track.addEventListener('scroll', updateCount, { passive: true });

/* ---------- Booking forms ---------- */
const today = new Date().toISOString().slice(0, 10);
$$('input[type="date"]').forEach(i => (i.min = today));
const bookForm = $('#book');

// keep check-out after check-in
$$('form').forEach(f => {
  const inp = f.elements.in, out = f.elements.out;
  if (!inp || !out) return;
  inp.addEventListener('change', () => {
    out.min = inp.value;
    if (!out.value || out.value <= inp.value) {
      const d = new Date(inp.value); d.setDate(d.getDate() + 3);
      out.value = d.toISOString().slice(0, 10);
    }
  });
});

// "Request this room" buttons preselect the room
$$('[data-pick-room]').forEach(a => a.addEventListener('click', () => { bookForm.elements.room.value = a.dataset.pickRoom; }));
$$('[data-pick-note]').forEach(a => a.addEventListener('click', () => { bookForm.elements.note.value = a.dataset.pickNote; }));

// Hero quick form: copy values into the main form and scroll there
$('#quickBook').addEventListener('submit', e => {
  e.preventDefault();
  const q = e.target.elements;
  bookForm.elements.in.value = q.in.value;
  bookForm.elements.out.value = q.out.value;
  const g = q.guests.value;
  bookForm.elements.adults.value = parseInt(g, 10) || 2;
  const kids = g.match(/(\d) child/);
  bookForm.elements.kids.value = kids ? kids[1] : 0;
  bookForm.scrollIntoView({ behavior: 'smooth', block: 'start' });
  setTimeout(() => bookForm.elements.name.focus({ preventScroll: true }), 700);
});

const fmt = v => v ? new Date(v).toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' }) : '-';
bookForm.addEventListener('submit', e => {
  e.preventDefault();
  const f = bookForm.elements;
  const nights = f.in.value && f.out.value ? Math.round((new Date(f.out.value) - new Date(f.in.value)) / 864e5) : '';
  const msg = [
    'Hello Thoddoo Island Life! I would like to check availability.',
    '',
    `Name: ${f.name.value}`,
    `Check-in: ${fmt(f.in.value)}`,
    `Check-out: ${fmt(f.out.value)}${nights ? ` (${nights} nights)` : ''}`,
    `Room: ${f.room.value}`,
    `Guests: ${f.adults.value} adult(s), ${f.kids.value} child(ren)`,
    f.note.value ? `Note: ${f.note.value}` : '',
  ].filter(Boolean).join('\n');
  window.open(waLink(msg), '_blank', 'noopener');
});

/* ---------- Book-direct popup (once per visitor, after 25 s) ---------- */
const popup = $('#popup');
const closePopup = () => { popup.hidden = true; try { localStorage.setItem('til-popup', '1'); } catch (e) {} };
let seen = false;
try { seen = localStorage.getItem('til-popup'); } catch (e) {}
if (!seen) setTimeout(() => { if (lb.hidden && !document.body.classList.contains('menu-open')) popup.hidden = false; }, 25000);
$('.lb-close', popup).onclick = closePopup;
$('.later', popup).onclick = closePopup;
$('[data-wa]', popup).addEventListener('click', closePopup);
popup.addEventListener('click', e => { if (e.target === popup) closePopup(); });

$('#year').textContent = new Date().getFullYear();
