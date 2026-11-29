days=['ראשון','שני','שלישי','רביעי','חמישי','שישי','שבת']
sol=[t for t in range(7) if (t-2-1)%7==4]   # the day before "shilshom" was Thursday
print([days[t] for t in sol],'->',[days[(t+2+1)%7] for t in sol])
assert len(sol)==1 and days[(sol[0]+3)%7]=='רביעי'
print('UNIQUE: יום רביעי (היום יום ראשון)')
