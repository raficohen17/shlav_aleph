// Home page: highlight the chip of the section on screen (progressive enhancement; the anchors work without JS).
(function () {
  'use strict';
  const chips = [...document.querySelectorAll('.chips a[href^="#"]')];
  const byId = Object.fromEntries(chips.map((a) => [a.getAttribute('href').slice(1), a]));
  if (!('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      chips.forEach((a) => a.removeAttribute('aria-current'));
      const a = byId[e.target.id];
      if (a) { a.setAttribute('aria-current', 'true'); a.scrollIntoView({ block: 'nearest', inline: 'nearest' }); }
    });
  }, { rootMargin: '-30% 0px -60% 0px' });
  Object.keys(byId).forEach((id) => { const el = document.getElementById(id); if (el) io.observe(el); });
})();
