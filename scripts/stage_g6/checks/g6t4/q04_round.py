import itertools

# 6 סביב שולחן עגול: אלה, בועז, גילי, דור, הילה, זיו
P = ["אלה", "בועז", "גילי", "דור", "הילה", "זיו"]
adj = lambda s, a, b: (s[a] - s[b]) % 6 in (1, 5)
opp = lambda s, a, b: (s[a] - s[b]) % 6 == 3
sols = []
for perm in itertools.permutations(range(6)):
    s = dict(zip(P, perm))
    if s["אלה"] != 0:  # fix rotation
        continue
    if not (adj(s, "גילי", "אלה") and adj(s, "גילי", "דור")):  # גילי בין אלה לדור
        continue
    if adj(s, "הילה", "דור"):
        continue
    if not opp(s, "בועז", "גילי"):
        continue
    sols.append(s)
ans = set()
for s in sols:
    inv = {v: k for k, v in s.items()}
    print([inv[i] for i in range(6)])
    ans.add(inv[(s["אלה"] + 3) % 6])
print("Q4 arrangements (up to rotation):", len(sols), "| מול אלה:", ans)
assert len(sols) == 2 and ans == {"זיו"}
