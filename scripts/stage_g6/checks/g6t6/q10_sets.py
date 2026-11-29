# Q10: 36 kids; 20 swim, 17 archery, 8 both. How many neither? Brute force over all splits.
sols = set()
for both in range(37):
    for onlyS in range(37):
        for onlyA in range(37):
            ne = 36 - both - onlyS - onlyA
            if ne >= 0 and both + onlyS == 20 and both + onlyA == 17 and both == 8:
                sols.add(ne)
print('Q10:', sols)
assert sols == {7}
print('Q10 OK')
