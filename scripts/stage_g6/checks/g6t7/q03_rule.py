# Q3: two parrots. green whistles / red squawks. family of simple hypotheses.
ex={12:(1,0),35:(0,1),40:(1,1),18:(0,0),20:(1,0),46:(0,1)}
query=38
def ds(n): return n//10+n%10
H={}
for k in range(2,10): H[f'div{k}']=lambda n,k=k:n%k==0
for t in range(10,99): H[f'>{t}']=lambda n,t=t:n>t; H[f'<{t}']=lambda n,t=t:n<t
H['odd']=lambda n:n%2==1
H['ds_even']=lambda n:ds(n)%2==0; H['ds_odd']=lambda n:ds(n)%2==1
for t in range(1,18): H[f'ds>{t}']=lambda n,t=t:ds(n)>t; H[f'ds<{t}']=lambda n,t=t:ds(n)<t
H['tens>units']=lambda n:n//10>n%10; H['tens<units']=lambda n:n//10<n%10
for d in range(10):
    H[f'units={d}']=lambda n,d=d:n%10==d; H[f'has{d}']=lambda n,d=d:str(d) in str(n); H[f'tens={d}']=lambda n,d=d:n//10==d
H['tens_even']=lambda n:(n//10)%2==0; H['tens_odd']=lambda n:(n//10)%2==1
H['prime']=lambda n:all(n%i for i in range(2,n)); H['square']=lambda n:int(n**.5)**2==n
for who,name in ((0,'green'),(1,'red')):
    ok=[h for h,f in H.items() if all(bool(f(n))==bool(v[who]) for n,v in ex.items())]
    pred={bool(H[h](query)) for h in ok}
    print(name,'consistent:',ok,'-> prediction for',query,pred)
    assert len(pred)==1
print('UNIQUE: 38 -> רק האדום')
