// Online quiz: renders a test from window.SHLAV_TESTS in the browser, grades it locally.
// Nothing is sent anywhere; progress is kept in this browser's localStorage only.
(function () {
  'use strict';

  const G = window.ShlavGrading;
  const TESTS = window.SHLAV_TESTS || [];
  // a track with minutes > 0 shows the real test's length as a limit; the others show elapsed time only
  const OPTION = 'ol.opts li, .fig-opts .fo';
  const QUESTION = '.q:not(.cell)'; // stage B marks the "?" figure cell with class q too
  const SHORT = { g2a: "ב' שלב א'", g2b: "ב' שלב ב'", g3b: "כיתה ג'", g6: "כיתה ו'" };
  const $ = (sel, el = document) => el.querySelector(sel);
  const trackOf = (test) => (G.parseTestId(test.id) || { track: G.TRACKS[0] }).track;
  const limitOf = (test) => (trackOf(test).minutes ? trackOf(test).minutes * 60 : Infinity);
  // a test with explanations (docs/learning/<id>.json) runs in learning mode by default:
  // every choice is explained right away. The child can switch it to test mode (timer, checking at the end).
  const isLearn = (test) => Array.isArray(test.learn);
  const MODE_LEARN = 'learn';
  const MODE_TEST = 'test';
  /** The mode a test opens in: the one saved with its answers, else learning when it has explanations. */
  function modeOf(test, saved) {
    if (!isLearn(test)) return MODE_TEST;
    return saved && saved.mode === MODE_TEST ? MODE_TEST : MODE_LEARN;
  }

  const ui = {
    picker: $('#picker'), list: $('#test-list'), runner: $('#runner'), paper: $('#paper'),
    title: $('#run-title'), timer: $('#timer'), progress: $('#progress'), instant: $('#instant'),
    submit: $('#submit'), restart: $('#restart'), back: $('#back'), pdf: $('#pdf-link'),
    summary: $('#summary'), all: $('#all-tests'), resume: $('#picker .resume-link'), fill: $('#progress-fill'), submit2: $('#submit-bottom'), menu: $('.menu'),
  };

  let current = null; // { test, items, startedAt, submitted, timerId }

  // ---------- storage (best effort) ----------
  const storeKey = (id) => 'shlav-quiz-' + id;
  function load(id) {
    try { return JSON.parse(localStorage.getItem(storeKey(id)) || 'null'); } catch (e) { return null; }
  }
  function save() {
    if (!current) return;
    const data = {
      answers: current.items.map((it) => it.response),
      startedAt: current.startedAt, submitted: current.submitted, mode: current.mode,
      elapsed: current.submitted ? current.elapsed : (Date.now() - current.startedAt) / 1000,
    };
    try { localStorage.setItem(storeKey(current.test.id), JSON.stringify(data)); } catch (e) { /* private mode */ }
  }
  function clear(id) { try { localStorage.removeItem(storeKey(id)); } catch (e) { /* ignore */ } }

  // ---------- picker ----------
  // one test card; returns the saved progress so the picker can offer "continue"
  function pickCard(t, track, tagLearn) {
    const saved = load(t.id);
    const li = document.createElement('li');
    li.className = 'pick';
    li.dataset.t = track;
    const n = saved && Array.isArray(saved.answers) ? saved.answers.filter((x) => x != null && String(x).trim() !== '').length : 0;
    const status = !saved ? '' : saved.submitted ? '<span class="pick-status done">✓ נבדק</span>' : n ? '<span class="pick-status">' + n + '/' + t.questions + ' בהתקדמות</span>' : '';
    li.innerHTML =
      '<a class="pick-btn' + (tagLearn && isLearn(t) ? ' learn' : '') + '" href="#test-' + t.id + '"><span class="pick-num">מבחן ' + G.parseTestId(t.id).num +
      (tagLearn && isLearn(t) ? ' <span class="learn-tag">לימודי</span>' : '') + '</span>' +
      '<span class="pick-meta">' + t.questions + ' שאלות</span>' + status + '</a>';
    ui.list.appendChild(li);
    return saved && !saved.submitted && n ? saved : null;
  }

  // onlyTrack: a track key from "#track-<key>" shows that track alone
  function renderPicker(onlyTrack) {
    ui.list.innerHTML = '';
    let resume = null; // the latest unfinished test
    G.TRACKS.filter((tr) => !onlyTrack || tr.key === onlyTrack).forEach((tr) => {
      const tests = TESTS.filter((t) => trackOf(t).key === tr.key);
      if (!tests.length) return;
      const head = document.createElement('li');
      head.className = 'pick-stage';
      head.dataset.t = tr.key;
      head.id = 'track-' + tr.key;
      head.innerHTML = '<h2>' + tr.grade + ' · ' + tr.stage + '</h2>';
      ui.list.appendChild(head);
      // learning tests first, under their own label, when only some tests of the track have explanations
      const mixed = tests.some(isLearn) && !tests.every(isLearn);
      const groups = mixed
        ? [['מבחני לימוד', 'הסבר מיד אחרי כל תשובה', tests.filter(isLearn)], ['מבחני תרגול', 'הבדיקה בסוף, כמו במבחן האמיתי', tests.filter((t) => !isLearn(t))]]
        : [[null, null, tests]];
      groups.forEach(([label, note, list]) => {
        if (label) {
          const sub = document.createElement('li');
          sub.className = 'pick-sub';
          sub.dataset.t = tr.key;
          sub.innerHTML = '<h3>' + label + '</h3><span>' + note + '</span>';
          ui.list.appendChild(sub);
        }
        list.forEach((t) => {
          const open = pickCard(t, tr.key, mixed);
          if (open && (!resume || open.startedAt > resume.at)) resume = { at: open.startedAt, t };
        });
      });
    });
    ui.resume.hidden = !resume;
    if (resume) { ui.resume.href = '#test-' + resume.t.id; ui.resume.textContent = 'להמשיך: ' + G.testLabel(resume.t.id) + ' ←'; }
    ui.all.hidden = !onlyTrack;
    document.querySelectorAll('.chips a[data-track]').forEach((a) => {
      if (a.dataset.track === onlyTrack) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
    });
  }

  // ---------- building a test ----------
  function partOf(el, headings) {
    let part = G.partLabel('');
    headings.forEach((h) => {
      if (h.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_FOLLOWING) part = G.partLabel(h.textContent);
    });
    return part;
  }

  // the heading's own subject, e.g. "סדרות" for "פרק 2: סדרות"
  function partTitleOf(el, headings) {
    let t = '';
    headings.forEach((h) => { if (h.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_FOLLOWING) t = h.textContent; });
    return (t.split(':')[1] || '').trim();
  }

  function buildTest(test) {
    const doc = new DOMParser().parseFromString('<div id="root">' + test.html + '</div>', 'text/html');
    const root = doc.getElementById('root');
    const key = root.querySelector('section.answers');
    const rows = key ? [...key.querySelectorAll('tr')].filter((tr) => tr.querySelector('td')) : [];
    root.querySelectorAll('section.cover, section.answers, .page-break, p.next, p.stop, p.end').forEach((n) => n.remove());

    const headings = [...root.querySelectorAll('h2, .part-title')];
    const qs = [...root.querySelectorAll(QUESTION)];
    if (qs.length !== rows.length) throw new Error('מספר השאלות לא תואם למפתח (' + qs.length + '/' + rows.length + ')');

    const items = qs.map((q, i) => {
      const cells = rows[i].querySelectorAll('td');
      const opts = q.querySelector('ol.opts, .fig-opts');
      const expected = G.expectedAnswer(cells[1].textContent, q.getAttribute('data-accept') || '', !!opts);
      const item = { el: q, expected, explain: cells[2] ? cells[2].innerHTML : '', part: partOf(q, headings), partTitle: partTitleOf(q, headings),
        num: (/^\s*(\d+)/.exec(q.textContent) || [0, i + 1])[1], response: null, input: null };
      q.dataset.idx = String(i);
      if (opts) {
        opts.setAttribute('role', 'radiogroup');
        [...q.querySelectorAll(OPTION)].forEach((li, j) => {
          li.dataset.letter = G.LETTERS[j];
          li.setAttribute('role', 'radio');
          li.setAttribute('aria-checked', 'false');
          li.tabIndex = 0;
        });
      } else {
        const blank = q.querySelector('.blank');
        const input = document.createElement('input');
        const isWord = expected.type === 'word';
        input.className = 'answer-input' + (isWord ? ' word' : '');
        input.type = 'text';
        input.autocomplete = 'off';
        // grade 6 answers can be negative or decimal: a full keyboard, so the keypad never hints at the sign
        const fullKeyboard = isWord || trackOf(test).key === 'g6';
        input.setAttribute('inputmode', fullKeyboard ? 'text' : 'numeric');
        input.setAttribute('aria-label', 'תשובה לשאלה');
        input.dir = isWord ? 'rtl' : 'ltr';
        if (blank) blank.replaceWith(input); else q.appendChild(input);
        item.input = input;
      }
      return item;
    });
    // printed numbers restart inside a part (per passage or task): every restart opens a new group
    const subs = [...root.querySelectorAll('h3')];
    let g = -1;
    items.forEach((it, i) => {
      const prev = items[i - 1];
      if (!prev || prev.part !== it.part || Number(it.num) <= Number(prev.num)) g += 1;
      it.group = g;
    });
    items.forEach((it) => {
      const groups = [...new Set(items.filter((x) => x.part === it.part).map((x) => x.group))];
      let h = '';
      subs.forEach((el) => {
        const after = el.compareDocumentPosition(it.el) & Node.DOCUMENT_POSITION_FOLLOWING;
        if (after) h = el.textContent;
      });
      const task = /משימה|מְשִׂימָה/.test(h) ? G.normalizeText(h.split(':')[0]) : '';
      it.sub = groups.length < 2 ? '' : task || 'קטע ' + (groups.indexOf(it.group) + 1);
    });
    return { root, items };
  }

  // ---------- running ----------
  function startTest(id) {
    const test = TESTS.find((t) => String(t.id) === String(id));
    if (!test) return showPicker();
    stopTimer();
    let built;
    try { built = buildTest(test); } catch (e) { alert('שגיאה בטעינת המבחן: ' + e.message); return showPicker(); }

    const saved = load(id);
    current = {
      test, items: built.items, submitted: false,
      // resume: count only the time spent in the test, not the time away from it
      startedAt: saved && !saved.submitted && saved.elapsed != null ? Date.now() - saved.elapsed * 1000 : saved && saved.startedAt ? saved.startedAt : Date.now(),
      elapsed: saved && saved.elapsed ? saved.elapsed : null,
    };
    current.mode = modeOf(test, saved);
    const learnOn = current.mode === MODE_LEARN;
    if (learnOn) built.items.forEach((it, i) => { it.learn = test.learn[i]; });
    ui.paper.innerHTML = '';
    if (isLearn(test)) ui.paper.appendChild(modeBanner(learnOn));
    ui.paper.appendChild(built.root);
    document.body.classList.toggle('learn', learnOn);
    ui.title.textContent = 'מבחן ' + G.parseTestId(test.id).num + ' · ' + SHORT[trackOf(test).key] + (learnOn ? ' · לימוד' : '');
    ui.back.title = 'מבחני ' + trackOf(test).grade + ' · ' + trackOf(test).stage;
    ui.submit2.hidden = false;
    ui.submit.textContent = 'סיום ובדיקה';
    document.body.classList.add('running');
    document.body.dataset.t = trackOf(test).key;
    ui.pdf.href = test.pdf;
    ui.summary.hidden = true;
    ui.summary.innerHTML = '';
    ui.paper.classList.remove('only-wrong');

    if (saved && Array.isArray(saved.answers)) {
      saved.answers.forEach((r, i) => { if (r != null && current.items[i]) setResponse(current.items[i], r, false); });
    }
    if (saved && saved.submitted) grade(false);
    else {
      current.items.forEach((it) => { if (it.learn && it.response != null && String(it.response).trim() !== '') showFeedback(it); });
      save(); startTimer();
    }

    ui.picker.hidden = true;
    ui.runner.hidden = false;
    updateProgress();
    window.scrollTo(0, 0);
  }

  // the mode line at the top of a test with explanations, with a button to the other mode
  function modeBanner(learnOn) {
    const banner = document.createElement('div');
    banner.className = 'learn-banner' + (learnOn ? '' : ' test-mode');
    banner.innerHTML = learnOn
      ? '<p><b>מצב לימוד:</b> אחרי כל תשובה מופיע הסבר – למה היא נכונה, או מה התשובה הנכונה ולמה. בוחרים פעם אחת בכל שאלה, ואין שעון.</p>' +
        '<button type="button" class="mode-switch" data-mode="' + MODE_TEST + '">לעבור למצב מבחן (שעון, בדיקה בסוף)</button>'
      : '<p><b>מצב מבחן:</b> כמו במבחן האמיתי – שעון, והבדיקה וההסברים בסוף.</p>' +
        '<button type="button" class="mode-switch" data-mode="' + MODE_LEARN + '">לעבור למצב לימוד (הסבר אחרי כל תשובה)</button>';
    return banner;
  }

  // switching mode starts the test over in the other mode
  function switchMode(mode) {
    if (!current) return;
    const answered = current.items.some((it) => it.response != null && String(it.response).trim() !== '');
    if (answered && !confirm('המעבר מתחיל את המבחן מההתחלה, והתשובות יימחקו. להמשיך?')) return;
    const id = current.test.id;
    try { localStorage.setItem(storeKey(id), JSON.stringify({ mode })); } catch (e) { /* private mode */ }
    startTest(id);
  }

  function setResponse(item, value, persist = true) {
    item.response = value;
    if (item.input) {
      item.input.value = value;
    } else {
      item.el.querySelectorAll(OPTION).forEach((li) => {
        const on = li.dataset.letter === value;
        li.classList.toggle('chosen', on);
        li.setAttribute('aria-checked', on ? 'true' : 'false');
      });
    }
    if (persist) {
      save();
      updateProgress();
      if ((ui.instant.checked || item.learn) && !current.submitted) showFeedback(item);
    }
  }

  function updateProgress() {
    if (!current) return;
    const answered = current.items.filter((it) => it.response != null && String(it.response).trim() !== '').length;
    ui.progress.textContent = answered + '/' + current.items.length;
    ui.fill.style.width = (100 * answered / current.items.length) + '%';
    ui.submit.classList.toggle('ready', answered === current.items.length);
  }

  // ---------- timer ----------
  function startTimer() {
    stopTimer();
    tick();
    current.timerId = setInterval(tick, 1000);
  }
  function stopTimer() { if (current && current.timerId) { clearInterval(current.timerId); current.timerId = null; } }
  function tick() {
    if (!current) return;
    const secs = current.elapsed != null && current.submitted ? current.elapsed : (Date.now() - current.startedAt) / 1000;
    const lim = limitOf(current.test);
    ui.timer.textContent = G.formatTime(secs) + (lim < Infinity ? ' / ' + G.formatTime(lim) : '');
    ui.timer.classList.toggle('over', secs > limitOf(current.test));
  }

  // ---------- grading ----------
  // learning test: why the chosen option is right, or why not plus the right one; then a tip
  function showLearnFeedback(item) {
    if (item.input) return showLearnTyped(item);
    const chosen = G.LETTERS.indexOf(item.response) + 1;
    const f = G.learnFeedback(item.learn, chosen);
    item.el.classList.toggle('is-right', f.ok);
    item.el.classList.toggle('is-wrong', !f.ok);
    item.el.classList.add('locked');
    item.el.querySelectorAll(OPTION).forEach((li) => {
      li.classList.toggle('correct', li.dataset.letter === G.LETTERS[f.key - 1]);
    });
    let fb = item.el.querySelector('.feedback');
    if (!fb) { fb = document.createElement('div'); fb.className = 'feedback learn-fb'; fb.setAttribute('role', 'status'); item.el.appendChild(fb); }
    const block = (head, cls, body) => '<div class="lf ' + cls + '"><p class="lf-head">' + head + '</p><p>' + G.richText(body) + '</p></div>';
    // stage A prints its options as א–ד, the other tracks as 1–4
    const name = (n) => (trackOf(current.test).key === 'g2a' ? G.LETTERS[n - 1] : String(n));
    fb.innerHTML =
      (!chosen ? block('— לא ענית. התשובה הנכונה: ' + name(f.key), 'right', item.learn.options[f.key - 1])
        : f.ok ? block('✓ נכון! תשובה ' + name(f.key), 'right', f.why)
          : block('✗ לא בדיוק. בחרת ' + name(chosen) + ':', 'wrong', f.why) + block('התשובה הנכונה: ' + name(f.key), 'right', f.right)) +
      (f.tip ? '<p class="lf-tip"><b>טיפ:</b> ' + G.richText(f.tip) + '</p>' : '');
    return f.ok;
  }

  // learning test, typed answer: right or not, then how to get the answer, then a tip
  function showLearnTyped(item) {
    const typed = item.response != null && String(item.response).trim() !== '';
    const ok = typed && G.isCorrect(item.expected, item.response);
    item.el.classList.toggle('is-right', ok);
    item.el.classList.toggle('is-wrong', !ok);
    item.el.classList.add('locked');
    item.input.readOnly = true;
    let fb = item.el.querySelector('.feedback');
    if (!fb) { fb = document.createElement('div'); fb.className = 'feedback learn-fb'; fb.setAttribute('role', 'status'); item.el.appendChild(fb); }
    const head = ok ? '✓ נכון!' : (typed ? '✗ לא בדיוק. ' : '— לא ענית. ') + 'התשובה: ' + escapeHtml(item.expected.display);
    fb.innerHTML = '<div class="lf right' + (ok ? '' : ' was-wrong') + '"><p class="lf-head">' + head + '</p><p>' + G.richText(item.learn.answer) + '</p></div>' +
      (item.learn.tip ? '<p class="lf-tip"><b>טיפ:</b> ' + G.richText(item.learn.tip) + '</p>' : '');
    return ok;
  }

  function showFeedback(item) {
    if (item.learn) return showLearnFeedback(item);
    const ok = G.isCorrect(item.expected, item.response);
    item.el.classList.toggle('is-right', ok);
    item.el.classList.toggle('is-wrong', !ok);
    item.el.querySelectorAll(OPTION).forEach((li) => {
      li.classList.toggle('correct', li.dataset.letter === item.expected.letter);
    });
    let fb = item.el.querySelector('.feedback');
    if (!fb) { fb = document.createElement('div'); fb.className = 'feedback'; item.el.appendChild(fb); }
    const unanswered = item.response == null || String(item.response).trim() === '';
    fb.innerHTML =
      '<strong>' + (ok ? '✓ נכון' : unanswered ? '— לא נענה' : '✗ לא נכון') + '</strong>' +
      (ok ? '' : ' · התשובה: <span class="ans">' + escapeHtml(item.expected.display) + '</span>') +
      (item.explain ? '<div class="explain">' + item.explain + '</div>' : '');
    return ok;
  }

  function grade(persist = true) {
    if (!current) return;
    if (persist || current.elapsed == null) current.elapsed = (Date.now() - current.startedAt) / 1000; // reopening a checked test keeps its time
    current.submitted = true;
    stopTimer();
    tick();
    const score = new Map(); // part label → [right, total], in test order
    current.items.forEach((it) => {
      const ok = showFeedback(it);
      if (!score.has(it.part)) score.set(it.part, [0, 0]);
      score.get(it.part)[1] += 1;
      if (ok) score.get(it.part)[0] += 1;
      if (it.input) it.input.readOnly = true;
    });
    current.items.forEach((it) => it.el.classList.add('locked'));
    const parts = [...score.entries()];
    const total = parts.reduce((s, [, v]) => s + v[0], 0);
    const over = current.elapsed > limitOf(current.test);
    const fullPart = (name) => {
      const it = current.items.find((x) => x.part === name);
      return it && it.partTitle && /\d/.test(name) ? name + ': ' + it.partTitle : name;
    };
    const pct = Math.round((100 * total) / current.items.length);
    const cheer = pct >= 85 ? 'כל הכבוד!' : pct >= 60 ? 'יופי של עבודה!' : 'כל תרגול מקדם!';
    const wrong = current.items.map((it, i) => ({ it, i })).filter(({ it }) => !it.el.classList.contains('is-right'));
    ui.summary.innerHTML =
      '<div class="res-top"><div class="ring" style="--p:' + pct + '"><b>' + pct + '<small>%</small></b></div>' +
      '<div><h2>' + cheer + '</h2><p class="res-score">' + total + ' מתוך ' + current.items.length + ' תשובות נכונות</p>' +
      '<p class="res-time">זמן: ' + G.formatTime(current.elapsed) + (over ? ' (יותר מ-' + trackOf(current.test).minutes + ' דקות)' : '') + '</p></div></div>' +
      '<ul class="res-parts">' + parts.map(([name, v]) => {
        const q = Math.round((100 * v[0]) / v[1]);
        return '<li><span class="rp-name">' + escapeHtml(fullPart(name)) + '</span><span class="rp-bar"><span style="width:' + q + '%"></span></span><span class="rp-num">' + v[0] + '/' + v[1] + '</span></li>';
      }).join('') + '</ul>' +
      (wrong.length ? '<div class="res-wrong"><p><strong>לחזור על ' + wrong.length + ' שאלות</strong> (מקווקו = לא נענתה)</p>' +
        [...new Set(wrong.map(({ it }) => it.group))].map((grp) => {
          const list = wrong.filter(({ it }) => it.group === grp);
          const first = list[0].it;
          const label = fullPart(first.part) + (first.sub ? ' – ' + first.sub : '');
          return '<div class="wrong-part"><span>' + escapeHtml(label) + '</span><div class="wrong-links">' + list.map(({ it, i }) => {
            const empty = it.response == null || String(it.response).trim() === '';
            return '<button type="button" data-goto="' + i + '"' + (empty ? ' class="empty"' : '') + ' aria-label="' + escapeHtml(label) + ', שאלה ' + it.num + (empty ? ', לא נענתה' : '') + '">' + it.num + '</button>';
          }).join('') + '</div></div>';
        }).join('') +
        '<label class="ow-toggle"><input type="checkbox" id="only-wrong"> להציג רק את הטעויות</label></div>' : '') +
      '<p class="hint">ליד כל שאלה מופיעים התשובה הנכונה, הסבר וטריק.</p>' +
      '<div class="res-actions"><button type="button" id="again">להתחיל שוב</button></div>';
    ui.summary.hidden = false;
    ui.submit.textContent = 'לתוצאה ↑';
    ui.submit2.hidden = true;
    if (persist) { save(); window.scrollTo({ top: 0, behavior: 'smooth' }); }
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  }

  // results screen: jump to a wrong question, show only wrong, restart
  ui.summary.addEventListener('click', (e) => {
    const go = e.target.closest('[data-goto]');
    if (go) { const it = current && current.items[Number(go.dataset.goto)]; if (it) it.el.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
    if (e.target.id === 'again') ui.restart.click();
  });
  ui.summary.addEventListener('change', (e) => {
    if (e.target.id === 'only-wrong') ui.paper.classList.toggle('only-wrong', e.target.checked);
  });

  // ---------- events ----------
  ui.paper.addEventListener('click', (e) => {
    const sw = e.target.closest('.mode-switch');
    if (sw) { switchMode(sw.dataset.mode); return; }
    const li = e.target.closest(OPTION);
    const q = li && li.closest(QUESTION);
    if (!q || !current || current.submitted) return; // options inside a worked example are not questions
    const item = current.items[Number(q.dataset.idx)];
    if (item.learn && item.response != null) return; // a learning question keeps its first choice
    setResponse(item, li.dataset.letter);
    if (item.learn) {
      const fb = item.el.querySelector('.feedback');
      if (fb && fb.getBoundingClientRect().bottom > window.innerHeight) fb.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
  });
  ui.paper.addEventListener('keydown', (e) => {
    const li = e.target.closest && e.target.closest(OPTION);
    if (li && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); li.click(); }
  });
  ui.paper.addEventListener('input', (e) => {
    if (!e.target.classList.contains('answer-input') || !current) return;
    const item = current.items[Number(e.target.closest('.q').dataset.idx)];
    item.response = e.target.value;
    save();
    updateProgress();
  });
  ui.paper.addEventListener('change', (e) => {
    if (!e.target.classList.contains('answer-input') || !current || current.submitted) return;
    const item = current.items[Number(e.target.closest('.q').dataset.idx)];
    if (item.learn ? String(item.response || '').trim() !== '' : ui.instant.checked) showFeedback(item);
  });

  ui.submit2.addEventListener('click', () => ui.submit.click());
  window.addEventListener('pagehide', save);
  let hiddenAt = null; // the clock stops while the tab is hidden
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) { save(); hiddenAt = Date.now(); return; }
    if (current && !current.submitted && hiddenAt && hiddenAt >= current.startedAt) { current.startedAt += Date.now() - hiddenAt; tick(); }
    hiddenAt = null;
  });
  ui.submit.addEventListener('click', () => {
    if (!current) return;
    if (current.submitted) { window.scrollTo({ top: 0, behavior: 'smooth' }); return; }
    const left = current.items.filter((it) => it.response == null || String(it.response).trim() === '').length;
    if (left && !confirm('נשארו ' + left + ' שאלות בלי תשובה. לסיים ולבדוק בכל זאת?')) return;
    grade();
  });
  ui.restart.addEventListener('click', () => {
    ui.menu.open = false;
    if (!current || !confirm('להתחיל את המבחן מההתחלה? התשובות יימחקו.')) return;
    const id = current.test.id;
    const mode = current.mode;
    clear(id);
    if (mode === MODE_TEST && isLearn(current.test)) { try { localStorage.setItem(storeKey(id), JSON.stringify({ mode })); } catch (e) { /* ignore */ } }
    ui.submit.disabled = false;
    startTest(id);
  });
  ui.back.addEventListener('click', () => { location.hash = current ? '#track-' + trackOf(current.test).key : ''; });

  function showPicker(onlyTrack) {
    stopTimer();
    current = null;
    ui.runner.hidden = true;
    ui.picker.hidden = false;
    document.body.classList.remove('running', 'learn');
    delete document.body.dataset.t;
    ui.submit.disabled = false;
    renderPicker(onlyTrack);
  }

  function route() {
    const test = /^#test-((?:g3b|g6t|b)?\d+)$/.exec(location.hash);
    const track = /^#track-(\w+)$/.exec(location.hash);
    if (test) { ui.submit.disabled = false; startTest(test[1]); } else showPicker(track ? track[1] : null);
  }
  window.addEventListener('hashchange', route);
  route();
})();
