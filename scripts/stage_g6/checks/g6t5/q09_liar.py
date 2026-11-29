import itertools

N = ["ליאור", "מורן", "שקד"]
sols = []
for p in itertools.permutations((1, 2, 3)):
    o = dict(zip(N, p))
    st = [o["ליאור"] == 1, o["שקד"] != 1, o["שקד"] < o["מורן"]]
    if st.count(False) == 1:
        sols.append((sorted(N, key=lambda n: o[n]), N[st.index(False)]))
print("Q9 (order, liar):", sols)
assert len(sols) == 1 and sols[0][0][1] == "מורן"
