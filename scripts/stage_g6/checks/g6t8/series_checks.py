# Series checks for test g6t8 (part 2): the intended rule reproduces every shown term and the answer,
# and no other simple rule from a family fits all shown terms with a different next value.
from fractions import Fraction as F
import itertools

SER = {
    1: ([7, 9, 13, 19, 27, 37], 49),
    2: ([6, 39, 18, 35, 54, 31, 162], 27),
    3: ([2, 9, 11, 20, 31, 51], 82),
    6: ([8, 15, 24, 35, 48], 63),
    7: ([5, 12, 26, 54, 110], 222),
    8: ([F(1, 5), 1, 5, 25], 125),
    9: ([47, 36, 25, 14, 3], -8),
}


def intended(k, s):
    n = len(s)
    if k == 1:
        out = [7]
        d = 2
        while len(out) < n + 1:
            out.append(out[-1] + d); d += 2
    elif k == 2:
        out = []
        a, b = 6, 39
        for i in range(n + 1):
            if i % 2 == 0:
                out.append(a); a *= 3
            else:
                out.append(b); b -= 4
    elif k == 3:
        out = [2, 9]
        while len(out) < n + 1:
            out.append(out[-1] + out[-2])
    elif k == 6:
        out = [(i + 3) ** 2 - 1 for i in range(n + 1)]
    elif k == 7:
        out = [5]
        while len(out) < n + 1:
            out.append(out[-1] * 2 + 2)
    elif k == 8:
        out = [F(1, 5)]
        while len(out) < n + 1:
            out.append(out[-1] * 5)
    elif k == 9:
        out = [47 - 11 * i for i in range(n + 1)]
    return out


def alt_rules(s):
    """Return {rule name: next value} for every simple rule that fits all shown terms."""
    s = [F(x) for x in s]
    n = len(s)
    fits = {}
    d = [s[i + 1] - s[i] for i in range(n - 1)]
    if len(set(d)) == 1:
        fits['constant difference'] = s[-1] + d[0]
    if all(x != 0 for x in s):
        r = [s[i + 1] / s[i] for i in range(n - 1)]
        if len(set(r)) == 1:
            fits['constant ratio'] = s[-1] * r[0]
    d2 = [d[i + 1] - d[i] for i in range(len(d) - 1)]
    if len(d2) >= 2 and len(set(d2)) == 1:
        fits['constant 2nd difference'] = s[-1] + d[-1] + d2[0]
    d3 = [d2[i + 1] - d2[i] for i in range(len(d2) - 1)]
    if len(d3) >= 2 and len(set(d3)) == 1:
        fits['constant 3rd difference'] = s[-1] + d[-1] + d2[-1] + d3[0]
    if all(x != 0 for x in d):
        rd = [d[i + 1] / d[i] for i in range(len(d) - 1)]
        if len(rd) >= 2 and len(set(rd)) == 1:
            fits['differences in constant ratio'] = s[-1] + d[-1] * rd[0]
    # x -> a*x + b
    for a in [F(p, q) for p in range(-9, 10) for q in (1, 2, 3, 4, 5) if p]:
        b = s[1] - a * s[0]
        if all(s[i + 1] == a * s[i] + b for i in range(n - 1)):
            fits[f'x*{a}+{b}'] = a * s[-1] + b
    # x[n] = a*x[n-1] + b*x[n-2] + c
    for a, b, c in itertools.product(range(-3, 4), range(-3, 4), range(-5, 6)):
        if b == 0:
            continue
        if all(s[i] == a * s[i - 1] + b * s[i - 2] + c for i in range(2, n)):
            fits[f'{a}*prev+{b}*prevprev+{c}'] = a * s[-1] + b * s[-2] + c
    # interleaved: each sub-series arithmetic or geometric (needs >=3 terms in the sub-series that continues)
    ev, od = s[0::2], s[1::2]
    nxt_sub = ev if n % 2 == 0 else od
    other = od if n % 2 == 0 else ev

    def simple(sub):
        res = []
        if len(sub) >= 3:
            dd = [sub[i + 1] - sub[i] for i in range(len(sub) - 1)]
            if len(set(dd)) == 1:
                res.append(sub[-1] + dd[0])
            if all(x != 0 for x in sub):
                rr = [sub[i + 1] / sub[i] for i in range(len(sub) - 1)]
                if len(set(rr)) == 1:
                    res.append(sub[-1] * rr[0])
        return res
    if simple(other):
        for v in simple(nxt_sub):
            fits['interleaved'] = v
    # alternating two operations (+a / *b etc.)
    for kind in ('add', 'mul'):
        steps = d if kind == 'add' else ([s[i + 1] / s[i] for i in range(n - 1)] if all(x != 0 for x in s) else None)
        if steps and len(steps) >= 4 and len(set(steps[0::2])) == 1 and len(set(steps[1::2])) == 1 and steps[0] != steps[1]:
            st = steps[(n - 1) % 2]
            fits[f'alternating {kind}'] = s[-1] + st if kind == 'add' else s[-1] * st
    # squares / cubes plus constant
    for p in (2, 3):
        for start in range(-3, 8):
            c = s[0] - start ** p
            if all(s[i] == (start + i) ** p + c for i in range(n)):
                fits[f'n^{p}+{c}'] = (start + n) ** p + c
    return fits


