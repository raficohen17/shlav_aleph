# Q9: 5 around a round table. Who sits next to Yahli? (mirror-invariant question) - all 120 seatings checked.
from itertools import permutations
N = ['סתיו', 'רז', 'ענבר', 'יהלי', 'מעיין']


def adj(o, x, y):
    return abs(o.index(x) - o.index(y)) in (1, 4)


ans = set()
n = 0
for o in permutations(N):
    if adj(o, 'רז', 'סתיו') and adj(o, 'ענבר', 'רז') and not adj(o, 'יהלי', 'סתיו'):
        n += 1
        i = o.index('יהלי')
        ans.add(frozenset((o[i - 1], o[(i + 1) % 5])))
print('Q9 seatings (incl. 5 rotations x 2 mirrors):', n, 'neighbour sets:', ans)
assert ans == {frozenset(('ענבר', 'מעיין'))} and n == 10
print('Q9 OK')
