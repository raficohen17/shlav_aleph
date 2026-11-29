D = ["ראשון", "שני", "שלישי", "רביעי", "חמישי", "שישי", "שבת"]
sol = []
for today in range(7):
    if (today - 2) % 7 == (D.index("שבת") + 3) % 7:  # שלשום = שלושה ימים אחרי שבת
        sol.append((D[today], D[(today + 2 + 2) % 7]))  # יומיים אחרי מחרתיים
print("Q8 (today, answer):", sol)
assert [a for _, a in sol] == ["שני"]
