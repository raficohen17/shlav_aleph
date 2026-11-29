days=["ראשון","שני","שלישי","רביעי","חמישי","שישי","שבת"]
sols=[t for t in range(7) if (t+2+4)%7==2]   # 4 days after the day-after-tomorrow is Tuesday(index 2)
ans=[days[(t-2)%7] for t in sols]
print("Q3 today:",[days[t] for t in sols],"shilshom:",ans)
assert ans==["שני"]
