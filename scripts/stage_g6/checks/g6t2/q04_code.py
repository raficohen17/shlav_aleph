# Q4: 3 different digits. feedback = (correct & in place, correct & not in place)
import itertools
def fb(c,g): p=sum(a==b for a,b in zip(c,g)); return (p,len(set(c)&set(g))-p)
clues={(4,2,1):(1,0),(5,4,0):(0,1),(7,3,5):(0,2),(0,7,4):(0,0),(2,8,5):(0,1)}
sols=[c for c in itertools.permutations(range(10),3) if all(fb(c,g)==f for g,f in clues.items())]
print('codes:',sols); assert sols==[(3,5,1)]
for o in [(3,5,1),(5,3,1),(3,1,5),(1,5,3)]:
    print(o,[g for g,f in clues.items() if fb(o,g)!=f] or 'fits all')
