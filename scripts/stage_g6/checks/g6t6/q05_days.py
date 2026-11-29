# Q5: the day after "the day after tomorrow" (today+3) is Saturday. Which day was 3 days before yesterday?
D = ['ראשון', 'שני', 'שלישי', 'רביעי', 'חמישי', 'שישי', 'שבת']
sols = [D[(t - 1 - 3) % 7] for t in range(7) if D[(t + 3) % 7] == 'שבת']
print('Q5:', sols)
assert sols == ['שבת']
print('Q5 OK')
