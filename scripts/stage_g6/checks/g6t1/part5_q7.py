o={1:lambda n:n%12==0,2:lambda n:(n+9)%3==0,3:lambda n:(n//2)%2==0,4:lambda n:(n+6)%4==0}
print("P5Q7 always true:",[k for k,f in o.items() if all(f(n) for n in range(6,6000,6))])
