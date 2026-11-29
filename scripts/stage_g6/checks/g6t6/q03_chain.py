# Q3: backpack weights: R>A, S>A, A>N, Z<N. Which option holds in ALL consistent orders?
from itertools import permutations
ok = []
for w in permutations(range(5)):
    R, A, S, N, Z = w
    if R > A and S > A and A > N and Z < N:
        ok.append(dict(R=R, A=A, S=S, N=N, Z=Z))
opts = {1: lambda d: d['R'] == 4, 2: lambda d: d['S'] > d['Z'], 3: lambda d: d['R'] > d['S'], 4: lambda d: d['N'] == 0}
res = {k: all(f(d) for d in ok) for k, f in opts.items()}
print('Q3 models:', len(ok), res)
assert [k for k, v in res.items() if v] == [2]
print('Q3 OK')
