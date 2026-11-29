# אורי: "אחותה של אמי היא אמא של גל. לגל יש אחות אחת, שירה." מה שירה לאמא של אורי?
parent={'ori':'mom','gal':'aunt','shira':'aunt','mom':'grandma','aunt':'grandma'}
def siblings(a,b): return a!=b and parent.get(a)==parent.get(b)
def rel(x,y): # what is x to y
    if parent.get(x)==y: return 'בת'
    if parent.get(y)==x: return 'אם'
    if siblings(x,y): return 'אחות'
    if parent.get(x) and siblings(parent[x],y): return 'אחיינית'
    if parent.get(y) and siblings(parent[y],x): return 'דודה'
    if parent.get(x) and parent.get(y) and siblings(parent[x],parent[y]): return 'בת דודה'
    if parent.get(parent.get(x))==y: return 'נכדה'
print(rel('shira','mom'), '| to ori:',rel('shira','ori'))
assert rel('shira','mom')=='אחיינית'
print('UNIQUE: אחיינית')
