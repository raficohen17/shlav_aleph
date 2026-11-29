# Q8: code of 3 different digits.
from itertools import permutations
clues = [('874', 0, 0), ('234', 1, 1), ('506', 1, 0), ('356', 2, 0), ('927', 1, 0)]  # guess, correct digits, in place


def fb(c, g):
    return (sum(ch in c for ch in g), sum(a == b for a, b in zip(c, g)))


sols = [''.join(p) for p in permutations('0123456789', 3) if all(fb(''.join(p), g) == (n, i) for g, n, i in clues)]
print('Q8:', sols)
assert sols == ['639']
for o in ('693', '936', '630'):
    bad = [g for g, n, i in clues if fb(o, g) != (n, i)]
    print('  distractor', o, 'violates', bad)
    assert bad
# every clue is needed
for d in clues:
    rest = [c for c in clues if c != d]
    k = len([1 for p in permutations('0123456789', 3) if all(fb(''.join(p), g) == (n, i) for g, n, i in rest)])
    print('  without', d[0], '->', k, 'codes')
print('Q8 OK')
