# Part 5 values and part 6 structural checks for test g6t8
from fractions import Fraction as F
assert F(1140, 45 + 30 - 15) == 19
assert (18 - 1) * 2 == 34
assert 111 % 3 == 0 and 5 * (111 // 3) == 185 and 4 * 37 - 37 == 111
assert 15 * 14 - 9 * 3 == 183
assert 5 * 85 - 4 * 86 == 81
assert F(18, 36) * 60 + F(16, 20) * 60 == 78
assert abs(70 * 24 * 60 - 100000) < min(abs(70 * 24 * 60 - x) for x in (10000, 1000000, 1000))
assert [d for d in range(10) if (20 + d) * 6 == 150 + d] == [6]
ms = [m for m in range(1, 2000) if m % 3 == 0 and m % 2]
res = {1: all(m % 9 == 0 for m in ms), 2: all((m - 1) % 4 == 0 for m in ms), 3: all((m + 3) % 6 == 0 for m in ms), 4: all(2 * m % 4 == 0 for m in ms)}
assert [k for k, v in res.items() if v] == [3], res
t = 12 * 60 + 30 + 6 * 20 + 5 * 5
assert (t // 60, t % 60) == (14, 55)
print('part 5: all 10 values match the plan; A5 options:', res)
# Q5 latin square
SH, CO, D = 'SAP', 'BOY', {'S': 2, 'A': 1, 'P': 3}
g = [[(SH[(i + j) % 3], CO[(j - i) % 3], D[SH[(i + j) % 3]]) for j in range(3)] for i in range(3)]
for k in range(3):
    for a in range(3):
        assert len({g[k][j][a] for j in range(3)}) == 3 and len({g[i][k][a] for i in range(3)}) == 3
assert len({(c[0], c[1]) for r in g for c in r}) == 9
print('Q5 latin: every value once per row/column in all 3 attributes; missing cell =', g[2][0])
opts5 = [('P', 'Y', 3), ('P', 'O', 3), ('S', 'O', 3), ('P', 'O', 2)]
assert [i + 1 for i, o in enumerate(opts5) if o == g[2][0]] == [2]
# Q6 union
R6 = [({'s0', 's1', 'd0'}, {'s1', 's3', 'd1'}), ({'s2', 's4', 'd2'}, {'s4', 's5', 'd0'}), ({'s0', 's3', 's5', 'd1'}, {'s1', 's3', 'd2'})]
for a, b in R6:
    assert a & b, 'each row has a shared line, so union != xor'
a, b = R6[2]
opts6 = [a ^ b, a & b, a | b | {'s4'}, a | b]
assert len({frozenset(o) for o in opts6}) == 4 and [i + 1 for i, o in enumerate(opts6) if o == a | b] == [4]
print('Q6: options line counts', [len(o) for o in opts6], 'union is option 4 only')
# Q10 sums
G = [[2, 3, 1], [1, 1, 4], [1, 2]]
assert sum(G[0]) == sum(G[1]) == 6 and 6 - sum(G[2]) == 3
print('Q10: missing = 3 lines; right column shows 1,4 (no constant-column shortcut); column sums', 2 + 1 + 1, 3 + 1 + 2, 1 + 4 + 3)
# Q1/Q2: answer not identical to a shown frame
f1 = [(0, 'S', 'TL'), (45, 'L', 'TR'), (90, 'S', 'BR'), (135, 'L', 'BL')]
assert (180, 'S', 'TL') not in f1
f2 = [(0, 'S', 'TL'), (180, 'L', 'TR'), (0, 'S', 'BR')]
assert (180, 'L', 'BL') not in f2
# Q2: 180 rotation of the right scalene triangle differs from every mirror image
T = [(-15, 28), (15, 28), (-15, -28)]
norm = lambda p: frozenset(p)
rot180 = norm([(-x, -y) for x, y in T])
mirrors = {'H': norm([(-x, y) for x, y in T]), 'V': norm([(x, -y) for x, y in T]), 'D1': norm([(y, x) for x, y in T]), 'D2': norm([(-y, -x) for x, y in T])}
assert all(rot180 != m for m in mirrors.values()) and rot180 != norm(T)
print('Q2: half-turn differs from all 4 mirror images and from the original')
print('ALL OK')
# Q4/Q9 redesign: periods 2 and 3, answer combination appears in no shown frame
f4 = [('W', 'solid'), ('B', 'dashed'), None, ('B', 'solid'), ('W', 'dashed')]
seq4 = [('WB'[i % 2], ['solid', 'dashed', 'double'][i % 3]) for i in range(5)]
assert all(f is None or f == q for f, q in zip(f4, seq4)) and seq4[2] == ('W', 'double') and seq4[2] not in f4
o4 = [('W', 'double'), ('B', 'double'), ('W', 'solid'), ('W', 'dashed')]
assert o4.index(seq4[2]) == 0 and len(set(o4)) == 4
seq9 = [('SCG'[i % 3], 'BW'[i % 2]) for i in range(5)]
assert seq9[:4] == [('S', 'B'), ('C', 'W'), ('G', 'B'), ('S', 'W')] and seq9[4] == ('C', 'B') and seq9[4] not in seq9[:4]
o9 = [('C', 'B'), ('S', 'B'), ('C', 'W'), ('G', 'B')]
assert o9.index(seq9[4]) == 0 and len(set(o9)) == 4
print('Q4/Q9: answers', seq4[2], seq9[4], 'at option 1, not shown in any frame')
