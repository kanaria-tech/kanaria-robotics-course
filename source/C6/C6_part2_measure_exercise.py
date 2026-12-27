#!/usr/bin/env python3
"""Runs every experiment of the exercise C6_2_tea_time and writes what the program prints to C6_part2_webots_results.json.

    python3 C6/C6_part2_measure_exercise.py                    without Webots and without the control panel (stand-ins: C6_fake_webots), some seconds
    python3 C6/C6_part2_measure_exercise.py webots surprise    in a hidden Webots, only the experiments whose name contains the word;
                                                               it only compares with the file

The program moves the robot itself, there is no physics in it. So the numbers are the same with and without Webots.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "C6_part2_webots_results.json"
PROGRAM = HERE.parent / "webots_exercises/C6_2_tea_time/controllers/kitchen/kitchen.py"
TEA = ["teabag in cup", "hot water in cup"]
TIDY = TEA + ["cupboard closed", "kettle at stove"]
MILK = ["teabag in cup", "hot water in cup", "milk in cup", "cupboard closed", "fridge closed", "milk at fridge", "kettle at stove"]
VARIANTS = {
    "1 base": {},
    "2 tidy": dict(GOAL=TIDY),
    "3 tidy, elbow": dict(GOAL=TIDY, ELBOW=True),
    "4 surprise": dict(SURPRISE=True),
    "4 surprise, replan": dict(SURPRISE=True, REPLAN=True),
    "5 two guests": dict(GUESTS=2),
    "5 three guests": dict(GUESTS=3),
    "7 milk, tidy": dict(GOAL=MILK),
    "8 hand empty": dict(GOAL=TEA + ["hand empty"]),
    "9 my plan, still empty": dict(PLAN_FILE="my_plan.txt"),
    "9 file for one cup, two guests, unchecked": dict(PLAN_FILE="good.txt", GUESTS=2, CHECK=False),
    "9 two_hands, surprise, unchecked": dict(PLAN_FILE="two_hands.txt", SURPRISE=True, CHECK=False),
}
for file in ("good", "closed_door", "two_hands", "new_skill", "forgot", "almost"):
    VARIANTS[f"6 {file}"] = dict(PLAN_FILE=file + ".txt")
    if file != "good":
        VARIANTS[f"6 {file}, unchecked"] = dict(PLAN_FILE=file + ".txt", CHECK=False)
END = r"(?m)^.*(?:The robot has not moved|Left behind: .*)\.$"                      # the last line that the program prints


def plain(values):
    """runs the program without Webots until its last line"""
    text = PROGRAM.read_text(encoding="utf-8")
    for name, value in values.items():
        text, k = re.subn(rf"(?m)^{name} = [^#\n]*", lambda m: f"{name} = {value!r} ", text)
        assert k == 1, name
    text = text.replace("\nkitchen.stay()", "")                                     # do not wait until somebody stops the simulation
    env = dict(os.environ, PYTHONPATH=f"{HERE / 'C6_fake_webots'}:{PROGRAM.parent}", PYTHONSAFEPATH="1", PYTHONDONTWRITEBYTECODE="1")
    r = subprocess.run([sys.executable, "-c", f"__file__ = {str(PROGRAM)!r}\n" + text], env=env, capture_output=True, text=True)
    return r.stdout + r.stderr


def webots(values):
    sys.path.insert(0, str(HERE.parent / "tools"))
    from run_exercise import Run
    with Run("C6_2_tea_time", {k: repr(v) for k, v in values.items()}) as run:
        run.wait(END, 150)
        return run.output()


def main():
    real = "webots" in sys.argv
    words = [a for a in sys.argv[1:] if a != "webots"] or [""]
    done = json.loads(OUT.read_text()) if OUT.exists() else {}
    for name, values in VARIANTS.items():
        if any(w in name for w in words):
            text = (webots if real else plain)(values)
            lines = [re.sub(r" in [\d.]+ s\.$", ".", x) for x in text.splitlines() if re.match(r"Plan \d|\S+\.txt:|  \S.*: did not work|  looks around", x) or re.match(END, x)]
            print(name, *lines or [text], sep="\n    ", flush=True)
            if real and done[name] != lines:
                sys.exit("Webots gives another result than the file")
            done[name] = lines
    if not real:
        OUT.write_text(json.dumps({k: done[k] for k in VARIANTS if k in done}, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
