import itertools
P=list(itertools.permutations('HODLA'))  # H=הילה O=עומרי D=דור L=ליבי A=אסף
cl=[lambda p:p.index('A')-p.index('L')==1,
    lambda p:p.index('D') not in (0,4),
    lambda p:p.index('H')<p.index('D'),
    lambda p:abs(p.index('H')-p.index('D'))!=1,
    lambda p:p.index('O')!=4]
sol=[p for p in P if all(c(p) for c in cl)]
print(sol); assert sol==[tuple('HODLA')]
for k in range(5):
    s={p[1] for p in P if all(c(p) for i,c in enumerate(cl) if i!=k)}
    print('without clue',k+1,'second place could be',s)
print('UNIQUE: במקום השני עומרי')
