const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const g = require('../quiz/grading.js');

test('normalizeText strips nikud, punctuation and spaces', () => {
  assert.equal(g.normalizeText('  הַחֲתוּלָה. '), 'החתולה');
  assert.equal(g.normalizeText('שְׁתֵּי   פְּעָמִים'), 'שתי פעמים');
  assert.equal(g.normalizeText('"שורש"'), 'שורש');
});

test('parseNumber accepts whole, negative and decimal numbers', () => {
  assert.equal(g.parseNumber(' 47 '), 47);
  assert.equal(g.parseNumber('0'), 0);
  assert.equal(g.parseNumber('4.5'), 4.5);
  assert.equal(g.parseNumber('16,2'), 16.2);
  assert.equal(g.parseNumber('-3'), -3);
  assert.equal(g.parseNumber('\u200e-108'), -108);
  assert.equal(g.parseNumber('\u22128'), -8);
  assert.equal(g.parseNumber('50,000'), 50000);
  assert.equal(g.parseNumber('4-'), null);
  assert.equal(g.parseNumber('ארבע'), null);
  assert.equal(g.parseNumber(''), null);
});

test('multiple choice uses the leading key letter', () => {
  const e = g.expectedAnswer('ב (19)', '', true);
  assert.equal(e.letter, 'ב');
  assert.ok(g.isCorrect(e, 'ב'));
  assert.ok(!g.isCorrect(e, 'ג'));
  assert.ok(!g.isCorrect(e, null));
  assert.throws(() => g.expectedAnswer('19', '', true));
});

test('stage B multiple choice uses the leading option number', () => {
  const e = g.expectedAnswer('3 (117)', '', true);
  assert.equal(e.letter, 'ג');
  assert.ok(g.isCorrect(e, 'ג'));
  assert.equal(g.expectedAnswer('1', '', true).letter, 'א');
  assert.equal(g.expectedAnswer('4 (4:40)', '', true).letter, 'ד');
  assert.throws(() => g.expectedAnswer('5', '', true));
  assert.throws(() => g.expectedAnswer('12 (x)', '', true));
});

test('testIdFromFile', () => {
  assert.deepEqual(g.testIdFromFile('test_3.html'), { id: '3', stage: 'A', track: 'g2a' });
  assert.deepEqual(g.testIdFromFile('test_b7.html'), { id: 'b7', stage: 'B', track: 'g2b' });
  assert.deepEqual(g.testIdFromFile('test_g3b2.html'), { id: 'g3b2', stage: 'B', track: 'g3b' });
  assert.deepEqual(g.testIdFromFile('test_g6t5.html'), { id: 'g6t5', stage: 'G6', track: 'g6' });
  assert.equal(g.testIdFromFile('test_g3a2.html'), null);
  assert.equal(g.testIdFromFile('reference_b.html'), null);
});

test('open answers: negative, decimal and clock-time keys', () => {
  const neg = g.expectedAnswer('\u200e-8', '', false);
  assert.ok(g.isCorrect(neg, '-8'));
  assert.ok(!g.isCorrect(neg, '8'));
  const dec = g.expectedAnswer('16.2', '', false);
  assert.ok(g.isCorrect(dec, '16.2') && g.isCorrect(dec, '16,2'));
  const time = g.expectedAnswer('21:47', '', false);
  assert.ok(g.isCorrect(time, '21:47'));
  assert.ok(!g.isCorrect(time, '21:57'));
  assert.equal(g.parseTime('9:75'), null);
});

test('testLabel names the grade, stage and number', () => {
  assert.equal(g.testLabel('4'), "כיתה ב' · שלב א' · מבחן 4");
  assert.equal(g.testLabel('b4'), "כיתה ב' · שלב ב' · מבחן 4");
  assert.equal(g.testLabel('g3b12'), "כיתה ג' · שלב ב' · מבחן 12");
  assert.equal(g.testLabel('g6t2'), "כיתה ו' · מבחן קבלה לחטיבה · מבחן 2");
  assert.equal(g.parseTestId('x1'), null);
});

