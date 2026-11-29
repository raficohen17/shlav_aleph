sols=[]
for both in range(0,31):
    for onlyM in range(0,31):
        for onlyB in range(0,31):
            none=30-both-onlyM-onlyB
            if none==4 and both+onlyM==18 and both+onlyB==15: sols.append((both,onlyM,onlyB))
print("Q2 solutions (both, music only, basketball only):",sols)
assert len(sols)==1 and sols[0][1]==11
