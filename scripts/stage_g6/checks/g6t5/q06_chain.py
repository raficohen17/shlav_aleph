import itertools

N = ["גיא", "דור", "נטע", "זיו", "מעיין"]
W = []
for p in itertools.permutations(range(5)):
    w = dict(zip(N, p))
    if w["גיא"] > w["דור"] > w["נטע"] and w["גיא"] > w["זיו"] > w["נטע"] and w["מעיין"] > w["דור"]:
        W.append(w)
opts = {1: lambda w: w["גיא"] == 4, 2: lambda w: w["זיו"] > w["דור"], 3: lambda w: w["מעיין"] > w["נטע"], 4: lambda w: w["זיו"] < w["מעיין"]}
res = {k: all(f(w) for w in W) for k, f in opts.items()}
print("Q6 worlds:", len(W), "always true:", res)
assert res == {1: False, 2: False, 3: True, 4: False}
