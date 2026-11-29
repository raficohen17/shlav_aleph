import itertools

# sets: C=נבחרת שחמט, V=לומד בכיתה ו'3, T=השתתף בטיול.
# model = which of the 8 regions (C,V,T) are non-empty; all 256 models are checked.
regs = list(itertools.product([0, 1], repeat=3))
opts = {
    1: lambda M: all(not (v and not t) for c, v, t in M),  # כל תלמידי ו'3 השתתפו בטיול
    2: lambda M: all(not ((not c) and not v) for c, v, t in M),  # כל מי שאינו בנבחרת לומד בו'3
    3: lambda M: any(c and t for c, v, t in M),  # יש חבר נבחרת שהשתתף בטיול
    4: lambda M: not any(c and t for c, v, t in M),  # אין בין משתתפי הטיול חבר נבחרת
}
must = {k: True for k in opts}
n = 0
for bits in itertools.product([0, 1], repeat=8):
    M = [r for r, b in zip(regs, bits) if b]
    if any(c and v for c, v, t in M):  # אף חבר נבחרת אינו לומד בו'3
        continue
    if any(t and not v for c, v, t in M):  # כל מי שהשתתף בטיול לומד בו'3
        continue
    n += 1
    for k, f in opts.items():
        must[k] &= bool(f(M))
print("Q7 models:", n, "necessarily true:", must)
assert [k for k, v in must.items() if v] == [4]
