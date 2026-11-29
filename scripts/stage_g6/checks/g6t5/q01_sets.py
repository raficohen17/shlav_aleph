# L10: 40 kids, 26 swim, 21 tennis, 12 both -> how many neither? brute force over all splits
sols = set()
for only_s in range(41):
    for only_t in range(41):
        for both in range(41):
            nei = 40 - only_s - only_t - both
            if nei < 0:
                continue
            if only_s + both == 26 and only_t + both == 21 and both == 12:
                sols.add(nei)
print("Q1 neither:", sols)
assert sols == {5}
