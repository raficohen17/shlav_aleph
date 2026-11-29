sol=[(so,co,b,n) for so in range(37) for co in range(37) for b in range(37) for n in range(37) if so+co+b+n==36 and so+b==20 and co==8 and b==9]
print(sol); assert len(sol)==1 and sol[0][3]==8
print('UNIQUE: 8 לא נרשמו')
