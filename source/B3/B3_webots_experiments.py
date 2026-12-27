"""Runs the exercise B3_find_the_hole many times and writes B3_webots_results.json.     python3 B3/B3_webots_experiments.py [group ...]

Groups: experiments (the table in the README), same way (experiment 8 with the same longest way), race test (our two best values with other sets), scans (the curves on the slides), checks (is a result only an artefact of the simulator?, five sets),
luck (100 sets of camera errors for the first two experiments), wait (the plan nearly stops when the pin begins to sink), race (values that could win), more (pressing harder on a crooked pin).
Each case runs with ten sets of camera errors, 200 pins. Webots runs hidden, one at a time. One run takes 4 to 8 seconds, all 1,000 about two hours.
A single case: "group:name", for example  experiments:"camera 4 looks 3". Another file for the results: --file=PATH

A row of the results: pins in, not found, stuck, mean depth of the stuck pins (mm), time for each pin (s), largest force sideways in this set (N, mean
of 0.02 s), looks of the camera (only in the runs with the program of the second round)."""
import importlib.util
import json
import re
import statistics as st
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
from run_exercise import Run  # noqa: E402

FILE = HERE / "B3_webots_results.json"
LINE = re.compile(r"(?P<inside>\d+) of 20 pins are in\.\s+Not found: (?P<missed>\d+)\.\s+Stuck: (?P<stuck>\d+)(?:, at a depth of (?P<depth>\d+) mm)?\."
                  r"\s+Looks: (?P<looks>\d+)\.\s+Time for each pin: (?P<time>[\d.]+) s\.\s+Largest force sideways \(mean of 0\.02 s\): (?P<force>[\d.]+) N")
COLUMNS = ("inside", "missed", "stuck", "depth", "time", "force", "looks")
SP = {"PATTERN": '"spiral"'}
HAND, TIP = '"soft, turns at the hand"', '"soft, turns at the tip"'


def T(**k):
    return {**SP, **k}


