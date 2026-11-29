# Q2: line of 5. Who is first?
from itertools import permutations
N = ['הילה', 'יובל', 'ליאת', 'קרן', 'עדי']
sols = []
for o in permutations(N):
    p = lambda x: o.index(x) + 1
    if p('ליאת') != 4:
        continue
    if abs(p('הילה') - p('ליאת')) == 1:
        continue
    if p('עדי') in (1, 5):
        continue
    if abs(p('הילה') - p('יובל')) != 3:
        continue
    sols.append(o)
print('Q2 orders:', sols)
assert len(sols) == 1 and sols[0][0] == 'קרן'
print('Q2 OK')
