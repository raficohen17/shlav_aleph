# Q9: 40 kids; 22 swim; 19 ceramics; 8 both. How many neither?
ans=set()
for only_s in range(41):
    for only_c in range(41):
        for both in range(41):
            none=40-only_s-only_c-both
            if none>=0 and only_s+both==22 and only_c+both==19 and both==8: ans.add(none)
print(ans); assert ans=={7}
