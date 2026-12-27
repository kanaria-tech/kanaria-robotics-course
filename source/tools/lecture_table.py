#!/usr/bin/env python3
"""Writes two lists into the README.md of the repository, each between its two marks: the table of all lectures, and how often they are looked at.

    python3 source/tools/lecture_table.py            writes it
    python3 source/tools/lecture_table.py --check    only says if it is up to date

Names come from the chapters of the book, the exercises from their folders, the parts from source/lib/course_map.json,
the times of the visits from source/lib/living.json. A lecture appears when its chapter stands in book/book.tex."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "source" / "webots_exercises"))
import start  # noqa: E402

PARTS = json.loads((ROOT / "source/lib/course_map.json").read_text(encoding="utf-8"))
EXERCISES = {e["code"]: e for e in start.exercises()}
LIVING = json.loads((ROOT / "source/lib/living.json").read_text(encoding="utf-8"))
READY = set(re.findall(r"^\\input\{chapters/(\w+)\}", (ROOT / "book/book.tex").read_text(encoding="utf-8"), re.M))


def title(code):
    """Title and subtitle of the lecture, from its chapter: \\lecture{A2}{part 2}{title}{subtitle}{A2_2}"""
    text = (ROOT / "book/chapters" / f"{code}.tex").read_text(encoding="utf-8")
    group = r"\{((?:[^{}]|\{[^{}]*\})*)\}"
    words = re.search(r"^\\lecture" + 4 * group, text, re.M).groups()[2:]
    return [re.sub(r"\\[a-z]+\{([^}]*)\}", r"\1", w).replace("~", " ").replace("{", "").replace("}", "") for w in words]


def table():
    """One part of the course after the other, each one can be folded."""
    lines = []
    for letter, part in PARTS.items():
        rows = []
        for short in part["lectures"]:
            for code in [c for c in (short, f"{short}_1", f"{short}_2") if c in READY and c in EXERCISES]:
                name, about = title(code)
                rows.append(f"| {code} | {name} | {about} | [{EXERCISES[code]['title']}](source/webots_exercises/{EXERCISES[code]['name']}/README.md) |")
        lines += [f"<details>\n<summary><b>{letter}: {part['name']}</b> ({len(rows)} lectures)</summary>\n",
                  "| | Lecture | What it is about | Exercise |", "| --- | --- | --- | --- |", *rows, "\n</details>\n"]
    return "\n".join(lines) + "\n"


def visits():
    """How many lectures somebody should look at, and how often."""
    lines = ["| How often | Lectures | What grows old there |", "| --- | --- | --- |"]
    for key, kind in LIVING["classes"].items():
        number = sum(v[0] == key for v in LIVING["lectures"].values())
        lines.append(f"| {kind['name']} | {number} | {kind['short']} |")
    return "\n".join(lines) + "\n"


def filled(text):
    for name, content in (("lectures", table()), ("visits", visits())):
        begin, end = f"<!-- {name}: made by source/tools/lecture_table.py -->\n", f"<!-- end of {name} -->"
        a, b = text.index(begin) + len(begin), text.index(end)
        text = text[:a] + content + text[b:]
    return text


if __name__ == "__main__":
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    new = filled(text)
    if "--check" in sys.argv:
        print("up to date" if new == text else "README.md: the lists of the lectures are old")
        sys.exit(new != text)
    readme.write_text(new, encoding="utf-8")
    print(f"{new.count('/README.md) |')} lectures")
