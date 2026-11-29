"""Find content repeated across the grade-6 tests: bold analogy pairs, keyed analogy answers, and nonsense words.

usage: python3 scripts/dupscan.py
"""
import collections, glob, pathlib, re

def text(s):
    """Plain text, with matres lectionis (י/ו) dropped so spelling variants (גילען / גלען) compare equal."""
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()
    return re.sub(r"(?<=\S)[יו](?=\S)", "", t)

stems, keys, words = collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(list)
for f in sorted(glob.glob(str(pathlib.Path(__file__).resolve().parents[2] / "tests" / "test_g6t*.html"))):
    t = re.search(r"g6t(\d+)", f).group(1)
    html = open(f, encoding="utf-8").read()
    main, key = re.split(r'class="answers[ "]', html, maxsplit=1)
    for pair in re.findall(r'<div class="pair">(.*?)</div>', main, re.S):
        stems[text(pair)].append(t)
    parts = re.split(r'<tr><th colspan="3">', key)[1:]
    if len(parts) >= 3:  # part 3 = analogies: the value in brackets is the keyed pair
        for v in re.findall(r"<td>\d+</td><td>\d\s*\(([^)]*)\)", parts[2]):
            keys[text(v)].append(t)
    for w in re.findall(r"מילה מומצאת[^<]*?[\"״”](\S+?)[\"״“]", main):
        words[w].append(t)
both = collections.defaultdict(list)  # a pair used as bold in one test and keyed in another also counts
for d in (stems, keys):
    for k, v in d.items():
        both[k] += v
for name, d in (("bold pair", stems), ("keyed analogy", keys), ("any pair (bold or keyed)", both), ("nonsense word", words)):
    dups = {k: v for k, v in d.items() if len(set(v)) > 1}
    print(f"{name}: {len(d)} distinct, {len(dups)} repeated")
    for k, v in sorted(dups.items()):
        print(f"   {k}  ←  tests {', '.join(sorted(set(v)))}")
