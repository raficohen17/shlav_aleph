# L5: cards (number, colour). Tom claps / Ella stands. A family of simple hypotheses is tested on all examples.
data = [((7, 'R'), 1, 0), ((12, 'R'), 1, 1), ((15, 'B'), 0, 1), ((4, 'B'), 0, 0), ((9, 'R'), 1, 0), ((20, 'B'), 0, 1)]
H = {"red": lambda n, c: c == 'R', "blue": lambda n, c: c == 'B', "even": lambda n, c: n % 2 == 0, "odd": lambda n, c: n % 2 == 1,
     "two digits": lambda n, c: n >= 10}
for k in range(0, 26):
    H[">%d" % k] = lambda n, c, k=k: n > k
    H["<%d" % k] = lambda n, c, k=k: n < k
for d in (3, 4, 5, 6, 7):
    H["div%d" % d] = lambda n, c, d=d: n % d == 0
for a in range(0, 22):
    for b in range(a + 2, 27):
        H["%d<n<%d" % (a, b)] = lambda n, c, a=a, b=b: a < n < b
q = (17, 'B')
out = []
for who, idx in (("Tom", 1), ("Ella", 2)):
    fit = [h for h, f in H.items() if all(bool(f(*x[0])) == bool(x[idx]) for x in data)]
    pred = {bool(H[h](*q)) for h in fit}
    print("Q7", who, "fitting hypotheses:", [h for h in fit if '<n<' not in h], "+%d interval rules" % len([h for h in fit if '<n<' in h]),
          "-> reacts to 17 blue:", pred)
    assert len(pred) == 1
    out.append(pred.pop())
assert out == [False, True]