def table_checks():
    # Q4: 3x3 table, rows -5, columns -6
    T = [[12, 7, 2], [6, 1, -4], [0, -5, None]]
    for r in range(3):
        for c in range(3):
            exp = 12 - 5 * c - 6 * r
            assert T[r][c] is None or T[r][c] == exp
    ans = 12 - 10 - 12
    rules = {'row -5': T[2][1] - 5, 'col -6': T[1][2] - 6, 'diagonal -11': T[1][1] - 11}
    print('Q4 table: all shown cells fit; answers by each direction:', rules)
    assert set(rules.values()) == {-10} and ans == -10
    # Q5: two rows, bottom = top - 4, top x3
    top, bot = [3, 9, 27, 81], [-1, 5, 23, None]
    assert all(top[i + 1] == 3 * top[i] for i in range(3)) and all(bot[i] == top[i] - 4 for i in range(3))
    alts = {'top-4': top[3] - 4}
    # alternative: rule inside the bottom row only: x*3+8 (-1->5->23)
    a_b = [(a, b) for a in range(-9, 10) for b in range(-20, 21) if a and -1 * a + b == 5 and 5 * a + b == 23]
    for a, b in a_b:
        alts[f'bottom row x*{a}+{b}'] = 23 * a + b
    dd = [6, 18]
    alts['bottom differences x3'] = 23 + 54
    print('Q5 two-row table: candidate rules ->', alts)
    assert set(alts.values()) == {77}
    # Q10 rings: bottom[i+1] = bottom[i] + 3*top[i]
    tops, bots = [2, 3, -2, -2], [2, 8, 17, None, 5]
    sols = set()
    fam = []
    for a, b, c in itertools.product(range(-6, 7), range(-6, 7), range(-20, 21)):
        f = lambda p, t: a * p + b * t + c
        if f(2, 2) == 8 and f(8, 3) == 17:
            x = f(17, -2)
            if f(x, -2) == 5:
                sols.add(x); fam.append((a, b, c))
    # also product / other forms: p*t+c, p+t*t+c, (p+t)*k+c
    for c in range(-30, 31):
        for name, f in (('p*t+c', lambda p, t: p * t + c), ('p+t^2+c', lambda p, t: p + t * t + c), ('p-t+c', lambda p, t: p - t + c)):
            if f(2, 2) == 8 and f(8, 3) == 17:
                x = f(17, -2)
                if f(x, -2) == 5:
                    sols.add(x); fam.append(name)
    print('Q10 rings: rules a*prev+b*top+c (and product/square forms) fitting both sides of the gap:', fam, '-> values', sols)
    assert sols == {11}


if __name__ == '__main__':
    for k, (s, ans) in SER.items():
        full = intended(k, s)
        assert [F(x) for x in full[:-1]] == [F(x) for x in s], (k, full)
        assert F(full[-1]) == ans, (k, full)
        fits = alt_rules(s)
        vals = {v for v in fits.values()}
        print(f'Q{k}: intended rule reproduces all {len(s)} shown terms, next = {ans}; fitting simple rules: '
              + ', '.join(f'{n} -> {v}' for n, v in fits.items()))
        assert vals <= {F(ans)}, (k, fits)
    table_checks()
    print('ALL SERIES OK: one value each')
