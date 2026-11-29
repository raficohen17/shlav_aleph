# Q1: 5 around a round table. N=נדב S=שקד E=אלה Y=יונתן M=מאיה
# question: which pair does NOT sit next to each other?  options: S-Y, N-Y, E-M, S-E
import itertools
def adj(p,a,b):
    i,j=p.index(a),p.index(b); return (i-j)%5 in (1,4)
cl=[lambda p:not adj(p,'E','N'),lambda p:adj(p,'M','Y'),lambda p:not adj(p,'M','N')]
allp=[('N',)+r for r in itertools.permutations('SEYM')]   # N fixed: rotations removed, mirrors kept
sols=[p for p in allp if all(c(p) for c in cl)]
print('seatings (incl. mirror):',sols)
opts=[('S','Y'),('N','Y'),('E','M'),('S','E')]
res={tuple(not adj(p,a,b) for a,b in opts) for p in sols}
print('option is "not adjacent":',res)
assert len(sols)==2 and res=={(True,False,False,False)}
for k in range(3):
    r={tuple(not adj(p,a,b) for a,b in opts) for p in allp if all(c(p) for i,c in enumerate(cl) if i!=k)}
    assert len(r)>1,k
print('UNIQUE: רק שקד ויונתן אינם יושבים זה ליד זה (גם בתמונת הראי); כל רמז נחוץ')
