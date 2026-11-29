# Series checks for test ו3 (part 2): the intended rule reproduces every shown term and the answer,
# and no other simple rule (with at least one confirming term) fits all shown terms with a different value.
from fractions import Fraction as F


def fits_all(seq):
    """Return {rule name: predicted next} for every simple rule family that fits all shown terms
    and is confirmed by at least one term beyond its free parameters."""
    out = {}
    n = len(seq)
    s = [F(str(x)) for x in seq]
    d = [s[i + 1] - s[i] for i in range(n - 1)]
    # arithmetic (1 param beyond start -> need >=3 terms)
    if n >= 3 and len(set(d)) == 1:
        out['arithmetic'] = s[-1] + d[0]
    # geometric
    if n >= 3 and all(x != 0 for x in s):
        r = [s[i + 1] / s[i] for i in range(n - 1)]
        if len(set(r)) == 1:
            out['geometric'] = s[-1] * r[0]
    # second differences constant (need >=4 terms)
    if n >= 4:
        dd = [d[i + 1] - d[i] for i in range(len(d) - 1)]
        if len(set(dd)) == 1:
            out['second diff const'] = s[-1] + d[-1] + dd[0]
    # differences geometric (need >=4 terms)
    if n >= 4 and all(x != 0 for x in d):
        r = [d[i + 1] / d[i] for i in range(len(d) - 1)]
        if len(set(r)) == 1:
            out['diffs geometric'] = s[-1] + d[-1] * r[0]
    # affine recurrence x -> a*x+b, small integer a,b (need >=3 terms)
    for a in range(-6, 7):
        for b in range(-20, 21):
            if n >= 3 and all(s[i + 1] == a * s[i] + b for i in range(n - 1)):
                out['x*%d%+d' % (a, b)] = a * s[-1] + b
    # sum / difference of two previous (need >=4 terms)
    if n >= 4 and all(s[i + 2] == s[i] + s[i + 1] for i in range(n - 2)):
        out['sum of two previous'] = s[-2] + s[-1]
    # alternating two operations (+a / *m, in either order), need each op confirmed twice
    for a in range(-20, 21):
        for m in range(-6, 7):
            for first in ('add', 'mul'):
                ok = True
                for i in range(n - 1):
                    add = (i % 2 == 0) == (first == 'add')
                    if s[i + 1] != (s[i] + a if add else s[i] * m):
                        ok = False
                        break
                if ok and n >= 5:
                    add = ((n - 1) % 2 == 0) == (first == 'add')
                    out['alt +%d/x%d %s-first' % (a, m, first)] = s[-1] + a if add else s[-1] * m
    # interleaved: next term belongs to the sub-series at the same parity
    sub = s[(n % 2)::2]  # terms at the parity of the missing position
    other = s[1 - (n % 2)::2]

    def simple(t):
        res = {}
        if len(t) >= 3:
            dd = [t[i + 1] - t[i] for i in range(len(t) - 1)]
            if len(set(dd)) == 1:
                res['arith'] = t[-1] + dd[0]
            if all(x != 0 for x in t):
                rr = [t[i + 1] / t[i] for i in range(len(t) - 1)]
                if len(set(rr)) == 1:
                    res['geom'] = t[-1] * rr[0]
        return res
    if n >= 6 and simple(other):
        for k, v in simple(sub).items():
            out['interleaved ' + k] = v
    return out


def check(name, seq, answer, rule):
    seq2 = rule(len(seq) + 1)
    assert [F(str(x)) for x in seq2[:-1]] == [F(str(x)) for x in seq], (name, seq2)
    assert F(str(seq2[-1])) == F(str(answer)), (name, seq2[-1])
    alts = fits_all(seq)
    vals = {v for v in alts.values()}
    print(name, 'rule reproduces all', len(seq), 'terms -> ', answer, '| fitting simple rules:',
          {k: str(v) for k, v in alts.items()})
    assert vals == {F(str(answer))}, (name, alts)


def gen(first, step, n):
    t = list(first)
    while len(t) < n:
        t.append(step(t, len(t)))
    return t


if __name__ == '__main__':
    check('1', [5, 7, 12, 19, 31, 50], 81, lambda n: gen([5, 7], lambda t, i: t[-1] + t[-2], n))
    check('2', [3, 30, 9, 25, 27, 20, 81], 15, lambda n: gen([3, 30], lambda t, i: t[-2] * 3 if i % 2 == 0 else t[-2] - 5, n))
    check('3', [5, 18, 57, 174, 525], 1578, lambda n: gen([5], lambda t, i: t[-1] * 3 + 3, n))
    check('4', ['0.3', '1.5', '7.5', '37.5'], '187.5', lambda n: gen([F('0.3')], lambda t, i: t[-1] * 5, n))
    check('5', [3, -6, 12, -24], 48, lambda n: gen([3], lambda t, i: t[-1] * -2, n))
    check('7', [43, 31, 19, 7, -5], -17, lambda n: gen([43], lambda t, i: t[-1] - 12, n))
    check('8', [1, 7, 21, 27, 81, 87], 261, lambda n: gen([1], lambda t, i: t[-1] + 6 if i % 2 == 1 else t[-1] * 3, n))
    check('10', [6, 11, 18, 27, 38], 51, lambda n: [(k + 2) ** 2 + 2 for k in range(n)])
    # 6: machine x*x+2 ; search all a*x*x+b*x+c and a*x+b with small integer coefficients
    pairs = {8: 66, 9: 83, 4: 18}
    fam = {}
    for a in range(-5, 6):
        for b in range(-20, 21):
            for c in range(-40, 41):
                if all(a * x * x + b * x + c == y for x, y in pairs.items()):
                    fam[(a, b, c)] = a * 9 + b * 3 + c
    print('6 machine: (a,b,c) with a*x*x+b*x+c fitting all three pairs:', fam)
    assert fam == {(1, 0, 2): 11}
    # 9: table, bottom = f(top) for the three full columns
    top, bottom = [3, 6, 12, 24], [-5, -2, 4]
    fam = {}
    for a in range(-5, 6):
        for b in range(-30, 31):
            if all(a * t + b == u for t, u in zip(top, bottom)):
                fam[(a, b)] = a * 24 + b
    print('9 table: (a,b) with bottom=a*top+b:', fam, '| top row rules:', fits_all(top[:3] + [24]) and 'x2 confirmed')
    assert fam == {(1, -8): 16}
    assert all(top[i + 1] == 2 * top[i] for i in range(3))
    # bottom row read on its own: differences 3, 6 -> two terms only, no confirming term (doubling gives 16, +3 gives 13)
    print('9 note: bottom row alone has only 3 terms (diffs 3, 6): not determined on its own; the stem ties bottom to top')
    print('ALL SERIES CHECKS PASSED')
