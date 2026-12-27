"""Checks a robot file (URDF) without a simulator: is it a tree, do the numbers make sense?
The main lines are shown on the slides A5.G21. This file checks a little more. Needs numpy only.

    .venv/bin/python A5/A5_part2_check_robot_file.py my_robot.urdf
    .venv/bin/python A5/A5_part2_check_robot_file.py --test        # tries it on files with planted mistakes (needs mujoco)

"ERROR" is certainly wrong. "LOOK" can be right: a person has to decide.
"""
import math
import sys
import xml.etree.ElementTree as ET

import numpy as np


# --- slide 1: is it a tree?
def check_tree(robot):
    links = [l.get("name") for l in robot.findall("link")]
    for name in sorted({str(n) for n in links if links.count(n) > 1}):
        print("ERROR two links with the name:", name)
    parent = {}
    for j in robot.findall("joint"):
        ends = [j.find(t) for t in ("parent", "child")]
        if None in ends:
            print("ERROR joint without parent or child:", j.get("name"))
            continue
        p, c = (e.get("link") for e in ends)
        for name in (p, c):
            if name not in links:
                print("ERROR unknown link:", name)
        if c in parent:
            print("ERROR two parents:", c)
        parent[c] = p
    if sum(name not in parent for name in links) != 1:
        print("ERROR there must be exactly one root")
    for name in links:                     # walk up to the root
        seen = set()
        while name in parent and name not in seen:
            seen.add(name)
            name = parent[name]
        if name in seen:
            print("ERROR loop at:", name)
            break


def number(part, key, who, default=None):
    """The value `key` of a line of the file as a number. A message and None if it is missing, or if it is no normal number."""
    text = default if part is None else part.get(key, default)
    try:
        if math.isfinite(float(text)):
            return float(text)
    except (TypeError, ValueError):        # None, or a word
        pass
    print("ERROR", who, key, "is missing" if text is None else f"is not a number: {text}")
    return None


# --- slide 2: do the numbers make sense?
def check_numbers(robot):
    total, without = 0, ""
    for l in robot.findall("link"):
        name, i = l.get("name"), l.find("inertial")
        if i is None:
            print("LOOK ", name, "has no mass")
            continue
        values = [number(i.find("mass"), "value", f"{name}: mass,")]
        values += [number(i.find("inertia"), k, f"{name}: inertia,") for k in "ixx iyy izz ixy ixz iyz".split()]    # all six are needed
        if None in values:
            without = ", without the links that have an error"
            continue
        m, xx, yy, zz, xy, xz, yz = values
        a, b, c = np.linalg.eigvalsh([[xx, xy, xz], [xy, yy, yz], [xz, yz, zz]])
        total += m
        if m <= 0 or a <= 0 or a + b < 0.999 * c:
            print("ERROR", name, "cannot exist")
        else:
            side = math.sqrt(6 / m * (b + c - a))
            print(f"LOOK  {name}: {m} kg, box up to {side:.2f} m")
    print(f"LOOK  together {total:.1f} kg{without}. Now weigh the robot.")
    for j in robot.findall("joint"):
        kind, lim, who = j.get("type"), j.find("limit"), f"{j.get('name')}: limit,"
        if lim is None:
            if kind in ("revolute", "prismatic"):
                print("ERROR", j.get("name"), "has no limit")
            continue
        number(lim, "effort", who)         # the format asks for these two in every limit
        number(lim, "velocity", who)
        if kind not in ("revolute", "prismatic"):
            continue
        lo, hi = number(lim, "lower", who, "0"), number(lim, "upper", who, "0")     # the format says: 0 if it is not written
        if None in (lo, hi):
            continue
        if lo > hi:
            print("ERROR", j.get("name"), "lower limit above the upper one")
        if lo == hi:
            print("LOOK ", j.get("name"), "cannot move: both limits are", lo)
        if kind == "revolute" and max(abs(lo), abs(hi)) > 2 * math.pi:
            print("LOOK ", j.get("name"), "more than a full turn. Limit in degrees?", lo, hi)
        if kind == "prismatic" and max(abs(lo), abs(hi)) > 5:
            print("LOOK ", j.get("name"), "slides more than 5 m. Limit in millimetres?", lo, hi)


if __name__ == "__main__" and "--test" not in sys.argv:
    file = ET.parse(sys.argv[1]).getroot()
    check_tree(file)
    check_numbers(file)

if __name__ == "__main__" and "--test" in sys.argv:
    import os
    sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
    from A5_part2_robot_file_tests import MISTAKES, urdf

    for k in MISTAKES:
        print("\n##", k or "correct file")
        check_tree(ET.fromstring(urdf(k)))
        check_numbers(ET.fromstring(urdf(k)))
    link = lambda n: f'<link name="{n}"/>'
    joint = lambda a, b: f'<joint name="{a}{b}" type="fixed"><parent link="{a}"/><child link="{b}"/></joint>'
    for name, L, K in (("tree", "abc", ("ab", "bc")), ("loop beside the root", "abc", ("bc", "cb")), ("all in a loop", "abc", ("ab", "bc", "ca")),
                       ("two parents", "abcd", ("ab", "ac", "bd", "cd")), ("two roots", "abcd", ("ab", "cd")), ("empty", "", ()),
                       ("two links with one name", "xyy", ("xy",))):
        print("\n##", name)
        check_tree(ET.fromstring("<robot>" + "".join(map(link, L)) + "".join(joint(*k) for k in K) + "</robot>"))
    print("\n## joint without child, inertia without a number, lower limit in degrees, slide of 700 (millimetres)")
    bad = ET.fromstring('<robot><link name="a"/><link name="b"><inertial><mass value="1"/><inertia ixx="nan" iyy="1" izz="1"/></inertial></link>'
                        '<joint name="j1" type="fixed"><parent link="a"/></joint>'
                        '<joint name="j2" type="revolute"><parent link="a"/><child link="b"/><limit lower="-90" upper="1.5" effort="1" velocity="1"/></joint>'
                        '<joint name="j3" type="prismatic"><parent link="a"/><child link="b"/><limit lower="0" upper="700" effort="1" velocity="1"/></joint></robot>')
    check_tree(bad)
    check_numbers(bad)
    inertia = 'ixx="1" iyy="1" izz="1" ixy="0" ixz="0" iyz="0"'
    limit = 'lower="0" upper="1" effort="1" velocity="1"'
    for name, I, L in (("nothing wrong", inertia, limit), ("ixy is missing", inertia.replace('ixy="0" ', ""), limit), ("effort and velocity are missing", inertia, 'lower="0" upper="1"'),
                       ("lower is NaN", inertia, limit.replace('lower="0"', 'lower="NaN"')), ("lower is a word", inertia, limit.replace('lower="0"', 'lower="zero"')),
                       ("no lower, no upper", inertia, 'effort="1" velocity="1"')):
        print("\n##", name)
        check_numbers(ET.fromstring(f'<robot><link name="a"/><link name="b"><inertial><mass value="1"/><inertia {I}/></inertial></link>'
                                    f'<joint name="j" type="revolute"><parent link="a"/><child link="b"/><limit {L}/></joint></robot>'))
