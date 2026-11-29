cases={26:(1,0),40:(0,1),12:(1,1),48:(1,1),84:(0,1),23:(1,0),62:(0,0),21:(0,0),15:(1,0)}
H={}
for k in range(2,13): H[f"div by {k}"]=lambda n,k=k:n%k==0
for t in range(1,100):
    H[f"n>{t}"]=lambda n,t=t:n>t; H[f"n<{t}"]=lambda n,t=t:n<t
H["units>tens"]=lambda n:n%10>n//10; H["units<tens"]=lambda n:n%10<n//10
for d in range(10):
    H[f"units>={d}"]=lambda n,d=d:n%10>=d; H[f"units<={d}"]=lambda n,d=d:n%10<=d; H[f"units=={d}"]=lambda n,d=d:n%10==d
    H[f"tens>={d}"]=lambda n,d=d:n//10>=d; H[f"tens<={d}"]=lambda n,d=d:n//10<=d
H["odd"]=lambda n:n%2==1; H["units odd"]=lambda n:(n%10)%2==1; H["tens odd"]=lambda n:(n//10)%2==1; H["tens even"]=lambda n:(n//10)%2==0
for k in range(2,10):
    H[f"digitsum div {k}"]=lambda n,k=k:(n%10+n//10)%k==0
    H[f"digitsum>{k+3}"]=lambda n,k=k:(n%10+n//10)>k+3
    H[f"digit product div {k}"]=lambda n,k=k:((n%10)*(n//10))%k==0
for lamp,name in ((0,"red"),(1,"green")):
    cons=[h for h,f in H.items() if all(bool(f(n))==bool(v[lamp]) for n,v in cases.items())]
    preds={bool(H[h](36)) for h in cons}
    print("Q10",name,"consistent hypotheses:",cons,"-> prediction for 36:",preds)
    assert preds=={True}
