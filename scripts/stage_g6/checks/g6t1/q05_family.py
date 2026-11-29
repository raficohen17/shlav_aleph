# family tree: paternal grandfather PG has exactly one son (Dad) and one daughter (Aunt).
father={"Dad":"PG","Aunt":"PG","Galit":"Dad","Brother":"Dad","Son":"Husband","CousinM":"AuntHusband","Nephew":"Brother","PG":None,"Husband":None,"AuntHusband":None}
male={"Dad","Brother","Son","CousinM","Nephew","PG","Husband","AuntHusband"}
rel={"Brother":"אח של גלית","Son":"בן של גלית","CousinM":"בן דוד","Nephew":"אחיין","Dad":"אבא","PG":"סבא","Husband":"בעל","AuntHusband":"דוד"}
pg=father[father["Galit"]]
sons=[p for p in father if father[p]==pg and p in male]
assert len(sons)==1
ok=[rel[p] for p in father if p in male and father[p]==sons[0]]
print("Q5 boys whose father is the only son of Galit's paternal grandfather:",ok)
assert ok==["אח של גלית"]
