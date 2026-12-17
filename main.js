// Mobile nav toggle
const toggle = document.querySelector('.nav-toggle');
const navLinks = document.getElementById('nav-links');

if (toggle && navLinks) {
  toggle.addEventListener('click', () => {
    const open = navLinks.classList.toggle('is-open');
    toggle.setAttribute('aria-expanded', open);
  });

  // Close nav when a link is clicked
  navLinks.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => {
      navLinks.classList.remove('is-open');
      toggle.setAttribute('aria-expanded', 'false');
    });
  });
}

// About section "See more" toggle
document.querySelectorAll('.see-more-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const more = btn.previousElementSibling;
    const expanding = more.hidden;
    more.hidden = !expanding;
    btn.textContent = expanding ? 'See less' : 'See more';
    btn.setAttribute('aria-expanded', expanding);
  });
});

// Class description toggles
document.querySelectorAll('.class-toggle').forEach(btn => {
  btn.addEventListener('click', () => {
    const more = btn.previousElementSibling;
    const expanded = more.hidden;
    more.hidden = !expanded;
    btn.textContent = expanded ? 'Show less' : 'Show more';
    btn.setAttribute('aria-expanded', expanded);
  });
});

// Venue map — one marker per church, zoomed so all are visible
const venues = [
  { name: 'Morningside Parish Church', address: '2 Cluny Gardens, EH10 6BQ',
    classes: 'Vinyasa Flow (Thu) · Beginners (Fri)', latlng: [55.9243, -3.2087] },
  { name: 'Craiglockhart Parish Church', address: '1 Craiglockhart Drive North, EH14 1HS',
    classes: 'Vinyasa Flow (Tue morning &amp; evening)', latlng: [55.9216, -3.2427] },
  { name: 'Fairmilehead Parish Church', address: '1a Frogston Road West, EH10 7AA',
    classes: 'Vinyasa Flow (Mon morning, Wed evening)', latlng: [55.9016, -3.2035] },
];
const mapEl = document.getElementById('venue-map');
if (mapEl && typeof L !== 'undefined') {
  const map = L.map('venue-map', { scrollWheelZoom: false });
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    maxZoom: 19
  }).addTo(map);
  venues.forEach(v => {
    L.marker(v.latlng).addTo(map)
      .bindPopup(`<strong>${v.name}</strong><br>${v.address}<br><em>${v.classes}</em>`);
  });
  map.fitBounds(venues.map(v => v.latlng), { padding: [40, 40] });
}

// Footer year
const yearEl = document.getElementById('year');
if (yearEl) yearEl.textContent = new Date().getFullYear();

// Hide day columns with no classes.
// DOM: .momo-schedule__weekly > div (one per day, no class attr)
//   contains .momo-schedule-item when a class exists, otherwise a <p>No class</p>.
const noClassesMsg = document.querySelector('.momo-no-classes-week');

function hideEmptyDays() {
  const dayDivs = document.querySelectorAll('.momo-schedule__weekly > div');
  if (!dayDivs.length) return;
  let visibleCount = 0;
  dayDivs.forEach(dayDiv => {
    const hasClass = !!dayDiv.querySelector('.momo-schedule-item');
    dayDiv.style.display = hasClass ? '' : 'none';
    if (hasClass) visibleCount++;
  });
  if (noClassesMsg) noClassesMsg.hidden = visibleCount > 0;
}

setTimeout(hideEmptyDays, 500);
setTimeout(hideEmptyDays, 1500);
const momoEl = document.querySelector('[data-momo-schedule]');
if (momoEl) {
  let momoTimer;
  new MutationObserver(() => {
    clearTimeout(momoTimer);
    momoTimer = setTimeout(hideEmptyDays, 400);
  }).observe(momoEl, { childList: true, subtree: true });
}
