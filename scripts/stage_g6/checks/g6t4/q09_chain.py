import itertools

P = ["בוני", "לאקי", "שוקו", "רקסי", "טופי"]
st = {
    1: lambda w: w["רקסי"] > w["טופי"],
    2: lambda w: w["שוקו"] > w["טופי"],
    3: lambda w: w["טופי"] == min(w.values()),
    4: lambda w: w["בוני"] > w["לאקי"] and w["לאקי"] > w["רקסי"],  # placeholder, replaced below
}
st[4] = lambda w: w["שוקו"] == min(w.values())
must = {k: True for k in st}
can = {k: False for k in st}
n = 0
for perm in itertools.permutations(range(5)):
    w = dict(zip(P, perm))
    if not (w["בוני"] > w["לאקי"] and w["לאקי"] > w["שוקו"] and w["רקסי"] > w["בוני"] and w["טופי"] < w["לאקי"]):
        continue
    n += 1
    for k, f in st.items():
        must[k] &= f(w)
        can[k] |= f(w)
print("Q9 orders:", n, "must:", must, "possible:", can)
assert [k for k, v in must.items() if v] == [1]
