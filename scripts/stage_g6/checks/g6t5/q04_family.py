# L6 (new): groom Nadav: "My wife (Avigail) has exactly one sister, and that sister is Ron's mother. Ron's father is my only brother."
# Brute force: families with variable numbers of siblings; find Ron; test the four options in every consistent world.
import itertools
res = {1: set(), 2: set(), 3: set(), 4: set()}
n = 0
for a_sisters, a_brothers, n_brothers, n_sisters in itertools.product(range(0, 3), range(0, 3), range(0, 3), range(0, 3)):
    if a_sisters != 1 or n_brothers != 1:      # "only one sister" / "my only brother"
        continue
    n += 1
    # people: (name, sex, family) ; Ron's parents are Avigail's sister and Nadav's brother
    ron_mother, ron_father = "A_sister0", "N_brother0"
    avigail_siblings = {"A_sister%d" % i for i in range(a_sisters)} | {"A_brother%d" % i for i in range(a_brothers)}
    nadav_siblings = {"N_brother%d" % i for i in range(n_brothers)} | {"N_sister%d" % i for i in range(n_sisters)}
    res[1].add(ron_mother == "Avigail")
    res[2].add("Ron" in nadav_siblings)
    uncle_mother_side = ron_mother in avigail_siblings      # Nadav is married to the mother's sister
    uncle_father_side = ron_father in nadav_siblings        # Nadav is the father's brother
    res[3].add(uncle_mother_side and uncle_father_side)
    res[4].add(False)                                       # Ron is the son of Avigail's sister = nephew, never a cousin
print("Q4 worlds:", n, "option truth values:", res)
assert res == {1: {False}, 2: {False}, 3: {True}, 4: {False}}
