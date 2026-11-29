# Q1: race of Hadar, Oz, Mika; exactly one of the three lies. Who came first?
from itertools import permutations
sols = []
for o in permutations(['הדר', 'עוז', 'מיקה']):
    p = o.index
    st = [p('הדר') < p('עוז'), p('עוז') < p('מיקה'), p('מיקה') == 2]
    if st.count(False) == 1:
        sols.append(o)
print('Q1 orders:', sols)
assert len(sols) == 1 and sols[0][0] == 'עוז'
print('Q1 OK first =', sols[0][0])
