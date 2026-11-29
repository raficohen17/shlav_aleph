import itertools

# guess, (correct in place, correct not in place)
clues = [((2, 8, 5), (0, 1)), ((9, 2, 5), (0, 0)), ((2, 4, 7), (0, 1)), ((4, 1, 7), (0, 2)), ((1, 0, 6), (1, 0))]


def fb(g, c):
    p = sum(a == b for a, b in zip(g, c))
    return p, sum(a in c for a in g) - p


ALL = list(itertools.permutations(range(10), 3))
sol = [c for c in ALL if all(fb(g, c) == f for g, f in clues)]
print("Q3 solutions:", sol)
assert sol == [(1, 7, 8)]
for i in range(5):
    s = [c for c in ALL if all(fb(g, c) == f for j, (g, f) in enumerate(clues) if j != i)]
    print("  without clue", i + 1, "->", len(s), "solutions")
for o in [(1, 8, 7), (1, 7, 8), (1, 4, 8), (7, 1, 8)]:
    print("  option", o, [fb(g, o) == f for g, f in clues])
