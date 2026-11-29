# Part 2 checks: (a) the plan rule reproduces every shown term and the answer; (b) every "simple rule" family that fits all shown terms predicts the same next value.
from fractions import Fraction as F
import itertools
def fits(seq):
    """return dict family->prediction for all simple families fitting seq"""
    out={}; n=len(seq)
    d=[b-a for a,b in zip(seq,seq[1:])]
    if len(set(d))==1: out['const diff']=seq[-1]+d[0]
    if all(a!=0 for a in seq):
        r=[F(b,a) for a,b in zip(seq,seq[1:])]
        if len(set(r))==1: out['const ratio']=seq[-1]*r[0]
    d2=[b-a for a,b in zip(d,d[1:])]
    if len(d2)>=2 and len(set(d2))==1: out['const 2nd diff']=seq[-1]+d[-1]+d2[0]
    if len(d)>=3 and all(a!=0 for a in d):
        r=[F(b,a) for a,b in zip(d,d[1:])]
        if len(set(r))==1: out['geometric diffs']=seq[-1]+d[-1]*r[0]
    # x_n = a*x_{n-1}+b
    if n>=4 and seq[1]!=seq[0]:
        a=F(seq[2]-seq[1],seq[1]-seq[0]); b=seq[1]-a*seq[0]
        if all(seq[i+1]==a*seq[i]+b for i in range(n-1)): out['a*x+b']=a*seq[-1]+b
    # x_n = p*x_{n-1}+q*x_{n-2}, small ints
    if n>=5:
        for p,q in itertools.product(range(-3,4),repeat=2):
            if q and all(seq[i]==p*seq[i-1]+q*seq[i-2] for i in range(2,n)): out[f'{p}*prev+{q}*prev2']=p*seq[-1]+q*seq[-2]
    # alternating ops (+a then *b) / (*b then +a)
    for first in ('add','mul'):
        ops=[(first if i%2==0 else ('mul' if first=='add' else 'add')) for i in range(n-1)]
        adds=[seq[i+1]-seq[i] for i in range(n-1) if ops[i]=='add']
        muls=[F(seq[i+1],seq[i]) for i in range(n-1) if ops[i]=='mul' and seq[i]!=0]
        if len(adds)>=2 and len(muls)>=2 and len(set(adds))==1 and len(set(muls))==1 and len(muls)==ops.count('mul'):
            nxt=ops[(n-1)%2] if n-1<len(ops) else (first if (n-1)%2==0 else ('mul' if first=='add' else 'add'))
            out[f'alternate {first} first']= seq[-1]+adds[0] if nxt=='add' else seq[-1]*muls[0]
    # interleaved: next term belongs to the subsequence with parity of index n
    if n>=6:
        sub=seq[n%2::2]
        s=fits_simple(sub)
        other=fits_simple(seq[(n+1)%2::2])
        if s and other:
            for k,v in s.items(): out['interleaved/'+k]=v
    return out
def fits_simple(seq):
    out={}
    if len(seq)<3: return out
    d=[b-a for a,b in zip(seq,seq[1:])]
    if len(set(d))==1: out['const diff']=seq[-1]+d[0]
    if all(a!=0 for a in seq):
        r=[F(b,a) for a,b in zip(seq,seq[1:])]
        if len(set(r))==1: out['const ratio']=seq[-1]*r[0]
    if len(d)>=3:
        d2=[b-a for a,b in zip(d,d[1:])]
        if len(set(d2))==1: out['const 2nd diff']=seq[-1]+d[-1]+d2[0]
    if len(d)>=3 and all(a!=0 for a in d):  # 2 diffs always fit -> not evidence
        r=[F(b,a) for a,b in zip(d,d[1:])]
        if len(set(r))==1: out['geometric diffs']=seq[-1]+d[-1]*r[0]
    return out
