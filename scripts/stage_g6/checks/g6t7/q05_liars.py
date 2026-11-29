# L=ליאת R=רז O=עוז ; who ate the last pizza slice; exactly one liar
res=[]
for hid in 'LRO':
    L = hid=='R'          # ליאת: רז החביא
    R = not L             # רז: ליאת משקרת
    O = hid=='L'          # עוז: ליאת החביאה
    if [L,R,O].count(False)==1: res.append(hid)
print(res); assert res==['L']
print('UNIQUE: ליאת')
