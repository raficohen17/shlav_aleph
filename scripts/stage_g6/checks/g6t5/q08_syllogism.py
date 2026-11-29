# L1: All swim-team members can dive. Some children in Gali's group cannot dive. What is necessarily true?
import itertools

types = list(itertools.product([0, 1], repeat=3))  # (team, dives, gali)
opts = {1: lambda W: not any(t and g for t, d, g in W),
        2: lambda W: any(g and not t for t, d, g in W),
        3: lambda W: all(t for t, d, g in W if d),
        4: lambda W: any(t and g for t, d, g in W)}
for need_team in (False, True):
    always = {k: True for k in opts}
    n = 0
    for mask in range(1, 256):
        W = [types[i] for i in range(8) if mask >> i & 1]
        if any(t and not d for t, d, g in W):
            continue
        if not any(g and not d for t, d, g in W):
            continue
        if need_team and not any(t for t, d, g in W):
            continue
        n += 1
        for k, f in opts.items():
            if not f(W):
                always[k] = False
    print("Q8 worlds:", n, "| team must be non-empty:", need_team, "| always true:", always)
    assert always == {1: False, 2: True, 3: False, 4: False}