S={2:([2,-6,18,-54],162,lambda s,i:s[i-1]*-3),
   4:([3,7,10,17,27,44],71,lambda s,i:s[i-1]+s[i-2]),
   5:([6,36,12,33,24,30,48],27,lambda s,i:s[i-2]*2 if i%2==0 else s[i-2]-3),
   7:([24,35,48,63,80],99,lambda s,i:(i+5)**2-1),
   8:([43,30,17,4,-9],-22,lambda s,i:s[i-1]-13),
   9:([11,12,15,20,27,36],47,lambda s,i:s[i-1]+(2*i-1)),
   10:([2,11,33,42,126,135],405,lambda s,i:s[i-1]+9 if i%2==1 else s[i-1]*3)}
start={2:1,4:2,5:2,7:0,8:1,9:1,10:1}
for q,(seq,ans,rule) in S.items():
    full=seq+[ans]
    for i in range(start[q],len(full)): assert rule(full,i)==full[i],(q,i)
    f=fits(seq)
    print(f'Q{q}: rule reproduces all {len(seq)} terms + answer {ans}; families fitting shown terms:',{k:int(v) if v==int(v) else v for k,v in f.items()})
    assert f and all(v==ans for v in f.values()),(q,f)
# Q1 table
T=[[20,14,8],[13,7,1],[6,0,None]]
for r in range(3):
    for c in range(3):
        if T[r][c] is None: continue
        if c and T[r][c-1] is not None: assert T[r][c]-T[r][c-1]==-6
        if r and T[r-1][c] is not None: assert T[r][c]-T[r-1][c]==-7
print('Q1: rows -6, columns -7 on all 8 shown cells; missing by row',0-6,'by column',1-7)
# alt for table: linear model v=a+b*r+c*col is forced by 8 cells -> unique
# Q3 rings: bottom[i+1]=bottom[i]+3*top[i]
top=[0,7,-4,6]; bot=[6,None,27,15,33]
# linear rule a*prev+b*top fitted on the two complete triples
sol=[(a,b) for a in range(-6,7) for b in range(-6,7) if a*27+b*-4==15 and a*15+b*6==33]
print('Q3: integer linear rules a*prev+b*top fitting the 2 full triples:',sol)
assert sol==[(1,3)]
x=[v for v in range(-200,200) if 6+3*0==v and v+3*7==27]
print('Q3: missing value consistent from both sides:',x); assert x==[6]
# other common ring rules on the full triples (prev,top,res): sum, difference, product, average, prev+2top, prev-top, 2prev+top ...
tri=[(27,-4,15),(15,6,33)]
alts={'prev+top':lambda p,t:p+t,'prev-top':lambda p,t:p-t,'prev*top':lambda p,t:p*t,'average':lambda p,t:(p+t)/2,'prev+2top':lambda p,t:p+2*t,'2prev+top':lambda p,t:2*p+t,'prev-2top':lambda p,t:p-2*t,'prev-3top':lambda p,t:p-3*t,'prev+3top':lambda p,t:p+3*t,'prev+top*top':lambda p,t:p+t*t}
print('Q3: named rules fitting:',[k for k,f in alts.items() if all(f(p,t)==r for p,t,r in tri)])
# Q6 machine
M={9:86,7:54,8:69}
assert all(x*x+5==y for x,y in M.items())
quad=[(a,b,c) for a in range(-5,6) for b in range(-20,21) for c in range(-60,61) if all(a*x*x+b*x+c==y for x,y in M.items())]
lin=[(a,b) for a in range(-50,51) for b in range(-200,201) if all(a*x+b==y for x,y in M.items())]
print('Q6: x*x+5 fits 3 pairs; integer quadratics fitting:',quad,'linear fitting:',lin,'-> 4 gives',4*4+5)
others={'x*(x+1)+c':[c for c in range(-50,50) if all(x*(x+1)+c==y for x,y in M.items())],'x*10-c':[c for c in range(-50,50) if all(x*10-c==y for x,y in M.items())],'2^x':[]}
print('Q6 other forms:',others)
