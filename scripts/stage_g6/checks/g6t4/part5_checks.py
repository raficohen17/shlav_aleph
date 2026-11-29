from fractions import Fraction as F

assert 168 // 6 + 1 == 29
assert 1 / (F(1, 42) + F(1, 21)) == 14
assert 80 * 60 * 24 == 115200
assert 84 * 5 - 87 * 4 == 72
assert [d for d in range(10) if (30 + d) * 7 == 240 + d] == [5]
w = 32 // 2 - 9
assert w == 7 and 9 * w - 2 * 2 == 59
assert F(2, 5) * 60 + F(13, 60) * 60 == 37
m = 6 * 25 + 5 * 7
assert m == 185 and divmod(15 * 60 + 45 + m, 60) == (18, 50)
k = 1
while 3 * (k - 1) + 6 < 37:
    k += 1
assert k == 12
ns = [n for n in range(1, 2000) if n % 5 == 3]
assert all((2 * n) % 10 == 6 for n in ns)  # option 1 always true
assert any(n % 10 != 3 for n in ns) and any((n + 3) % 5 for n in ns) and any(n % 2 == 0 for n in ns)  # 2-4 have counterexamples
print("part 5 OK")
