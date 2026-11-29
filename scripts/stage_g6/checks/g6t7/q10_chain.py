import itertools
# R=יהלי B=סתיו G=אופיר Y=גפן W=שני ; R>B, B>G, R>Y, Y>G, W>B  (faster); options: 1 R fastest, 2 Y>B, 3 W>Y, 4 G slowest
opts={1:lambda w:w['R']==5,2:lambda w:w['Y']>w['B'],3:lambda w:w['W']>w['Y'],4:lambda w:w['G']==1}
nec={k:True for k in opts}; n=0
for perm in itertools.permutations(range(1,6)):
    w=dict(zip('RBGYW',perm))
    if w['R']>w['B']>w['G'] and w['R']>w['Y']>w['G'] and w['W']>w['B']:
        n+=1
        for k,f in opts.items():
            if not f(w): nec[k]=False
print(n,'orders;',nec); assert nec=={1:False,2:False,3:False,4:True}
print('UNIQUE: רק 4 נכון בהכרח')
