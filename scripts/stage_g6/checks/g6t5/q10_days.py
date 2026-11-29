D = ["ראשון", "שני", "שלישי", "רביעי", "חמישי", "שישי", "שבת"]
sols = []
for today in range(7):
    if (today - 1) % 7 == (D.index("חמישי") + 2) % 7:  # yesterday was two days after Thursday
        sols.append(D[(today + 2 + 3) % 7])  # three days after the day after tomorrow
print("Q10:", sols)
assert sols == ["שישי"]
