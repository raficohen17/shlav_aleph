# Q2: race, no ties. M before A(riel); A before S; N after M; O after S.
import itertools
P=['M','A','S','N','O']
ok=[p for p in itertools.permutations(P) if p.index('M')<p.index('A')<p.index('S') and p.index('N')>p.index('M') and p.index('O')>p.index('S')]
opts={1:lambda p:p.index('N')<p.index('S'), 2:lambda p:p.index('O')==4, 3:lambda p:p.index('O')>p.index('A'), 4:lambda p:p.index('A')==1}
nec=[o for o in opts if all(opts[o](p) for p in ok)]
print('orders',len(ok),'necessarily true:',nec); assert nec==[3]
