import itertools


def fb(code, g):
    return (sum(g[i] == code[i] for i in range(3)), sum(g[i] != code[i] and g[i] in code for i in range(3)))


clues = [((1, 7, 4), (0, 1)), ((3, 2, 0), (1, 0)), ((6, 0, 4), (0, 1)), ((2, 4, 9), (0, 2)), ((5, 6, 0), (0, 0))]
sols = [c for c in itertools.permutations(range(10), 3) if all(fb(c, g) == f for g, f in clues)]
print("Q2 codes:", sols)
assert sols == [(4, 2, 8)]
for o in [(4, 2, 8), (4, 2, 3), (2, 4, 8), (4, 8, 2)]:
    print("  option", o, [fb(o, g) == f for g, f in clues])
sols2 = [c for c in itertools.product(range(10), repeat=3) if all(fb(c, g) == f for g, f in clues)]
print("  with repeated digits allowed:", sols2)
