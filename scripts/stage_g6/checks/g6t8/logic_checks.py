# Brute-force uniqueness checks for the 10 logic items of test g6t8 (part 4).
import itertools


def q1():
    # L9 (prices of 5 games): train(white)>maze(blue)>castle(red)>bridge(green) ; submarine(yellow)>bridge. Which statement holds in ALL orders?
    names = ['white', 'blue', 'red', 'green', 'yellow']
    worlds = []
    for p in itertools.permutations(range(5)):
        w = dict(zip(names, p))
        if w['blue'] > w['red'] and w['green'] < w['red'] and w['yellow'] > w['green'] and w['white'] > w['blue']:
            worlds.append(w)
    opts = {1: lambda w: w['yellow'] > w['red'], 2: lambda w: w['white'] == 4,
            3: lambda w: w['yellow'] < w['blue'], 4: lambda w: w['green'] == 0}
    res = {k: all(f(w) for w in worlds) for k, f in opts.items()}
    print('Q1 worlds', len(worlds), res)
    assert [k for k, v in res.items() if v] == [4]


def q2():
    # L3: 6 seats. A next to B; C opposite B; D not next to A; E not next to C. Neighbours of E?
    N = 'ABCDEF'
    sols = set()
    count = 0
    adj = lambda x, y: (x - y) % 6 in (1, 5)
    for p in itertools.permutations(range(6)):
        s = dict(zip(N, p))
        if adj(s['A'], s['B']) and (s['C'] - s['B']) % 6 == 3 and not adj(s['D'], s['A']) and not adj(s['E'], s['C']):
            count += 1
            sols.add(frozenset(n for n in N if n != 'E' and adj(s[n], s['E'])))
    print('Q2 seatings', count, '(=6 rotations x 2 mirrors) neighbour sets of E:', sols)
    assert sols == {frozenset('BD')} and count == 12


def q3():
    # L10: 40 kids, 26 swim, 21 bike, 5 neither -> exactly one activity
    sol = set()
    for both in range(41):
        os_, ob = 26 - both, 21 - both
        if os_ >= 0 and ob >= 0 and both + os_ + ob + 5 == 40:
            sol.add(os_ + ob)
    print('Q3 exactly-one values:', sol)
    assert sol == {23}


def q4():
    # L2: exactly two between Ziv and Carmel; Talia immediately after Hen; Yahli not next to Ziv; Carmel before Talia.
    N = ['Ziv', 'Hen', 'Talia', 'Yahli', 'Carmel']
    sols = []
    for p in itertools.permutations(range(1, 6)):
        s = dict(zip(N, p))
        if abs(s['Ziv'] - s['Carmel']) == 3 and s['Talia'] == s['Hen'] + 1 and abs(s['Yahli'] - s['Ziv']) != 1 and s['Carmel'] < s['Talia']:
            sols.append(sorted(N, key=lambda n: s[n]))
    print('Q4 solutions:', sols)
    assert len(sols) == 1 and sols[0][0] == 'Yahli'


def q5():
    # L4: code of 3 different digits
    def fb(c, g):
        pl = sum(a == b for a, b in zip(c, g))
        return pl, len(set(c) & set(g)) - pl
    clues = [((5, 0, 3), (0, 1)), ((1, 0, 3), (0, 1)), ((0, 1, 2), (1, 0)), ((2, 8, 4), (0, 0)), ((5, 7, 3), (0, 2))]
    allc = list(itertools.permutations(range(10), 3))
    sols = [c for c in allc if all(fb(c, g) == f for g, f in clues)]
    print('Q5 solutions:', sols)
    assert sols == [(7, 1, 5)]
    for o in [(5, 1, 7), (7, 5, 1), (7, 1, 5), (3, 1, 5)]:
        print('   option', o, 'clues satisfied:', [fb(o, g) == f for g, f in clues])
    for d in range(5):
        print('   without clue', d + 1, '->', len([c for c in allc if all(fb(c, g) == f for k, (g, f) in enumerate(clues) if k != d)]), 'solutions')


