import itertools
names="DRSLY"  # Dana, Roi, Sahar, Lior, Yael
nec={1:True,2:True,3:True,4:True}; n=0
for p in itertools.permutations(range(5)):
    h=dict(zip(names,p))
    if not(h["D"]>h["R"]>h["S"] and h["D"]>h["L"]>h["S"] and h["Y"]<h["R"]): continue
    n+=1
    o={1:h["S"]==0, 2:h["L"]>h["Y"], 3:h["R"]>h["L"], 4:h["D"]==4}
    for k in o:
        if not o[k]: nec[k]=False
print("Q4 orders",n,"necessarily true:",[k for k,v in nec.items() if v])
assert [k for k,v in nec.items() if v]==[4]
