# Q6: Noam: "this man's only sister is a daughter of my grandmother, and my father has no sisters."
# Enumerate families: maternal grandma's children = mom + ms sisters + mb brothers; paternal grandma's children = dad + pb brothers (no sisters);
# Noam has ss sisters, sb brothers. Candidates: every man in the family. Who can the man be?
import itertools
roles=set()
for ms,mb,pb,ss,sb in itertools.product(range(3),repeat=5):
    people={}  # name -> (sex, mother)
    people['mom']=('F','MG'); people['dad']=('M','PG'); people['noam']=('M','mom')
    for i in range(ms): people[f'aunt_m{i}']=('F','MG')
    for i in range(mb): people[f'uncle_mother_side{i}']=('M','MG')
    for i in range(pb): people[f'uncle_father_side{i}']=('M','PG')
    for i in range(ss): people[f'sister{i}']=('F','mom')
    for i in range(sb): people[f'brother{i}']=('M','mom')
    people['grandpa_m']=('M','X1'); people['grandpa_p']=('M','X2')
    grandmas={'MG','PG'}
    for man,(sex,mo) in people.items():
        if sex!='M': continue
        sisters=[x for x,(s,m) in people.items() if s=='F' and m==mo and x!=man]
        if len(sisters)==1 and people[sisters[0]][1] in grandmas:
            roles.add(''.join(c for c in man if not c.isdigit()))
print('the man can only be:',roles); assert roles=={'uncle_mother_side'}
