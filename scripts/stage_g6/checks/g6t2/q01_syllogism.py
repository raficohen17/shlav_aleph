# Q1: all team->club ; no club member is late ; some kid is late.  Types: (team, club, late). A "world" = non-empty set of kid types.
import itertools
types=list(itertools.product([0,1],repeat=3))
opts={
 1:lambda w:all(t for (t,c,l) in w if c),                 # every club member is in the team
 2:lambda w:all(c for (t,c,l) in w if not l),             # everyone who is not late is in the club
 3:lambda w:any(t and l for (t,c,l) in w),                # some team member is late
 4:lambda w:any(not t for (t,c,l) in w),                  # some kid is not in the team
}
for need_team in (False,True):
    worlds=[]
    for k in range(1,9):
        for w in itertools.combinations(types,k):
            if all(c for (t,c,l) in w if t) and not any(c and l for (t,c,l) in w) and any(l for (t,c,l) in w):
                if need_team and not any(t for (t,c,l) in w): continue
                worlds.append(w)
    nec=[o for o in opts if all(opts[o](w) for w in worlds)]
    print('team must be non-empty' if need_team else 'team may be empty', 'worlds',len(worlds),'necessarily true options:',nec)
    assert nec==[4]
