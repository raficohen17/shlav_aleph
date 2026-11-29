# Q5: lanes 1-5. Y in 4; N next to M; H not next to Y; N not next to H. Who is in lane 3?
import itertools
P='EYMNH'
sols=[]
for p in itertools.permutations(P):
    q={x:i+1 for i,x in enumerate(p)}
    if q['Y']==4 and abs(q['N']-q['M'])==1 and abs(q['H']-q['Y'])!=1 and abs(q['N']-q['H'])!=1: sols.append(''.join(p))
print('arrangements:',sols,'lane 3:',{s[2] for s in sols}); assert sols==['HMNYE']
