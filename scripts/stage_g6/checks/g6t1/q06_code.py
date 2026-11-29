import itertools
def fb(g,c):
    return (sum(g[i]==c[i] for i in range(3)), sum(g[i]!=c[i] and g[i] in c for i in range(3)))
clues=[("497",(1,0)),("986",(0,1)),("042",(0,2)),("213",(0,0)),("582",(0,1))]
for distinct in (True,False):
    space=itertools.permutations("0123456789",3) if distinct else itertools.product("0123456789",repeat=3)
    sols=["".join(c) for c in space if all(fb(g,c)==w for g,w in clues)]
    print("Q6 distinct digits" if distinct else "Q6 any digits", sols)
    assert sols==["408"]
for o in ["480","408","406","508"]:
    print("  option",o,[fb(g,o)==w for g,w in clues])
