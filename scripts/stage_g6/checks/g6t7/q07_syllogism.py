# predicates: C (built by class), B (batteries), D (drives in dark). model = set of inhabited types.
import itertools
types=list(itertools.product([0,1],repeat=3))
opts={1:lambda m: not any(c and not d for c,b,d in m),              # אין רובוט של הכיתה שאינו נוסע בחושך
      2:lambda m: all(b for c,b,d in m if d),                        # כל מי שנוסע בחושך על סוללות
      3:lambda m: all(not b for c,b,d in m if not c),                # מי שלא של הכיתה אינו על סוללות
      4:lambda m: any(b and not c for c,b,d in m)}                   # יש רובוט על סוללות שלא של הכיתה
nec={k:True for k in opts}
for r in range(0,9):
    for m in itertools.combinations(types,r):
        if all(b for c,b,d in m if c) and all(d for c,b,d in m if b):
            for k,f in opts.items():
                if not f(m): nec[k]=False
print(nec); assert nec=={1:True,2:False,3:False,4:False}
print('UNIQUE: רק 1 נכון בהכרח')
