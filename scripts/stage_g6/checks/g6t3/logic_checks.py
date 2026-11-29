# Brute-force uniqueness checks for the 10 logic items of test ו3 (part 4).
# Each function enumerates ALL possibilities and asserts exactly one answer.
import itertools


def q1_sets():
    # 40 kids, 26 ceramics, 21 carpentry, 3 neither -> how many in both?
    sols = []
    for both in range(41):
        for only_c in range(41):
            for only_w in range(41):
                if only_c + both == 26 and only_w + both == 21 and only_c + only_w + both + 3 == 40:
                    sols.append((both, only_c, only_w))
    print('Q1 (both, onlyCeramics, onlyCarpentry):', sols)
    assert len(sols) == 1 and sols[0][0] == 10


def q2_code():
    clues = [((7, 1, 3), (1, 0)), ((3, 8, 2), (0, 1)), ((8, 2, 9), (0, 1)), ((0, 3, 2), (0, 2)), ((1, 6, 7), (0, 0))]

    def fb(g, c):
        p = sum(a == b for a, b in zip(g, c))
        return p, len(set(g) & set(c)) - p
    sols = [c for c in itertools.permutations(range(10), 3) if all(fb(g, c) == r for g, r in clues)]
    print('Q2 codes (720 candidates):', sols)
    assert sols == [(9, 0, 3)]
    for opt in [(9, 3, 0), (9, 0, 3), (9, 6, 3), (3, 0, 9)]:
        print('   option', opt, 'clues satisfied:', [fb(g, opt) == r for g, r in clues])


