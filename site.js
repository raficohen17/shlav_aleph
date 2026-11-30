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

// Home page: saved progress from the online quiz (localStorage written by quiz.js); nothing is sent anywhere.
(function () {
  'use strict';
  const read = (id) => { try { return JSON.parse(localStorage.getItem('shlav-quiz-' + id) || 'null'); } catch (e) { return null; } };
  let last = null;
  document.querySelectorAll('a.btn[href^="quiz.html#test-"]').forEach((a) => {
    const id = a.getAttribute('href').split('#test-')[1];
    const d = read(id);
    if (!d || !Array.isArray(d.answers)) return;
    const n = d.answers.filter((x) => x != null && String(x).trim() !== '').length;
    if (!n && !d.submitted) return;
    const card = a.closest('.card');
    const tag = document.createElement('span');
    tag.className = 'status' + (d.submitted ? ' done' : '');
    tag.textContent = d.submitted ? '✓ נבדק' : 'התחלתם: ' + n + '/' + d.answers.length;
    const num = card && card.querySelector('.num');
    if (num) num.after(tag);
    if (!d.submitted) { const t = d.startedAt || 0; if (!last || t > last.t) last = { t, href: a.getAttribute('href'), label: card.closest('section').querySelector('h2').innerText.trim() + ' · ' + (num ? num.textContent : '') }; }
  });
  if (last) {
    const host = document.getElementById('resume');
    if (host) { host.innerHTML = ''; const a = document.createElement('a'); a.className = 'resume-link'; a.href = last.href; a.textContent = 'להמשיך: ' + last.label + ' ←'; host.appendChild(a); host.hidden = false; }
  }
})();
