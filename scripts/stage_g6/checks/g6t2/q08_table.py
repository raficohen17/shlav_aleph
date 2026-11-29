# Q8: 5 around a round table: A=אורן B=גילי C=זיו D=חן E=פז.
# B next to A; C not next to B; D not next to A; E not next to C. Who are D's two neighbours?
import itertools
P='ABCDE'
def adj(q,x,y): return (q[x]-q[y])%5 in (1,4)
def sols(skip=None):
    out=[]
    for p in itertools.permutations(P):
        q={x:i for i,x in enumerate(p)}
        c=[adj(q,'B','A'), not adj(q,'C','B'), not adj(q,'D','A'), not adj(q,'E','C')]
        if all(v for i,v in enumerate(c) if i!=skip): out.append(p)
    return out
S=sols()
nb={frozenset(p[(p.index('D')+d)%5] for d in (1,-1)) for p in S}
print('seatings incl. rotations and mirrors:',len(S),'(10 = one seating)','neighbours of D:',[sorted(x) for x in nb])
assert len(S)==10 and nb=={frozenset('CE')}
for i in range(4): print('without clue',i+1,'->',len(sols(i))//10,'seatings')
