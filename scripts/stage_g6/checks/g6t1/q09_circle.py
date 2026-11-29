import itertools
N=["אביב","בתיה","גדי","דפנה","הלל","ורד"]
adj=lambda a,b:(a-b)%6 in (1,5)
opp=lambda a,b:(a-b)%6==3
sols=[]
for p in itertools.permutations(range(6)):
    s=dict(zip(N,p))
    if s["אביב"]!=0: continue      # fix rotation only; mirror images kept
    if not opp(s["אביב"],s["דפנה"]): continue
    if not adj(s["גדי"],s["אביב"]): continue
    if adj(s["הלל"],s["דפנה"]): continue
    if adj(s["ורד"],s["אביב"]): continue
    if not adj(s["בתיה"],s["גדי"]): continue
    sols.append(s)
ans={n for s in sols for n in N if opp(s[n],s["גדי"])}
print("Q9 arrangements (incl. mirror):",len(sols),"opposite Gadi:",ans)
assert len(sols)==2 and ans=={"ורד"}
