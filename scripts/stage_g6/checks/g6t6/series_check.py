# Part 2: every series is reproduced by its rule, and no second simple rule fits all shown terms with another value.
from fractions import Fraction as F
from itertools import product


def alt_rules(seq):
    """Return {rule name: predicted next} for every simple rule family that reproduces ALL shown terms."""
    s = [F(str(x)) for x in seq]
    n = len(s)
    out = {}
    d = [s[i + 1] - s[i] for i in range(n - 1)]
    if len(set(d)) == 1:
        out['arithmetic'] = s[-1] + d[0]
    if all(x != 0 for x in s):
        r = [s[i + 1] / s[i] for i in range(n - 1)]
        if len(set(r)) == 1:
            out['geometric'] = s[-1] * r[0]
    if n >= 4:
        dd = [d[i + 1] - d[i] for i in range(len(d) - 1)]
        if len(set(dd)) == 1:
            out['2nd differences constant'] = s[-1] + d[-1] + dd[0]
        if all(x != 0 for x in d):
            dr = [d[i + 1] / d[i] for i in range(len(d) - 1)]
            if len(set(dr)) == 1:
                out['differences geometric'] = s[-1] + d[-1] * dr[0]
    # x -> a*x + b
    for a, b in product(range(-6, 7), range(-12, 13)):
        if a in (0, 1):
            continue
        if all(s[i + 1] == a * s[i] + b for i in range(n - 1)):
            out[f'x*{a}+{b}'] = a * s[-1] + b
    # sum of two previous (+c)
    for c in range(-5, 6):
        if n >= 4 and all(s[i + 2] == s[i] + s[i + 1] + c for i in range(n - 2)):
            out[f'fib+{c}'] = s[-1] + s[-2] + c
    # interleaved: odd and even places each arithmetic or geometric
    if n >= 6:
        ev, od = s[0::2], s[1::2]
        nxt_is_ev = (n % 2 == 0)
        sub = ev if nxt_is_ev else od
        oth = od if nxt_is_ev else ev

        def simple(q):
            r = {}
            dq = [q[i + 1] - q[i] for i in range(len(q) - 1)]
            if len(q) >= 3 and len(set(dq)) == 1:
                r['ar'] = q[-1] + dq[0]
            if len(q) >= 3 and all(x != 0 for x in q) and len({q[i + 1] / q[i] for i in range(len(q) - 1)}) == 1:
                r['geo'] = q[-1] * (q[1] / q[0])
            return r
        if simple(oth):
            for k, v in simple(sub).items():
                out['interleaved ' + k] = v
    # n^2 + c  /  n^2 + n + c style: covered by 2nd differences
    return out


checks = [
    ('Q2', [14, 15, 18, 23, 30, 39], 50),
    ('Q5', [3, 49, 9, 45, 27, 41, 81], 37),
    ('Q6', [4, 5, 9, 14, 23, 37], 60),
    ('Q7', [26, 37, 50, 65, 82], 101),
    ('Q9', ['0.2', '0.4', '0.8', '1.6'], F('3.2')),
    ('Q10', [2, 5, 14, 41, 122], 365),
    ('example', [40, 37, 34, 31, 28], 25),
]
for name, seq, ans in checks:
    r = alt_rules(seq)
    vals = {v for v in r.values()}
    print(name, seq, '->', {k: str(v) for k, v in r.items()})
    assert r and vals == {F(ans)}, (name, r)

# intended rules, term by term
s = [14]
for k in range(6): s.append(s[-1] + 1 + 2 * k)
assert s == [14, 15, 18, 23, 30, 39, 50]
a, b, s = 3, 49, []
for k in range(4): s += [a, b]; a *= 3; b -= 4
assert s == [3, 49, 9, 45, 27, 41, 81, 37]
s = [4, 5]
while len(s) < 7: s.append(s[-1] + s[-2])
assert s == [4, 5, 9, 14, 23, 37, 60]
assert [k * k + 1 for k in range(5, 11)] == [26, 37, 50, 65, 82, 101]
s = [2]
for k in range(5): s.append(3 * s[-1] - 1)
assert s == [2, 5, 14, 41, 122, 365]

# Q1 table: bottom = top - 7; top doubles
top, bot = [3, 6, 12, 24], [-4, -1, 5]
assert all(t * 2 == u for t, u in zip(top, top[1:]))
fits = [(a, b) for a, b in product(range(-6, 7), range(-20, 21)) if all(a * t + b == x for t, x in zip(top, bot))]
print('Q1 column rules a*top+b:', fits, '->', {a * 24 + b for a, b in fits})
assert {a * 24 + b for a, b in fits} == {17}
# rules inside the bottom row alone (ignoring the top row): reported in the hand-off
print('Q1 bottom row alone:', {k: str(v) for k, v in {'diffs +3,+6,+9': F(5 + 9), 'diffs x2': F(5 + 12)}.items()})

# Q3 machine x*x-1
pairs = {7: 48, 4: 15, 8: 63}
assert all(x * x - 1 == y for x, y in pairs.items())
fits = set()
for a, b, c in product(range(-5, 6), range(-12, 13), range(-30, 31)):
    if all(a * x * x + b * x + c == y for x, y in pairs.items()):
        fits.add((a, b, c))
print('Q3 machine a*x^2+b*x+c fits:', fits, '->', {a * 4 + b * 2 + c for a, b, c in fits})
assert {a * 4 + b * 2 + c for a, b, c in fits} == {3}

# Q4 rings: lower = prev + 3*upper ; unknown third lower
up, low = [1, 5, 7, 2], [8, 11, None, 47, 53]
vals = set()
for a, b, c in product(range(-5, 6), range(-6, 7), range(-10, 11)):  # new = a*prev + b*upper + c
    if a * 8 + b * 1 + c != 11: continue
    x = a * 11 + b * 5 + c
    if a * x + b * 7 + c == 47 and a * 47 + b * 2 + c == 53:
        vals.add((a, b, c, x))
print('Q4 rings a*prev+b*upper+c fits:', vals)
assert {v[3] for v in vals} == {26}
# also: difference / average / product style rules do not fit the known triple (8,1)->11 and (47,2)->53
assert 8 - 1 != 11 and (8 + 1) / 2 != 11 and 8 * 1 != 11

# Q8 3x3 table: -2 along a row, -4 down a column
T = [[11, 9, 7], [7, 5, 3], [3, 1, None]]
assert all(T[r][c] - 2 == T[r][c + 1] for r in range(3) for c in range(2) if T[r][c + 1] is not None)
assert all(T[r][c] - 4 == T[r + 1][c] for r in range(2) for c in range(3) if T[r + 1][c] is not None)
assert T[2][1] - 2 == T[1][2] - 4 == -1
print('ALL SERIES OK')
