#!/usr/bin/env python3
"""Dump a test's questions as JSON for writing learning-mode explanations.

Each item: position (idx), part, printed number, stem text, option texts, key option (1-4),
the answer-key explanation, and whether the question has a figure (see the PDF page for those).

Usage: python3 scripts/learning/dump_items.py b1 > /tmp/b1_items.json
"""
import html as htmllib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
NIKUD = re.compile(r"[֑-ׇ]")


def text(fragment: str) -> str:
    s = re.sub(r"<[^>]+>", " ", fragment)
    s = htmllib.unescape(s).replace("\xa0", " ")
    return re.sub(r"\s+", " ", NIKUD.sub("", s)).strip()


def items(test_id: str) -> list:
    src = (ROOT / "tests" / f"test_{test_id}.html").read_text(encoding="utf-8")
    main, key = re.split(r'<section class="answers', src, maxsplit=1)
    rows = re.findall(r"<tr><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td></tr>", key, re.S)
    # cut the main text at each part title and each question start
    marks = [(m.start(), "part", m) for m in re.finditer(r'<div class="part-title">(.*?)</div>|<h2[^>]*>(.*?)</h2>', main)]
    marks += [(m.start(), "q", m) for m in re.finditer(r'<div(?:\s[^>]*)?\sclass="q(?:"| (?!cell)[^"]*")', main)]
    marks.sort(key=lambda x: x[0])
    out, part = [], ""
    for i, (pos, kind, m) in enumerate(marks):
        if kind == "part":
            part = text(m.group(1) or m.group(2))
            continue
        end = marks[i + 1][0] if i + 1 < len(marks) else len(main)
        block = main[pos:end]
        block = re.split(r'<div class="example"|<p class="(?:next|end|stop)"|<h3|<div class="page-break"', block)[0]
        opts = re.findall(r"<li(?:\s[^>]*)?>(.*?)</li>", block, re.S)
        figopts = re.findall(r'class="fo"', block)
        stem_html = re.sub(r"<ol.*?</ol>", " ", block, flags=re.S)
        stem_html = re.sub(r"<svg.*?</svg>", " [ציור] ", stem_html, flags=re.S)
        row = rows[len(out)]
        out.append({
            "idx": len(out), "part": part, "num": text(row[0]),
            "stem": text(stem_html),
            "options": [re.sub(r"^\d\s*", "", text(o)) for o in opts] if opts else [f"ציור {k + 1}" for k in range(len(figopts))],
            "key": text(row[1]), "key_explain": text(row[2]),
            "figure": "<svg" in block,
        })
    if len(out) != len(rows):
        raise SystemExit(f"{test_id}: {len(out)} questions, {len(rows)} key rows")
    return out


if __name__ == "__main__":
    print(json.dumps(items(sys.argv[1]), ensure_ascii=False, indent=1))