def q6():
    # L5: Robi beeps iff tens digit > units digit ; Toto blinks iff divisible by 3. Query 57 -> only Toto.
    obs = {18: (0, 1), 66: (0, 1), 31: (1, 0), 65: (1, 0), 54: (1, 1), 93: (1, 1), 13: (0, 0), 35: (0, 0)}
    C = {}
    ds = lambda n: n // 10 + n % 10
    for k in range(2, 10):
        C[f'div{k}'] = lambda n, k=k: n % k == 0
    C['odd'] = lambda n: n % 2 == 1
    C['even'] = lambda n: n % 2 == 0
    C['t>u'] = lambda n: n // 10 > n % 10
    C['u>t'] = lambda n: n % 10 > n // 10
    C['t>=u'] = lambda n: n // 10 >= n % 10
    C['u>=t'] = lambda n: n % 10 >= n // 10
    C['dsum_even'] = lambda n: ds(n) % 2 == 0
    C['dsum_odd'] = lambda n: ds(n) % 2 == 1
    for t in range(2, 19):
        C[f'dsum>={t}'] = lambda n, t=t: ds(n) >= t
        C[f'dsum<{t}'] = lambda n, t=t: ds(n) < t
    for t in range(10, 101):
        C[f'n>={t}'] = lambda n, t=t: n >= t
        C[f'n<{t}'] = lambda n, t=t: n < t
    C['u_even'] = lambda n: n % 10 % 2 == 0
    C['u_odd'] = lambda n: n % 10 % 2 == 1
    C['t_even'] = lambda n: n // 10 % 2 == 0
    C['t_odd'] = lambda n: n // 10 % 2 == 1
    C['prime'] = lambda n: all(n % p for p in range(2, n))
    C['same'] = lambda n: n // 10 == n % 10
    for d in range(10):
        C[f'has{d}'] = lambda n, d=d: str(d) in str(n)
        C[f'u>={d}'] = lambda n, d=d: n % 10 >= d
        C[f't>={d}'] = lambda n, d=d: n // 10 >= d
        C[f'u<{d}'] = lambda n, d=d: n % 10 < d
        C[f't<{d}'] = lambda n, d=d: n // 10 < d
        C[f'diff>={d}'] = lambda n, d=d: abs(n // 10 - n % 10) >= d
    for t in range(0, 82):
        C[f'prod>={t}'] = lambda n, t=t: (n // 10) * (n % 10) >= t
    print('Q6 hypothesis family size', len(C))
    for who in (0, 1):
        ok = [k for k, f in C.items() if all(bool(f(n)) == bool(v[who]) for n, v in obs.items())]
        preds = {bool(C[k](57)) for k in ok}
        print('   ', ['Robi', 'Toto'][who], 'consistent hypotheses:', ok, '-> predictions for 57:', preds)
        assert preds == {bool(who)}


def q7():
    # L6: "the only daughter of this woman is the mother of my brother" (speaker: Roni).
    mother = {'Roni': 'Mom', 'Brother': 'Mom', 'Sister': 'Mom', 'Mom': 'GrandmaM', 'Dad': 'GrandmaP',
              'AuntP': 'GrandmaP', 'Cousin': 'AuntP'}
    female = {'Roni', 'Mom', 'GrandmaM', 'GrandmaP', 'AuntP', 'Sister', 'Cousin'}
    women = ['Mom', 'GrandmaM', 'GrandmaP', 'AuntP', 'Sister', 'Cousin', 'Roni']
    daughters = lambda w: [c for c, m in mother.items() if m == w and c in female]
    ok = [w for w in women if len(daughters(w)) == 1 and daughters(w)[0] == mother['Brother']]
    print('Q7 women satisfying the sentence:', ok)
    assert ok == ['GrandmaM']


def q8():
    # L1: all R (north grove) -> P (pine). some C (planted this year) are R. no P is F (sheds leaves).
    types = list(itertools.product([0, 1], repeat=4))  # (R,P,F,C)
    opts = {1: [], 2: [], 3: [], 4: []}
    n = 0
    for mask in range(1, 1 << 16):
        W = [t for i, t in enumerate(types) if mask >> i & 1]
        if not all(p for r, p, f, c in W if r):
            continue
        if not any(r and c for r, p, f, c in W):
            continue
        if any(p and f for r, p, f, c in W):
            continue
        n += 1
        opts[1].append(any(c and not f for r, p, f, c in W))      # some class pupil did not fail
        opts[2].append(all(p for r, p, f, c in W if c))           # all class pupils can program
        opts[3].append(all(r for r, p, f, c in W if not f))       # whoever did not fail is in robotics
        opts[4].append(all(not p for r, p, f, c in W if not r))   # not in robotics -> cannot program
    res = {k: all(v) for k, v in opts.items()}
    print('Q8 worlds', n, res)
    assert [k for k, v in res.items() if v] == [1]


def q9():
    # L7: one of three won. Ella: "Yuval won". Yuval: "I did not win". Daniel: "I won". Exactly one statement false.
    sols = []
    for w in ['Ella', 'Yuval', 'Daniel']:
        st = {'Ella': w == 'Yuval', 'Yuval': w != 'Yuval', 'Daniel': w == 'Daniel'}
        false_ones = [k for k, v in st.items() if not v]
        if len(false_ones) == 1:
            sols.append((w, false_ones[0]))
    print('Q9 (winner, speaker whose statement is false):', sols)
    assert sols == [('Daniel', 'Ella')]


def q10():
    # L8: two days ago: "in five days it will be Saturday". Day after tomorrow?
    D = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    sols = {D[(t + 2) % 7] for t in range(7) if D[(t - 2 + 5) % 7] == 'Sat'}
    print('Q10:', sols)
    assert sols == {'Fri'}


if __name__ == '__main__':
    for f in (q1, q2, q3, q4, q5, q6, q7, q8, q9, q10):
        f()
    print('ALL 10 LOGIC ITEMS: exactly one answer each')
