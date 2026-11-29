"""Compare a blind solver's answers with a grade-6 test's key (multiple choice and typed answers).

usage: python3 scripts/compare_blind.py N "P1=3,2,2,4,3,1,4,1,2,1; P2=33,4,49,-14,...; ...; P6=..."
Multiple-choice answers are the option number; typed answers are the value (-14, 16.2, 18:50).
"""
import pathlib, re, sys

BIDI = re.compile("[‎‏‪-‮⁦-⁩]")

def norm(v):
    v = BIDI.sub("", v).replace("−", "-").replace("–", "-").strip().rstrip(".")
    v = re.sub(r"^(-?\d+),(\d{1,2})$", r"\1.\2", v)  # 16,2 -> 16.2
    try:
        return repr(float(v)) if ":" not in v else v
    except ValueError:
        return v

n, spec = sys.argv[1], sys.argv[2]
root = pathlib.Path(__file__).resolve().parent.parent
if not (root / "tests").exists():
    root = root.parent  # run from the site repo: scripts/stage_g6/ -> repo root
html = (root / f"tests/test_g6t{n}.html").read_text(encoding="utf-8")
main, key = re.split(r'class="answers[ "]', html, maxsplit=1)
parts_html = main.split('<div class="part-title">')[1:]
parts_key = re.split(r'<tr><th colspan="3">', key)[1:]
blind = {int(k): [x.strip() for x in v.split(",")] for k, v in re.findall(r"P(\d)\s*=\s*([^;]+)", spec)}
bad = total = 0
for p, (ph, pk) in enumerate(zip(parts_html, parts_key), 1):
    qs = re.split(r'<div class="q[ "]', ph)[1:]
    rows = re.findall(r"<tr><td>\d+</td><td>(.*?)</td>", pk)
    answers = blind.get(p, [])
    if not (len(qs) == len(rows) == len(answers)):
        print(f"P{p}: {len(qs)} questions, {len(rows)} key rows, {len(answers)} blind answers"); bad += 1
    for q, (body, row, ans) in enumerate(zip(qs, rows, answers), 1):
        total += 1
        cell = re.sub(r"<[^>]+>", "", row).strip()
        is_mc = 'class="opts' in body or 'class="fig-opts' in body
        want = cell[0] if is_mc else norm(re.split(r"\s*\(", cell)[0])
        got = ans if is_mc else norm(ans)
        if want != got:
            print(f"MISMATCH P{p}Q{q}: key {cell[:40]!r}, blind {ans!r}"); bad += 1
print(f"test ו{n}: {total} compared, {bad} mismatches")