test('partLabel groups stage A by subject and stage B by part number', () => {
  assert.equal(g.partLabel('פרק 4: היגיון'), 'פרק 4');
  assert.equal(g.partLabel('חֵלֶק רִאשׁוֹן: קִטְעֵי קְרִיאָה'), 'הבנת הנקרא');
  assert.equal(g.partLabel('חֵלֶק שֵׁנִי: שְׁאֵלוֹת בְּחֶשְׁבּוֹן'), 'חשבון');
  assert.equal(g.partLabel('חֵלֶק 4: מָה הַמִּסְפָּר הֶחָסֵר?'), 'חלק 4');
});

test('exact number from the key', () => {
  const e = g.expectedAnswer('83', '', false);
  assert.ok(g.isCorrect(e, '83'));
  assert.ok(!g.isCorrect(e, '38'), 'reversed digits are wrong, like the official scoring');
});

test('range and comparison rules', () => {
  const r = g.expectedAnswer('כל מספר מ-0 עד 4', 'range:0-4', false);
  assert.ok(g.isCorrect(r, '0') && g.isCorrect(r, '4'));
  assert.ok(!g.isCorrect(r, '5'));
  const gtle = g.expectedAnswer('27–80', 'gt:26,le:80', false);
  assert.ok(g.isCorrect(gtle, '27') && g.isCorrect(gtle, '80'));
  assert.ok(!g.isCorrect(gtle, '26') && !g.isCorrect(gtle, '81'));
});

test('multiple-of and even rules', () => {
  const m = g.expectedAnswer('', 'mult:5,lt:40', false);
  assert.ok(g.isCorrect(m, '20') && g.isCorrect(m, '35'));
  assert.ok(!g.isCorrect(m, '40') && !g.isCorrect(m, '21'));
  const ev = g.expectedAnswer('', 'even,gt:10', false);
  assert.ok(g.isCorrect(ev, '12') && !g.isCorrect(ev, '13') && !g.isCorrect(ev, '10'));
});

test('word answers accept listed forms without nikud', () => {
  const w = g.expectedAnswer('פעמיים', 'words:פעמיים|2 פעמים|שתי פעמים', false);
  assert.ok(g.isCorrect(w, 'פַּעֲמַיִים') || g.isCorrect(w, 'פעמיים'));
  assert.ok(g.isCorrect(w, ' 2 פעמים '));
  assert.ok(!g.isCorrect(w, 'פעם'));
});

test('unknown rule is rejected', () => {
  assert.throws(() => g.parseRule('between:1-3'));
});

test('formatTime', () => {
  assert.equal(g.formatTime(0), '00:00');
  assert.equal(g.formatTime(2400), '40:00');
  assert.equal(g.formatTime(61.9), '01:01');
});

// Every test in the repo must grade cleanly: question count = key rows, and every key parses.
test('all tests have a gradable answer key', () => {
  const dir = path.join(__dirname, '..', 'tests');
  const files = fs.readdirSync(dir).filter((f) => g.testIdFromFile(f));
  assert.ok(files.length >= 16);
  for (const f of files) {
    const html = fs.readFileSync(path.join(dir, f), 'utf8');
    const [main, key] = html.split(/class="answers[ "]/);
    const qs = [...main.matchAll(/<div([^>]*class="q[ "][^>]*)>[\s\S]*?(?=<div[^>]*class="q[ "]|<div class="page-break"|<p class="next|<p class="stop|<p class="end|$)/g)];
    const rows = [...key.matchAll(/<tr><td>[^<]*<\/td><td>([\s\S]*?)<\/td>/g)].map((m) => m[1].replace(/<[^>]+>/g, '').trim());
    assert.equal(qs.length, rows.length, f + ': questions vs key rows');
    qs.forEach((m, i) => {
      const accept = (/data-accept="([^"]*)"/.exec(m[1]) || [])[1] || '';
      const isMc = /class="(opts|fig-opts)/.test(m[0]);
      const e = g.expectedAnswer(rows[i], accept, isMc);
      if (!isMc && !accept) assert.ok(['num', 'time'].includes(e.type), `${f} item ${i + 1}: open item without data-accept must have a number or clock-time key, got "${rows[i]}"`);
    });
  }
});
