# Q2: 45 ילדים, 24 שחייה, 17 שחמט, 6 שניהם -> כמה אף אחד
sol = set()
for only_s in range(46):
    for only_c in range(46):
        for both in range(46):
            none = 45 - only_s - only_c - both
            if none >= 0 and only_s + both == 24 and only_c + both == 17 and both == 6:
                sol.add(none)
print("Q2 solutions:", sol)
assert sol == {10}
