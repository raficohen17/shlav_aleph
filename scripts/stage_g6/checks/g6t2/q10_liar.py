# Q10: race of 3, no ties. Ofir: "I finished before Shai". Shai: "I finished first". Dolev: "Ofir finished last". Exactly one lies. Who was 2nd?
import itertools
res=[]
for o in itertools.permutations('OSD'):
    st=[o.index('O')<o.index('S'), o[0]=='S', o[2]=='O']
    if st.count(False)==1: res.append((''.join(o),'liar: '+'OSD'[st.index(False)]))
print(res); assert len(res)==1 and res[0][0][1]=='D'
