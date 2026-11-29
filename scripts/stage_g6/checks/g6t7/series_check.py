from fractions import Fraction as F
import itertools
S={1:([5,14,28,37,74,83],166),3:([19,13,7,1,-5],-11),4:([4,7,11,16,22,29],37),6:([F(3,10),F(9,10),F(27,10),F(81,10)],F(243,10)),
   7:([15,24,35,48,63],80),8:([4,-8,16,-32],64),9:([5,41,15,38,45,35,135],32)}
# intended rules
def r1(s):
    x=s[0]; out=[x]
    for i in range(len(s)): x = x+9 if i%2==0 else x*2; out.append(x)
    return out
intended={1:r1,
 3:lambda s:[19-6*i for i in range(len(s)+1)],
 4:lambda s:list(itertools.accumulate([4]+[3+i for i in range(len(s))])),
 6:lambda s:[F(3,10)*3**i for i in range(len(s)+1)],
 7:lambda s:[(i+4)**2-1 for i in range(len(s)+1)],
 8:lambda s:[4*(-2)**i for i in range(len(s)+1)],
 9:lambda s:[ (5*3**(i//2) if i%2==0 else 41-3*(i//2)) for i in range(len(s)+1)]}
for k,(s,a) in S.items():
    out=intended[k](s); assert out[:-1]==s and out[-1]==a,(k,out)
    print(k,'intended rule reproduces all terms, answer',a)
# alternative simple rules
def alts(s):
    res={}
    n=len(s)
    d=[s[i+1]-s[i] for i in range(n-1)]
    if len(set(d))==1: res['arith']=s[-1]+d[0]
    if all(x!=0 for x in s):
        q=[F(s[i+1])/s[i] for i in range(n-1)]
        if len(set(q))==1: res['geom']=s[-1]*q[0]
    d2=[d[i+1]-d[i] for i in range(len(d)-1)]
    if len(d2)>=2 and len(set(d2))==1: res['2nd diff const']=s[-1]+d[-1]+d2[0]
    if len(d)>=3 and all(x!=0 for x in d):
        q=[F(d[i+1])/d[i] for i in range(len(d)-1)]
        if len(set(q))==1: res['diffs geometric']=s[-1]+d[-1]*q[0]
    # x' = a x + b
    for a in [F(p,q) for p in range(-6,7) for q in (1,2,3)]:
        b=s[1]-a*s[0]
        if all(s[i+1]==a*s[i]+b for i in range(n-1)): res[f'x*{a}+{b}']=a*s[-1]+b
    # fib-like
    for p in range(-3,4):
        for q in range(-3,4):
            if n>=4 and all(s[i+2]==p*s[i+1]+q*s[i] for i in range(n-2)): res[f'fib {p},{q}']=p*s[-1]+q*s[-2]
    # alternating two ops (+a / *m), (*m / +a), (+a/+b)
    for a in range(-20,21):
        for m in [F(p,q) for p in range(-5,6) for q in (1,2)]:
            for first in (0,1):
                ok=True
                for i in range(n-1):
                    add=(i%2==first)
                    if s[i+1]!=(s[i]+a if add else s[i]*m): ok=False;break
                if ok: res[f'alt +{a}/*{m} first{first}']=(s[-1]+a if (n-1)%2==first else s[-1]*m)
        for b in range(-20,21):
            if all(s[i+1]==s[i]+(a if i%2==0 else b) for i in range(n-1)): res[f'alt +{a}/+{b}']=s[-1]+(a if (n-1)%2==0 else b)
    # interleaved: the sub-sequence that the next term belongs to
    sub=s[(n)%2::2]
    if len(sub)>=3:
        for nm,v in alts_simple(sub).items(): res['interleaved '+nm]=v
    return res
def alts_simple(s):
    res={}; n=len(s); d=[s[i+1]-s[i] for i in range(n-1)]
    if len(set(d))==1: res['arith']=s[-1]+d[0]
    if all(x!=0 for x in s):
        q=[F(s[i+1])/s[i] for i in range(n-1)]
        if len(set(q))==1: res['geom']=s[-1]*q[0]
    d2=[d[i+1]-d[i] for i in range(len(d)-1)]
    if len(d2)>=1 and len(set(d2))==1 and len(d)>=3: res['2nd diff']=s[-1]+d[-1]+d2[0]
    if len(d)>=2 and all(x!=0 for x in d):
        q=[F(d[i+1])/d[i] for i in range(len(d)-1)]
        if len(set(q))==1 and len(d)>=3: res['diffs geom']=s[-1]+d[-1]*q[0]
    return res
for k,(s,a) in S.items():
    r=alts(s); bad={n:v for n,v in r.items() if v!=a}
    print(k,'rules that fit:',{n:str(v) for n,v in r.items()},'| conflicting:',bad)
    assert not bad
# Q2 machine x*x+4
pairs=[(5,29),(9,85),(4,20)]
assert all(x*x+4==y for x,y in pairs)
fits=[(a,b,c) for a in range(-5,6) for b in range(-20,21) for c in range(-40,41) if all(a*x*x+b*x+c==y for x,y in pairs)]
print('Q2 quadratics a x^2+b x+c fitting:',fits,'inputs giving 68:',[x for x in range(-50,51) if x*x+4==68])
lin=[(a,b) for a in range(-30,31) for b in range(-99,100) if all(a*x+b==y for x,y in pairs)]; assert not lin
# Q5 rings: bottom_{i+1} = bottom_i + 3*top_i
top=[4,5,5,1]; bot=[5,17,32,None,50]
fits=[]
for k in range(-6,7):
    for c in range(-20,21):
        for m in range(-4,5):   # new = m*prev + k*top + c
            if m*5+k*4+c==17 and m*17+k*5+c==32:
                x=m*32+k*5+c
                if m*x+k*1+c==50: fits.append((m,k,c,x))
print('Q5 rules new=m*prev+k*top+c fitting all (m,k,c,missing):',fits); assert {f[3] for f in fits}=={47}
# other ring families: prev*top+c, (prev+top)*k+c, prev-top etc.
oth=[]
for k in range(-6,7):
    for c in range(-40,41):
        if 5*4*k+c==17 and 17*5*k+c==32:
            x=32*5*k+c
            if x*1*k+c==50: oth.append(('prod',k,c,x))
        if (5+4)*k+c==17 and (17+5)*k+c==32: oth.append(('sum',k,c))
print('other ring families:',oth); assert not oth
# Q10 table
top=[2,6,18,54]; bot=[-5,-1,11]
assert all(t-7==b for t,b in zip(top,bot)) and all(top[i+1]==3*top[i] for i in range(3))
alt=[(a,c) for a in range(-9,10) for c in range(-60,61) if all(a*t+c==b for t,b in zip(top,bot))]
print('Q10 bottom=a*top+c fits:',alt,'->',{a*54+c for a,c in alt}, 'row-only alt:',alts(bot))
print('ALL SERIES OK')
