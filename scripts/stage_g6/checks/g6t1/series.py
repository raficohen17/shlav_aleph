def chk(name,shown,ans,gen):
    full=gen(len(shown)+1); assert full[:-1]==shown and full[-1]==ans,(name,full); print(name,"OK",full)
def inter(n):
    a,b=2,45;o=[]
    for i in range(n):
        if i%2==0:o.append(a);a*=2
        else:o.append(b);b-=4
    return o
chk("S1",[2,45,4,41,8,37,16],33,inter)
T=[[16-3*c-2*r for c in range(3)] for r in range(3)]
assert T==[[16,13,10],[14,11,8],[12,9,6]]; print("S2 OK",T)
def fib(n):
    o=[5,3]
    while len(o)<n:o.append(o[-1]+o[-2])
    return o
chk("S3",[5,3,8,11,19,30],49,fib)
chk("S4",[46,34,22,10,-2],-14,lambda n:[46-12*i for i in range(n)])
def it(s,f,n):
    o=[s]
    while len(o)<n:o.append(f(o[-1]))
    return o
chk("S5",[5,9,17,33,65],129,lambda n:it(5,lambda x:2*x-1,n))
chk("S6",[3,8,15,24,35],48,lambda n:[(i+2)**2-1 for i in range(n)])
chk("S7",[5,-15,45,-135],405,lambda n:it(5,lambda x:-3*x,n))
m=lambda x:x*x-3
assert [m(2),m(6),m(5),m(8)]==[1,33,22,61]; print("S8 OK")
def grow(n):
    o=[17];d=3
    while len(o)<n:o.append(o[-1]+d);d+=3
    return o
chk("S9",[17,20,26,35,47,62],80,grow)
top=[5,-4,7,1];bot=[5]
for t in top:bot.append(bot[-1]+2*t)
assert bot==[5,15,7,21,23]; print("S10 OK",bot)
# S10 alternative simple rules from the three complete triples (prev, top, result) excluding the unknown:
tr=[(5,5,15),(21,1,23)]
alts={"p+2t":lambda p,t:p+2*t,"p+t":lambda p,t:p+t,"p*t":lambda p,t:p*t,"p-t":lambda p,t:p-t,"p+t+5":lambda p,t:p+t+5,"3t":lambda p,t:3*t,"2p+t":lambda p,t:2*p+t,"p+t*t":lambda p,t:p+t*t,"p+3t-5":lambda p,t:p+3*t-5}
for k,f in alts.items():
    if all(f(p,t)==r for p,t,r in tr):
        # must also satisfy 15,-4 -> x and x,7 -> 21
        x=f(15,-4); print("  S10 rule",k,"fits complete triples; x=",x,"second check:",f(x,7)==21)
