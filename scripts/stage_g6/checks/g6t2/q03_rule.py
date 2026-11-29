# Q3: robot. eyes light / hand raised. Check: every simple hypothesis consistent with the examples predicts the same for 58.
ex={15:(1,0),70:(1,1),52:(0,1),23:(0,0),45:(1,1),30:(1,0),64:(0,1),26:(0,0)}
query=58
def ds(n): return n//10+n%10
H={}
for k in range(2,11): H[f'divisible by {k}']=lambda n,k=k:n%k==0
H['even']=lambda n:n%2==0; H['odd']=lambda n:n%2==1
for t in range(1,100):
    H[f'> {t}']=lambda n,t=t:n>t; H[f'< {t}']=lambda n,t=t:n<t
for t in range(1,19):
    H[f'digit sum >= {t}']=lambda n,t=t:ds(n)>=t; H[f'digit sum <= {t}']=lambda n,t=t:ds(n)<=t
H['digit sum even']=lambda n:ds(n)%2==0; H['digit sum odd']=lambda n:ds(n)%2==1
H['units > tens']=lambda n:n%10>n//10; H['tens > units']=lambda n:n//10>n%10
for d in range(10):
    H[f'contains digit {d}']=lambda n,d=d:str(d) in str(n)
    H[f'units digit {d}']=lambda n,d=d:n%10==d
    H[f'tens digit {d}']=lambda n,d=d:n//10==d
H['tens digit odd']=lambda n:(n//10)%2==1; H['tens digit even']=lambda n:(n//10)%2==0
H['units digit odd']=lambda n:(n%10)%2==1
H['prime']=lambda n:n>1 and all(n%i for i in range(2,n))
H['square']=lambda n:int(n**.5)**2==n
res=[]
for i,name in enumerate(('eyes','hand')):
    cons=[h for h in H if all(bool(H[h](n))==bool(v[i]) for n,v in ex.items())]
    preds={bool(H[h](query)) for h in cons}
    print(name,'consistent hypotheses:',cons,'-> predictions for',query,preds)
    assert len(preds)==1; res.append(preds.pop())
print('answer: eyes',res[0],'hand',res[1]); assert res==[False,True]
