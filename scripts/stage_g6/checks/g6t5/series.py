# Part 2 checks: the rule reproduces every shown term and the answer; a family of other simple rules is tested for a different value.
def alt_next(s):
    """all 'simple rule' continuations of a plain sequence"""
    out = {}
    n = len(s)
    d = [s[i + 1] - s[i] for i in range(n - 1)]
    if len(set(d)) == 1:
        out["constant difference"] = s[-1] + d[0]
    if all(x != 0 for x in s) and len({s[i + 1] / s[i] for i in range(n - 1)}) == 1:
        out["constant ratio"] = s[-1] * s[1] // s[0]
    dd = [d[i + 1] - d[i] for i in range(len(d) - 1)]
    if len(dd) >= 2 and len(set(dd)) == 1:
        out["differences grow by a constant"] = s[-1] + d[-1] + dd[0]
    if all(x != 0 for x in d) and len(d) >= 3 and len({d[i + 1] / d[i] for i in range(len(d) - 1)}) == 1:
        out["differences multiplied"] = s[-1] + d[-1] * d[1] // d[0]
    for a in range(-5, 6):
        for b in range(-20, 21):
            if a in (0, 1):
                continue
            if all(s[i + 1] == a * s[i] + b for i in range(n - 1)):
                out["x*%d%+d" % (a, b)] = a * s[-1] + b
    if n >= 4 and all(s[i + 2] == s[i] + s[i + 1] for i in range(n - 2)):
        out["sum of two previous"] = s[-1] + s[-2]
    for c in range(-10, 11):
        for st in range(0, 6):
            if all(s[i] == (i + st) ** 2 + c for i in range(n)):
                out["squares%+d" % c] = (n + st) ** 2 + c
    if n >= 6:  # interleaved: each sub-sequence arithmetic or geometric
        def nxt(t):
            r = set()
            e = [t[i + 1] - t[i] for i in range(len(t) - 1)]
            if len(set(e)) == 1:
                r.add(t[-1] + e[0])
            if all(x != 0 for x in t) and len({t[i + 1] / t[i] for i in range(len(t) - 1)}) == 1:
                r.add(t[-1] * t[1] // t[0])
            return r
        ev, od = s[0::2], s[1::2]
        target, other = (ev, od) if n % 2 == 0 else (od, ev)
        if len(target) >= 3 and len(other) >= 3 and nxt(other):
            for v in nxt(target):
                out["interleaved"] = v
    return out


def chk(name, shown, ans):
    a = alt_next(shown)
    print(name, shown, "->", ans, a)
    assert a and set(a.values()) == {ans}, (name, a)


chk("S2 (x3+3)", [2, 9, 30, 93, 282], 849)
chk("S3 (x-3)", [7, -21, 63, -189], 567)
chk("S4 (-9)", [32, 23, 14, 5, -4], -13)
chk("S5 interleaved", [3, 46, 6, 43, 12, 40, 24], 37)
chk("S7 growing differences", [7, 11, 16, 22, 29, 37], 46)
chk("S8 squares+1", [10, 17, 26, 37, 50], 65)
chk("S10 sum of two previous", [4, 4, 8, 12, 20, 32], 52)

# S1 rings: bottom = previous + 3 * top
top = [5, -2, 3, 7]
bot = [8]
for t in top:
    bot.append(bot[-1] + 3 * t)
assert bot == [8, 23, 17, 26, 47]
print("S1 rings OK", bot)
fam = set()
for a in range(-3, 4):
    for b in range(-5, 6):
        for c in range(-10, 11):
            f = lambda p, t: a * p + b * t + c
            if f(17, 3) == 26 and f(26, 7) == 47:  # the two complete triples
                x = f(8, 5)
                if f(x, -2) == 17:  # and both triples that involve the unknown
                    fam.add(((a, b, c), x))
print("  rules a*prev+b*top+c that fit all four triples:", fam)
assert {x for _, x in fam} == {23}
for k, f in {"prev*top": lambda p, t: p * t, "prev+top*top": lambda p, t: p + t * t, "average": lambda p, t: (p + t) / 2,
             "prev-top": lambda p, t: p - t}.items():
    print("  rule", k, "fits complete triples:", f(17, 3) == 26 and f(26, 7) == 47)
    assert not (f(17, 3) == 26 and f(26, 7) == 47)

# S6 table
T = [3, 6, 12, 24]
B = [t - 6 for t in T]
assert B == [-3, 0, 6, 18] and all(T[i + 1] == 2 * T[i] for i in range(3))
print("S6 table OK", T, B)
fam = {(a, c): a * 24 + c for a in range(-5, 6) for c in range(-30, 31) if all(a * t + c == b for t, b in zip(T[:3], B[:3]))}
print("  column rules bottom=a*top+c on the three full columns:", fam)
assert set(fam.values()) == {18}
print("  NOTE bottom row alone (-3, 0, 6): differences 3, 6 -> doubling gives 18, but '+3 more each time' would give 15;")
print("       the stem therefore says the bottom number is determined by the number above it.")

# S9 machine (inverse)
m = lambda x: x * x + 3
assert [m(2), m(3), m(6), m(5)] == [7, 12, 39, 28]
pos = [x for x in range(1, 100) if m(x) == 28]
print("S9 machine OK; positive inputs giving 28:", pos)
assert pos == [5]
fam = {(a, b, c) for a in range(-3, 4) for b in range(-10, 11) for c in range(-20, 21)
       if all(a * x * x + b * x + c == y for x, y in ((2, 7), (3, 12), (6, 39)))}
print("  rules a*x*x+b*x+c through the 3 full pairs:", fam)
assert fam == {(1, 0, 3)}
