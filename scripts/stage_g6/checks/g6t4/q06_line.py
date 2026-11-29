import itertools

P = ["איתמר", "הגר", "יואב", "מיקה", "סתיו"]
C = [
    lambda s: s["מיקה"] == s["הגר"] + 1,  # מיקה מיד אחרי הגר
    lambda s: abs(s["יואב"] - s["סתיו"]) == 3,  # בדיוק שני ילדים ביניהם
    lambda s: s["סתיו"] < s["יואב"],  # סתיו לפני יואב
    lambda s: abs(s["איתמר"] - s["סתיו"]) != 1,  # איתמר לא ליד סתיו
]


def solve(cs):
    out = []
    for perm in itertools.permutations(range(1, 6)):
        s = dict(zip(P, perm))
        if all(c(s) for c in cs):
            out.append(sorted(s, key=s.get))
    return out


sols = solve(C)
print("Q6 solutions:", sols)
assert len(sols) == 1 and sols[0][2] == "מיקה"
for i in range(len(C)):
    r = solve(C[:i] + C[i + 1:])
    print("  without clue", i + 1, "->", len(r), "orders; third place:", {x[2] for x in r})
