# Types: (dance, show, trip). World = nonempty set of types + Yuval's type. Premises:
# all dance -> show ; show -> not trip ; Yuval trips.
import itertools
types=list(itertools.product([0,1],repeat=3))
opts={1:lambda W,y: y[0]==0,
      2:lambda W,y: all(t[0] for t in W if t[1]),
      3:lambda W,y: all(t[1] for t in W if not t[2]),
      4:lambda W,y: any(t[0] and t[2] for t in W)}
nec={k:True for k in opts}; n=0
for r in range(1,9):
    for W in itertools.combinations(types,r):
        for y in W:
            if not all(t[1] for t in W if t[0]): continue
            if not all(not t[2] for t in W if t[1]): continue
            if not y[2]: continue
            n+=1
            for k,f in opts.items():
                if not f(W,y): nec[k]=False
print("Q1 worlds",n,"necessarily true:",[k for k,v in nec.items() if v])
assert [k for k,v in nec.items() if v]==[1]
