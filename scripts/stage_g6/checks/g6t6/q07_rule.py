# Q7: Gali claps / Omri stomps on words. Enumerate a family of simple hypotheses per child; every hypothesis that
# fits all examples must give the same prediction for the new word.
ex = {'מחברת': (1, 1), 'חולצה': (1, 0), 'ארון': (0, 1), 'תפוז': (0, 0), 'שולחן': (1, 0), 'פרח': (0, 1),
      'מטרייה': (1, 1), 'דלת': (0, 0)}
new = 'מקלדת'
ABC = 'אבגדהוזחטיכלמנסעפצקרשתןםךףץ'
H = {}
for k in range(1, 9):
    H[f'len>={k}'] = lambda w, k=k: len(w) >= k
    H[f'len<={k}'] = lambda w, k=k: len(w) <= k
    H[f'len=={k}'] = lambda w, k=k: len(w) == k
H['len even'] = lambda w: len(w) % 2 == 0
H['len odd'] = lambda w: len(w) % 2 == 1
for c in ABC:
    H[f'has {c}'] = lambda w, c=c: c in w
    H[f'no {c}'] = lambda w, c=c: c not in w
    H[f'starts {c}'] = lambda w, c=c: w[0] == c
    H[f'ends {c}'] = lambda w, c=c: w[-1] == c
    for i in range(1, 4):
        H[f'letter{i + 1} is {c}'] = lambda w, c=c, i=i: len(w) > i and w[i] == c
H['has double letter'] = lambda w: len(set(w)) < len(w)
for who, name in ((0, 'גלי'), (1, 'עומרי')):
    fit = [h for h, f in H.items() if all(bool(f(w)) == bool(v[who]) for w, v in ex.items())]
    preds = {bool(H[h](new)) for h in fit}
    print('Q7', name, 'fitting hypotheses:', fit, 'prediction for new word:', preds)
    assert len(fit) >= 1 and preds == {who == 0}
print('Q7 OK: only Gali reacts')
