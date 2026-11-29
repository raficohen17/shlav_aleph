import itertools

N = ["נעמה", "יאיר", "סיוון", "אלעד", "כרמל"]
adj = lambda a, b: (a - b) % 5 in (1, 4)
sols = []
for p in itertools.permutations(range(1, 5)):
    s = dict(zip(N[1:], p))
    s["נעמה"] = 0  # fix rotation only; mirror images are kept
    if not adj(s["נעמה"], s["יאיר"]):
        continue
    if adj(s["סיוון"], s["נעמה"]):
        continue
    if adj(s["אלעד"], s["יאיר"]):
        continue
    if adj(s["אלעד"], s["סיוון"]):
        continue
    sols.append(s)
ans = {frozenset(n for n in N if adj(s[n], s["כרמל"])) for s in sols}
print("Q5 arrangements (incl. mirror):", len(sols), "neighbours of Carmel:", [sorted(a) for a in ans])
assert len(sols) == 2 and ans == {frozenset(["אלעד", "סיוון"])}
