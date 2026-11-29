# גל: "רז ניצח."  רז: "טל ניצחה."  טל: "מה שרז אמר אינו נכון."  בדיוק אחד מהשלושה אינו אומר אמת.
sol = []
for win in ["גל", "רז", "טל"]:
    g = win == "רז"
    r = win == "טל"
    t = not r
    truth = (g, r, t)
    print(win, truth)
    if truth.count(False) == 1:
        sol.append(win)
print("Q10 solutions:", sol)
assert sol == ["רז"]