def other_world(rods=16, walls=24, cfm=1e-6, step=2, friction=0.24):
    """The same world with other settings of the simulator."""
    spec = importlib.util.spec_from_file_location("maker", HERE / "B3_make_webots_world.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.RODS, m.WALLS, m.SOFT_CFM, m.STEP, m.FRICTION = rods, walls, cfm, step, friction
    return m.world()


LOOP = "            way = min(way + SPEED * hand.dt, end)\n"
WAIT = "            way = min(way + SPEED * hand.dt * (1 if hand.depth < 0.2 else 0.1), end)\n"       # when the pin begins to sink, the plan nearly stops


def one(job):
    settings, luck, world = job
    values = {k: str(v) for k, v in {**settings, "LUCK": luck}.items() if k != "loop"}

    def prepare(folder):
        if world:
            (folder / "worlds/find_the_hole.wbt").write_text(world)
        if "loop" in settings:                               # another line in the loop of the search
            p = folder / "controllers/find_hole/find_hole.py"
            t = p.read_text(encoding="utf-8")
            assert t.count(LOOP) == 1
            p.write_text(t.replace(LOOP, settings["loop"]), encoding="utf-8")

    with Run("B3_find_the_hole", values, prepare=prepare) as run:
        run.wait("pins are in|hand stops|Traceback", 200)
        m = LINE.search(run.output())
    if not m:
        print("no result:", settings, luck, Run.last_words[-300:])
        return None
    return [float(m[c]) if m[c] else None for c in COLUMNS]


GROUPS = {
    "experiments": [("none", {}), ("spiral", SP), ("line 0.5", T(LINE_DISTANCE=0.5)), ("line 3", T(LINE_DISTANCE=3.0)), ("speed 60", T(SPEED=60)),
                    ("press 3", T(PRESS=3)), ("press 50", T(PRESS=50)), ("stiffness 500", T(STIFFNESS=500)), ("stiffness 20000", T(STIFFNESS=20000)),
                    ("tilt 4 stiff", T(TILT=4.0)), ("tilt 4 hand", T(TILT=4.0, WRIST=HAND)), ("tilt 4 tip", T(TILT=4.0, WRIST=TIP)),
                    ("camera 4", T(CAMERA_ERROR=4.0)), ("camera 4 radius 10", T(CAMERA_ERROR=4.0, RADIUS=10.0)),
                    ("camera 4 looks 3", T(CAMERA_ERROR=4.0, LOOKS=3))],
    "scans": [(f"line {v}", T(LINE_DISTANCE=v)) for v in (1.0, 2.0, 2.5, 4.0)] + [(f"speed {v}", T(SPEED=v)) for v in (10, 40, 80, 120)] +
             [(f"press {v}", T(PRESS=v)) for v in (2, 5, 20, 35)] + [(f"stiffness {v}", T(STIFFNESS=v)) for v in (1000, 2000, 10000)] +
             [(f"tilt {v} stiff", T(TILT=v)) for v in (1.0, 2.0, 6.0)] + [(f"tilt {v} tip", T(TILT=v, WRIST=TIP)) for v in (2.0, 6.0)] +
             [(f"tilt 0 {n}", T(WRIST=w)) for n, w in (("hand", HAND), ("tip", TIP))] +
             [(f"camera {v}", T(CAMERA_ERROR=v)) for v in (1.0, 3.0)] + [(f"camera {v} none", {"CAMERA_ERROR": v}) for v in (0.5, 1.0, 4.0)],
    "checks": [(f"{what}, {name}", s, w) for what, w in (
                   ("time step 1 ms", dict(step=1)), ("time step 4 ms", dict(step=4)), ("contact ten times softer", dict(cfm=1e-5)),
                   ("contact ten times harder", dict(cfm=1e-7)), ("32 rods and 48 walls", dict(rods=32, walls=48)),
                   ("friction 0.12", dict(friction=0.12)), ("friction 0.36", dict(friction=0.36)))
               for name, s in (("none", {}), ("spiral", SP), ("speed 60", T(SPEED=60)), ("stiffness 500", T(STIFFNESS=500)),
                               ("tilt 4 stiff", T(TILT=4.0)), ("tilt 4 tip", T(TILT=4.0, WRIST=TIP)))],
    "more": [("tilt 4 stiff press 40", T(TILT=4.0, PRESS=40)), ("tilt 3 stiff", T(TILT=3.0)), ("tilt 5 stiff", T(TILT=5.0)), ("tilt 3 tip", T(TILT=3.0, WRIST=TIP)),
             ("tilt 5 tip", T(TILT=5.0, WRIST=TIP))],
    "same way": [("camera 4 radius 8.5", T(CAMERA_ERROR=4.0, RADIUS=8.5))],     # one search with nearly the same longest way (151 mm) as three looks with 5 mm (157 mm)
    "race test": [(f"race test, line {d}, speed {v}, press {n}, stiffness {k}, radius {r}", T(LINE_DISTANCE=d, SPEED=v, PRESS=n, STIFFNESS=k, RADIUS=r))
                  for d, v, n, k, r in ((1.5, 30, 20, 10000, 6.0), (1.5, 40, 30, 20000, 6.0))],       # the sets 11 to 20, which were not used for the choice
    "race": [(f"race line {d}, speed {v}, press {n}, stiffness {k}, radius {r}", T(LINE_DISTANCE=d, SPEED=v, PRESS=n, STIFFNESS=k, RADIUS=r)) for d, v, n, k, r in (
                 (1.5, 20, 10, 5000, 6.0), (1.2, 30, 20, 10000, 6.0), (1.2, 40, 20, 10000, 6.0), (1.0, 40, 20, 10000, 6.0), (1.0, 40, 30, 20000, 6.0),
                 (1.2, 40, 30, 20000, 6.0), (1.5, 30, 20, 10000, 6.0), (1.5, 40, 30, 20000, 6.0))],
    "wait": [("wait, " + n, {**s, "loop": WAIT}) for n, s in (("spiral", SP), ("press 3", T(PRESS=3)), ("speed 60", T(SPEED=60)), ("stiffness 20000", T(STIFFNESS=20000)))],
    "luck": [("none, 100 sets", {}), ("spiral, 100 sets", SP)],
}


def show(name, runs):
    good = [r[0] for r in runs]
    depth = [r[3] for r in runs if r[3] is not None]
    print(f"{name:44s} {len(runs):3d} runs  in {st.mean(good):5.1f} ({min(good):.0f} to {max(good):.0f})  not found {st.mean(r[1] for r in runs):4.1f}"
          f"  stuck {st.mean(r[2] for r in runs):4.1f} at {st.mean(depth) if depth else 0:4.1f} mm  {st.mean(r[4] for r in runs):.2f} s"
          f"  sideways {st.mean(r[5] for r in runs):5.1f} N (up to {max(r[5] for r in runs):.0f})", flush=True)


if __name__ == "__main__":
    file = next((Path(a[7:]) for a in sys.argv[1:] if a.startswith("--file=")), FILE)
    results = json.loads(file.read_text()) if file.exists() else {}
    for choice in [a for a in sys.argv[1:] if not a.startswith("--")] or list(GROUPS):
        group, _, only = choice.partition(":")
        print("##", group, flush=True)
        for name, settings, *world in GROUPS[group]:
            if only and name != only:
                continue
            seeds = {"checks": range(1, 6), "luck": range(1, 101), "race test": range(11, 21)}.get(group, range(1, 11))
            w = other_world(**world[0]) if world else None
            runs = [r for r in (one((settings, k, w)) for k in seeds) if r]
            if runs:
                results[name] = runs
                show(name, runs)
                file.write_text(json.dumps(results, indent=0))
