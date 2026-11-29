# Q4: person types = (choir O, knows anthem R, building resident C, chess club S). Enumerate all worlds (which types exist).
from itertools import product
types = list(product([0, 1], repeat=4))
necessarily = {k: True for k in (1, 2, 3, 4)}
n = 0
for mask in range(1, 1 << 16):
    W = [t for i, t in enumerate(types) if mask >> i & 1]
    if not all(R for O, R, C, S in W if O):
        continue  # all orchestra members read notes
    if not any(C and O for O, R, C, S in W):
        continue  # some class kids play in the orchestra
    if any(S and R for O, R, C, S in W):
        continue  # no swimmer reads notes
    n += 1
    o = {1: all(O for O, R, C, S in W if R),          # everyone who reads notes plays in the orchestra
         2: not any(C and S for O, R, C, S in W),     # no class kid is a swimmer
         3: any(C and not S for O, R, C, S in W),     # there is a class kid who is not a swimmer
         4: all(R for O, R, C, S in W if C)}          # all class kids read notes
    for k in o:
        necessarily[k] &= o[k]
print('Q4 worlds:', n, necessarily)
assert [k for k, v in necessarily.items() if v] == [3]
print('Q4 OK')