def q3_table():
    names = ['יובל', 'מיכל', 'עומר', 'שירה', 'איתמר', 'הגר']
    Y, M, O, S, I, H = range(6)
    adj = lambda a, b: (a - b) % 6 in (1, 5)
    opp = lambda a, b: (a - b) % 6 == 3
    sols = []
    for p in itertools.permutations(range(6)):  # p[person] = seat; all 720 seatings
        if adj(p[O], p[Y]) and adj(p[O], p[H]) and (p[O] - p[S]) % 6 in (2, 4) and not adj(p[Y], p[I]) and adj(p[M], p[S]):
            sols.append(p)
    ans = {names[[x for x in range(6) if opp(p[x], p[S])][0]] for p in sols}
    print('Q3 seatings:', len(sols), '= 6 rotations x', len(sols) // 6, 'mirror images; opposite Shira:', ans)
    assert ans == {'הגר'} and len(sols) == 12


def q4_liar():
    names = ['עדי', 'רז', 'תום']
    st = [lambda c: c == 1, lambda c: c != 1, lambda c: c == 0]  # Adi: Raz. Raz: not me. Tom: Adi.
    for c in range(3):
        print('   if', names[c], '-> liars:', [names[i] for i, s in enumerate(st) if not s(c)])
    ok = [names[c] for c in range(3) if sum(not s(c) for s in st) == 1]
    print('Q4 culprit:', ok)
    assert ok == ['עדי']


def q5_family():
    # Ori and his wife Michal have exactly one child, a son. "This woman's only daughter is the mother of my son."
    people = {  # candidate -> list of her daughters
        'אמא של אורי': ['אחות של אורי'],
        'אמא של אורי, בלי בנות': [],
        'אמא של מיכל': ['מיכל'],
        'אמא של מיכל, עם שתי בנות': ['מיכל', 'אחות של מיכל'],
        'מיכל': [],
        'אחות של מיכל': ['אחיינית'],
    }
    ok = [k for k, d in people.items() if d == ['מיכל']]
    print('Q5 woman:', ok)
    assert ok == ['אמא של מיכל']


def q6_rule():
    cases = {'נמר': (1, 0), 'ארנב': (1, 1), 'חתול': (0, 1), 'מחברת': (1, 0), 'שולחן': (0, 0), 'דלת': (0, 0),
             'פרפר': (1, 1), 'כיסא': (0, 1)}
    query = 'גיטרה'
    animals = {'נמר', 'ארנב', 'חתול', 'פרפר'}
    ab = 'אבגדהוזחטיכלמנסעפצקרשת'
    fin = {'ך': 'כ', 'ם': 'מ', 'ן': 'נ', 'ף': 'פ', 'ץ': 'צ'}
    norm = lambda w: ''.join(fin.get(c, c) for c in w)
    hyp = {}
    for L in ab:
        hyp['has ' + L] = lambda w, L=L: L in norm(w)
        hyp['no ' + L] = lambda w, L=L: L not in norm(w)
        hyp['starts ' + L] = lambda w, L=L: norm(w)[0] == L
        hyp['ends ' + L] = lambda w, L=L: norm(w)[-1] == L
    for k in range(2, 8):
        hyp['len==%d' % k] = lambda w, k=k: len(w) == k
        hyp['len>=%d' % k] = lambda w, k=k: len(w) >= k
        hyp['len<=%d' % k] = lambda w, k=k: len(w) <= k
    hyp['len odd'] = lambda w: len(w) % 2 == 1
    hyp['len even'] = lambda w: len(w) % 2 == 0
    hyp['animal'] = lambda w: w in animals
    hyp['not animal'] = lambda w: w not in animals
    hyp['repeated letter'] = lambda w: len(set(norm(w))) < len(w)
    for who, idx, want in (('Tamar', 0, True), ('Yoav', 1, False)):
        fit = [n for n, h in hyp.items() if all(bool(h(w)) == bool(r[idx]) for w, r in cases.items())]
        pred = {bool(hyp[n](query)) for n in fit}
        print('Q6', who, 'hypotheses tried:', len(hyp), 'consistent:', fit, 'prediction for query:', pred)
        assert fit and pred == {want}


def q7_syllogism():
    # All team members (R) wake before six (W). Some pupils of class 6-3 (C) do not wake before six.
    types = list(itertools.product([0, 1], repeat=3))  # (R, W, C)
    opts = {1: lambda U: all(t[0] for t in U if t[1]),
            2: lambda U: not any(t[0] and t[2] for t in U),
            3: lambda U: any(t[2] and not t[0] for t in U),
            4: lambda U: any(t[2] and t[0] for t in U)}
    nec = {k: True for k in opts}
    n = 0
    for r in range(1, 9):
        for U in itertools.combinations(types, r):
            if all(t[1] for t in U if t[0]) and any(t[2] and not t[1] for t in U):
                n += 1
                for k, f in opts.items():
                    if not f(U):
                        nec[k] = False
    print('Q7 models checked:', n, 'necessarily true:', nec)
    assert [k for k, v in nec.items() if v] == [3]


def q8_chain():
    # box weights; A=red, B=blue, G=green, D=yellow, H=white: red > blue, green < blue, yellow > green, yellow < red, white > red
    # option 3 = 'yellow is the third heaviest' (rank 2 of 0..4)
    A, B, G, D, H = range(5)
    ords = [w for w in itertools.permutations(range(5))
            if w[A] > w[B] and w[G] < w[B] and w[D] > w[G] and w[D] < w[A] and w[H] > w[A]]
    opts = {1: lambda w: w[D] > w[B], 2: lambda w: w[B] > w[D], 3: lambda w: w[D] == 2, 4: lambda w: w[G] < w[H]}
    res = {k: all(f(w) for w in ords) for k, f in opts.items()}
    print('Q8 consistent orders:', len(ords), 'necessarily true:', res)
    assert [k for k, v in res.items() if v] == [4]


def q9_days():
    days = ['ראשון', 'שני', 'שלישי', 'רביעי', 'חמישי', 'שישי', 'שבת']
    todays = [t for t in range(7) if days[(t - 1 - 3) % 7] == 'שבת']
    sols = [days[(t + 2 + 4) % 7] for t in todays]
    print('Q9 today:', [days[t] for t in todays], 'answer:', sols)
    assert sols == ['שלישי']


def q10_queue():
    names = ['מעיין', 'איתי', 'הדס', 'נדב', 'ליה']
    Ma, It, Ha, Na, Li = range(5)
    sols = []
    for p in itertools.permutations(range(1, 6)):  # p[person] = place
        if abs(p[Ma] - p[It]) == 3 and p[Ma] < p[Ha] and abs(p[Ha] - p[Na]) != 1 and p[Ma] != 1 and abs(p[Na] - p[Li]) == 2:
            sols.append([names[p.index(k)] for k in range(1, 6)])
    print('Q10 orders (120 candidates):', sols)
    assert len(sols) == 1 and sols[0][0] == 'נדב'


if __name__ == '__main__':
    for f in (q1_sets, q2_code, q3_table, q4_liar, q5_family, q6_rule, q7_syllogism, q8_chain, q9_days, q10_queue):
        f()
    print('ALL 10 LOGIC CHECKS PASSED')
