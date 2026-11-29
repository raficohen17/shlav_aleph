# Q7: yesterday was two days before Tuesday. Birthday is 10 days after tomorrow. Which weekday?
days=['ראשון','שני','שלישי','רביעי','חמישי','שישי','שבת']
ans=set()
for today in range(7):
    if (today-1)%7==(2-2)%7: ans.add(days[(today+1+10)%7])
print(ans); assert ans=={'שישי'}
