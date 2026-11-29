# Q6: Mrs Levi has exactly one son and one daughter. Tomer = the son's son; Mia = the daughter's daughter.
# What is Mia's mother to Tomer? Build the tree and compute the relation, then test all 4 options.
parent = {'בן': 'לוי', 'בת': 'לוי', 'תומר': 'בן', 'מיה': 'בת'}  # child -> the parent who descends from Levi
female = {'לוי', 'בת', 'מיה'}


def relation(x, y):  # what is x to y
    if parent.get(y) == x:
        return 'אימא' if x in female else 'אבא'
    if parent.get(parent.get(y)) == x:
        return 'סבתא' if x in female else 'סבא'
    if parent.get(x) and parent.get(x) == parent.get(parent.get(y)) and x != parent.get(y):
        return 'דודה' if x in female else 'דוד'
    if parent.get(parent.get(x)) and parent.get(parent.get(x)) == parent.get(parent.get(y)) and parent[x] != parent[y]:
        return 'בת דודה' if x in female else 'בן דוד'
    return '?'


# the daughter is the only daughter, so "Mia's mother" is forced
mothers = [p for c, p in parent.items() if c == 'מיה']
assert len(mothers) == 1
r = relation(mothers[0], 'תומר')
print('Q6:', r)
opts = {1: 'אימא', 2: 'סבתא', 3: 'בת דודה', 4: 'דודה'}
assert [k for k, v in opts.items() if v == r] == [4]
print('Q6 OK')
