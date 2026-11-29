import itertools
codes=list(itertools.permutations(range(10),3))
def fb(g,c):
    return (sum(g[i]==c[i] for i in range(3)), sum(g[i]!=c[i] and g[i] in c for i in range(3)))
clues=[((4,5,3),(0,2)),((8,1,9),(0,0)),((0,8,3),(0,1)),((4,8,5),(1,0)),((3,2,6),(0,1))]
sol=[c for c in codes if all(fb(g,c)==f for g,f in clues)]
print(sol); assert sol==[(7,3,5)]
# also with repeated digits allowed
allc=list(itertools.product(range(10),repeat=3))
def fb2(g,c):
    r=sum(g[i]==c[i] for i in range(3)); m=sum(g[i]!=c[i] and g[i] in c for i in range(3)); return (r,m)
print('with repeats allowed:',[c for c in allc if all(fb2(g,c)==f for g,f in clues)])
for o in [(7,5,3),(7,3,5),(4,3,5),(6,3,5)]:
    print(o,[fb(g,o)==f for g,f in clues])
print('UNIQUE: 735')
