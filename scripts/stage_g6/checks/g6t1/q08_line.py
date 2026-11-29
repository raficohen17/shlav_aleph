import itertools
N=["טל","נוי","שחר","רון","עמית"]
sols=[]
for p in itertools.permutations(range(1,6)):
    pos=dict(zip(N,p))
    if pos["רון"]!=pos["עמית"]+1: continue             # Ron immediately after Amit
    if not (1<pos["נוי"]<pos["עמית"]): continue          # Noy before Amit, not first
    if pos["טל"] in (1,5): continue                      # Tal not at an end
    if abs(pos["שחר"]-pos["טל"])==1: continue            # Shachar not next to Tal
    sols.append(sorted(N,key=lambda n:pos[n]))
print("Q8 orders:",sols); print("third:",{s[2] for s in sols})
