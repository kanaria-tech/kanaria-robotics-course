#!/usr/bin/env python3
"""Writes the tables of "What grows old, and when to look again" for the book, from source/lib/living.json.

    python3 source/tools/living_table.py            writes book/matter/living_table.tex
    python3 source/tools/living_table.py --check    only says if the file is up to date

It stops if a lecture is missing in living.json, or if a section in it does not exist in the chapter."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CHAPTERS = ROOT / "book/chapters"
OUT = ROOT / "book/matter/living_table.tex"
DATA = json.loads((ROOT / "source/lib/living.json").read_text(encoding="utf-8"))
PARTS = json.loads((ROOT / "source/lib/course_map.json").read_text(encoding="utf-8"))
LECTURES = DATA["lectures"]


def codes():
    """All lectures in the order of the course: A0, A1, A2_1, A2_2 ..."""
    for part in PARTS.values():
        for short in part["lectures"]:
            yield from [short] if (CHAPTERS / f"{short}.tex").exists() else [f"{short}_1", f"{short}_2"]


def check():
    order = list(codes())
    wrong = [f"{c}: not in living.json" for c in order if c not in LECTURES] + [f"{c}: no such lecture" for c in LECTURES if c not in order]
    sections = {}
    for code, (every, where, what) in LECTURES.items():
        if every not in DATA["classes"]:
            wrong.append(f"{code}: no class {every}")
        if where:
            text = (CHAPTERS / f"{code}.tex").read_text(encoding="utf-8")
            sections[code] = set(re.findall(r"^\\(?:deep)?topic\{([^}]+)\}", text, re.M))
            wrong += [f"{code}: no section {s}" for s in where if s not in sections[code]]
    known = {s for where in (v[1] for v in LECTURES.values()) for s in where}
    wrong += [f"event '{e[0]}': {s} stands at no lecture" for e in DATA["events"] for s in e[2] if s not in known]
    if wrong:
        sys.exit("\n".join(wrong))
    return order


def tex(words):
    return words.replace("_", r"\_").replace("ROS 2", "ROS~2")


def name(code):
    short, _, part = code.partition("_")
    return rf"\livelecture{{{code}}}{{{short}{' part ' + part if part else ''}}}"


def places(where):
    return ", ".join(rf"\livesection{{{s}}}" for s in where) or "all of it"


def table(macro, order, every, parts, caption, label):
    rows = [rf"{name(c)} & {places(LECTURES[c][1])} & {tex(LECTURES[c][2])}\\" for c in order if LECTURES[c][0] == every and c[0] in parts]
    head = r"\hd{Lecture} & \hd{Where} & \hd{What gets old}\\\midrule"
    return "\n".join([rf"\newcommand\{macro}{{\begin{{tabbox}}{{{caption}}}{{{label}}}{{P{{17mm}}P{{37mm}}L}}", head, *rows, r"\end{tabbox}}"])


def book(order):
    number = {k: sum(v[0] == k for v in LECTURES.values()) for k in DATA["classes"]}
    five = ", ".join(name(c) for c in order if LECTURES[c][0] == "five")
    small = [rf"{tex(LECTURES[c][2])} in {places(LECTURES[c][1])}" for c in order if LECTURES[c][0] == "five" and LECTURES[c][1]]
    small = ", ".join(small[:-1]) + " and " + small[-1]
    events = [rf"{tex(a)} & {tex(b)} & {places(s) if s else 'everywhere'}\\" for a, b, s in DATA["events"]]
    return "\n\n".join([
        "% made by source/tools/living_table.py from source/lib/living.json: do not edit",
        table("livehalf", order, "half", "ABCDE", "Twice a year.", "half"),
        table("liveyearabc", order, "year", "ABC", "Once a year, parts A to C.", "yearabc"),
        table("liveyearde", order, "year", "DE", "Once a year, parts D and E.", "yearde"),
        table("livetwo", order, "two", "ABCDE", "Every two years.", "two"),
        rf"\newcommand\livefive{{{five}}}\newcommand\livesmall{{{small}}}",
        "\n".join(rf"\newcommand\livenumber{k}{{{n}}}" for k, n in number.items()),
        rf"\newcommand\livesections{{{sum(len(v[1]) for v in LECTURES.values() if v[0] in ('half', 'year'))}}}   % to visit at least once a year",
        "\n".join([r"\newcommand\liveevents{\begin{tabbox}{Do not wait for the next visit when one of these things happens.}{events}{P{34mm}LP{30mm}}",
                   r"\hd{What happens} & \hd{What to do} & \hd{Where}\\\midrule", *events, r"\end{tabbox}}"]),
    ]) + "\n"


if __name__ == "__main__":
    new = book(check())
    if "--check" in sys.argv:
        old = OUT.exists() and OUT.read_text(encoding="utf-8") == new
        print("up to date" if old else "book/matter/living_table.tex is old: run this program without --check")
        sys.exit(not old)
    OUT.write_text(new, encoding="utf-8")
    print({k: sum(v[0] == k for v in LECTURES.values()) for k in DATA["classes"]}, sum(len(v[1]) for v in LECTURES.values()), "sections")
