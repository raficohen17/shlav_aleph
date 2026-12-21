#!/usr/bin/env python3
"""Check a learning-mode explanation file (docs/learning/<id>.json) against its test.

Usage: python3 scripts/learning/check_learning.py b1 [b2 ...]   (exit 1 on any problem)
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dump_items import ROOT, items  # noqa: E402

OPTION_MAX = 220
TIP_MAX = 120
ANSWER_MAX = 300
NIKUD = re.compile(r"[֑-ׇ]")
CODE = re.compile(r"\([A-Z]\d+\)")
JARGON = ("מסיח",)


def visible_len(s: str) -> int:
    return len(s.replace("[[", "").replace("]]", ""))


def text_problems(where: str, s: str, limit: int) -> list:
    out = []
    if not isinstance(s, str) or not s.strip():
        return [f"{where}: empty"]
    if visible_len(s) > limit:
        out.append(f"{where}: {visible_len(s)} chars (max {limit})")
    if NIKUD.search(s):
        out.append(f"{where}: has nikud")
    if CODE.search(s):
        out.append(f"{where}: has a topic code")
    if s.count("[[") != s.count("]]") or re.search(r"\]\][^\[]*\]\]|\[\[[^\]]*\[\[", s):
        out.append(f"{where}: unbalanced [[ ]]")
    if "<" in s or ">" in s:
        out.append(f"{where}: has markup")
    for w in JARGON:
        if w in s:
            out.append(f"{where}: jargon '{w}'")
    return out


def key_number(key_text: str) -> int:
    """The key option as 1-4: stage B and grade 6 keys start with the digit, stage A keys with the letter א-ד."""
    m = re.match(r"\s*([1-4]|[אבגד](?![\u05d0-\u05ea]))", key_text)
    return 0 if not m else int(m.group(1)) if m.group(1).isdigit() else "אבגד".index(m.group(1)) + 1


def problems(data: dict, questions: list) -> list:
    out = []
    got = data.get("items", [])
    if len(got) != len(questions):
        return [f"{len(got)} items, test has {len(questions)} questions"]
    for q, it in zip(questions, got):
        where = f"#{q['idx']} ({q['part'][:6]} {q['num']})"
        if it.get("idx") != q["idx"] or str(it.get("num")) != q["num"]:
            out.append(f"{where}: idx/num mismatch ({it.get('idx')}/{it.get('num')})")
        if not q["options"]:  # typed answer: one explanation of the right answer
            if it.get("options"):
                out.append(f"{where}: typed question must have no option explanations")
            out += text_problems(f"{where} answer", it.get("answer", ""), ANSWER_MAX)
            out += text_problems(f"{where} tip", it.get("tip", ""), TIP_MAX)
            continue
        if it.get("key") != key_number(q["key"]):
            out.append(f"{where}: key {it.get('key')} but the test key is {key_number(q['key'])}")
        opts = it.get("options", [])
        if len(opts) != len(q["options"]):
            out.append(f"{where}: {len(opts)} explanations for {len(q['options'])} options")
        for j, s in enumerate(opts):
            out += text_problems(f"{where} option {j + 1}", s, OPTION_MAX)
        out += text_problems(f"{where} tip", it.get("tip", ""), TIP_MAX)
    return out


def main(ids: list) -> int:
    bad = 0
    for test_id in ids:
        data = json.loads((ROOT / "docs" / "learning" / f"{test_id}.json").read_text(encoding="utf-8"))
        found = problems(data, items(test_id))
        print(f"{test_id}: " + ("ok" if not found else f"{len(found)} problems"))
        for p in found:
            print("  " + p)
        bad += len(found)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
