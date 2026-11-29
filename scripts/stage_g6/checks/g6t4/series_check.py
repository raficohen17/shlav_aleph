from fractions import Fraction as F
import itertools


def fits(seq):
    """Return {rule: predicted next} for every simple rule that reproduces ALL shown terms."""
    s = [F(str(x)) for x in seq]
    out = {}
    d = [b - a for a, b in zip(s, s[1:])]
    if len(set(d)) == 1:
        out["arith"] = s[-1] + d[0]
    if all(x != 0 for x in s):
        r = [b / a for a, b in zip(s, s[1:])]
        if len(set(r)) == 1:
            out["geom"] = s[-1] * r[0]
    dd = [b - a for a, b in zip(d, d[1:])]
    if len(dd) >= 2 and len(set(dd)) == 1:
        out["2nd diff const"] = s[-1] + d[-1] + dd[0]
    if len(d) >= 3 and all(x != 0 for x in d):
        r = [b / a for a, b in zip(d, d[1:])]
        if len(set(r)) == 1 and r[0] != 1:
            out["diffs geometric"] = s[-1] + d[-1] * r[0]
    for a in range(-5, 6):
        for b in range(-12, 13):
            if a in (0, 1):
                continue
            if all(s[i + 1] == a * s[i] + b for i in range(len(s) - 1)):
                out[f"x*{a}+{b}"] = a * s[-1] + b
    if len(s) >= 4 and all(s[i + 2] == s[i] + s[i + 1] for i in range(len(s) - 2)):
        out["sum of two previous"] = s[-1] + s[-2]
    ops = [("+", k) for k in range(-12, 13) if k] + [("*", k) for k in (-3, -2, 2, 3, 4, 5)]
    ap = lambda x, o: x + o[1] if o[0] == "+" else x * o[1]
    for o1, o2 in itertools.product(ops, ops):
        if o1 == o2:
            continue
        if all(s[i + 1] == ap(s[i], (o1, o2)[i % 2]) for i in range(len(s) - 1)):
            out[f"alt {o1},{o2}"] = ap(s[-1], (o1, o2)[(len(s) - 1) % 2])
    if len(s) >= 6:  # interleaved series
        sub = s[len(s) % 2::2]
        oth = s[(len(s) + 1) % 2::2]

        def simple(q):
            dq = [b - a for a, b in zip(q, q[1:])]
            if len(set(dq)) == 1:
                return q[-1] + dq[0]
            if all(x != 0 for x in q):
                rq = [b / a for a, b in zip(q, q[1:])]
                if len(set(rq)) == 1:
                    return q[-1] * rq[0]

        if len(sub) >= 3 and simple(sub) is not None and simple(oth) is not None:
            out["interleaved"] = simple(sub)
    for n0 in range(0, 12):
        for c in range(-10, 11):
            if all(s[i] == (n0 + i) ** 2 + c for i in range(len(s))):
                out[f"squares+{c}"] = (n0 + len(s)) ** 2 + c
    return out


S = {1: ([18, 27, 38, 51, 66], 83), 2: ([45, 35, 25, 15, 5], -5), 3: ([4, 6, 10, 16, 26, 42], 68),
     5: ([1, 9, 18, 26, 52, 60], 120), 9: ([5, 17, 53, 161, 485], 1457), 10: (["0.1", "0.2", "0.4", "0.8"], "1.6")}
for q, (seq, ans) in S.items():
    f = fits(seq)
    vals = set(f.values())
    print(f"S{q}: {seq} -> " + ", ".join(f"{k}: {float(v):g}" for k, v in f.items()))
    assert f and vals == {F(str(ans))}, (q, f)

T = [[16, 7, -2], [9, 0, -9], [2, -7, None]]
for r in range(3):
    for c in range(3):
        if T[r][c] is None:
            continue
        if c:
            assert T[r][c] == T[r][c - 1] - 9
        if r:
            assert T[r][c] == T[r - 1][c] - 7
assert T[2][1] - 9 == T[1][2] - 7 == -16
alt = {(a, b) for a in range(-4, 5) for b in range(-20, 21)
       if all(T[r][c + 1] == a * T[r][c] + b for r in range(3) for c in range(2) if T[r][c + 1] is not None)}
altc = {(a, b) for a in range(-4, 5) for b in range(-20, 21)
        if all(T[r + 1][c] == a * T[r][c] + b for r in range(2) for c in range(3) if T[r + 1][c] is not None)}
print("S4 table: row rules x*a+b:", alt, "->", {a * T[2][1] + b for a, b in alt}, "| column rules:", altc, "->", {a * T[1][2] + b for a, b in altc})
assert {a * T[2][1] + b for a, b in alt} == {-16} == {a * T[1][2] + b for a, b in altc}

top = [1, 2, 4, 8]
bot = [-3, -2, 0]
lin = {(a, b) for a in range(-6, 7) for b in range(-12, 13) if all(a * t + b == x for t, x in zip(top, bot))}
print("S6 column rules bottom=a*top+b:", lin, "->", {a * 8 + b for a, b in lin})
assert {a * 8 + b for a, b in lin} == {4}
print("   row-only reading of the bottom row (-3,-2,0):", fits(bot) or "no simple rule fits 3 terms; '+1,+2,+3' would give 3 -> the stem states the column link")

pairs = [(7, 53), (5, 29), (3, 13)]
quad = {(a, b, c) for a in range(-5, 6) for b in range(-12, 13) for c in range(-30, 31) if all(a * x * x + b * x + c == y for x, y in pairs)}
inp = {x for a, b, c in quad for x in range(1, 51) if a * x * x + b * x + c == 20}
print("S7 rules a*x^2+b*x+c:", quad, "| positive inputs giving 20:", inp)
assert quad == {(1, 0, 4)} and inp == {4}

rules = {(a, b, c) for a in range(-4, 5) for b in range(-6, 7) for c in range(-10, 11)
         if a * 4 + b * 1 + c == 7 and a * 28 + b * 6 + c == 46 and a * (a * 7 + b * 2 + c) + b * 5 + c == 28}
print("S8 rules next=a*prev+b*top+c consistent with all rings:", rules, "-> missing:", {a * 7 + b * 2 + c for a, b, c in rules})
assert {a * 7 + b * 2 + c for a, b, c in rules} == {13}
print("series OK")
