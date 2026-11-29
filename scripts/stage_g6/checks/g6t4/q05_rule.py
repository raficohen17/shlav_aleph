# Q5 (v2): numbers; bell (A) and lamp (B). Every hypothesis that fits all 8 examples must give the same prediction for 37.
ex = {24: (1, 0), 13: (1, 0), 58: (0, 1), 92: (0, 1), 73: (1, 1), 86: (1, 1), 49: (0, 0), 30: (0, 0)}
query = 37
t = lambda n: n // 10
u = lambda n: n % 10
prime = lambda n: n > 1 and all(n % k for k in range(2, int(n ** .5) + 1))
H = {"odd": lambda n: n % 2 == 1, "even": lambda n: n % 2 == 0, "units>tens": lambda n: u(n) > t(n), "tens>units": lambda n: t(n) > u(n),
     "digit sum even": lambda n: (t(n) + u(n)) % 2 == 0, "digit sum odd": lambda n: (t(n) + u(n)) % 2 == 1,
     "tens even": lambda n: t(n) % 2 == 0, "tens odd": lambda n: t(n) % 2 == 1, "prime": prime, "not prime": lambda n: not prime(n),
     "digit product even": lambda n: (t(n) * u(n)) % 2 == 0, "digit product odd": lambda n: (t(n) * u(n)) % 2 == 1}
for k in range(2, 10):
    H[f"divisible by {k}"] = lambda n, k=k: n % k == 0
    H[f"not divisible by {k}"] = lambda n, k=k: n % k != 0
for k in range(0, 100):
    H[f">{k}"] = lambda n, k=k: n > k
    H[f"<{k}"] = lambda n, k=k: n < k
for k in range(0, 19):
    H[f"digit sum>{k}"] = lambda n, k=k: t(n) + u(n) > k
    H[f"digit sum<{k}"] = lambda n, k=k: t(n) + u(n) < k
for k in range(0, 10):
    H[f"units>{k}"] = lambda n, k=k: u(n) > k
    H[f"units<{k}"] = lambda n, k=k: u(n) < k
    H[f"tens>{k}"] = lambda n, k=k: t(n) > k
    H[f"tens<{k}"] = lambda n, k=k: t(n) < k
    H[f"has digit {k}"] = lambda n, k=k: k in (t(n), u(n))
    H[f"diff of digits =={k}"] = lambda n, k=k: abs(t(n) - u(n)) == k
for who, idx, want in (("A bell", 0, True), ("B lamp", 1, False)):
    ok = [h for h, f in H.items() if all(bool(f(n)) == bool(v[idx]) for n, v in ex.items())]
    pred = {bool(H[h](query)) for h in ok}
    print("Q5", who, "consistent:", ok, "-> prediction for 37:", pred)
    assert ok and pred == {want}
print("Q5 unique prediction: only the bell")
