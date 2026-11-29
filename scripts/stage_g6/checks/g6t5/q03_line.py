import itertools

N = ["מיכל", "עומר", "שני", "איתי", "הילה"]
sols = []
for p in itertools.permutations(range(1, 6)):
    s = dict(zip(N, p))
    if s["עומר"] != s["שני"] + 1:
        continue  # Omer immediately after Shani
    if abs(s["הילה"] - s["מיכל"]) != 3:
        continue  # exactly two children between Hila and Michal
    if not s["הילה"] > s["איתי"]:
        continue  # Hila after Itai
    if abs(s["מיכל"] - s["שני"]) == 1:
        continue  # Michal not next to Shani
    sols.append(sorted(N, key=lambda n: s[n]))
print("Q3 orders:", sols)
assert len(sols) == 1 and sols[0][-1] == "מיכל"
