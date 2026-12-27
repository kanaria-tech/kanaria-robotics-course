"""Pictures and records of the exercise B3_find_the_hole, taken from a hidden Webots. A COPY of the exercise runs, with some lines added.

    .venv/bin/python B3/B3_webots_pictures.py shot OUT.jpg 1.2 PATTERN='"spiral"'                 one picture at 1.2 s
    .venv/bin/python B3/B3_webots_pictures.py frames FOLDER 0.4 3.0 0.04 PATTERN='"spiral"'      pictures from 0.4 s to 3 s every 0.04 s
    .venv/bin/python B3/B3_webots_pictures.py records        place, tilt and forces in every step of some runs; the run "spiral" -> B3/B3_webots_records.npz
Add view=x,y,z,ax,ay,az,angle,fov to look from another place."""

import re
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "tools")]
from PIL import Image
from run_exercise import Run

OLD = "        self.time += self.dt\n"


def photos(times, folder, values, view=None, record=None, seconds=150, world=None):
    """Writes folder/0000.jpg ... for these simulated times, and a record of every step into the file record. Returns the output."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)

    def prepare(copy):
        p = copy / "controllers/find_hole/tools.py"
        t = p.read_text(encoding="utf-8")
        assert t.count(OLD) == 1
        wanted = {round(x, 3): f"{i:04d}" for i, x in enumerate(times)}
        new = OLD + f"        wanted = {wanted!r}\n        if round(self.time, 3) in wanted:\n"
        new += f"            self.robot.exportImage({str(folder) + '/'!r} + wanted[round(self.time, 3)] + '.jpg', 95)\n"
        if times:
            new += f"        if self.time > {max(times) + 0.1}:\n            print('pictures are ready', flush=True)\n"
        if record:
            side = "        self.side = hypot(self.force_x, self.force_y)\n"
            assert t.count(side) == 1
            t = t.replace(side, side + f"        open({str(record)!r}, 'a').write(' '.join(f'{{v:.6g}}' for v in (self.time, self.at['x'], self.at['y'], self.at['z'], "
                          "self.at['tilt x'], self.at['tilt y'], self.force_x, self.force_y, self.up, *getattr(self, 'seen', (0, 0)))) + '\\n')\n")
        p.write_text(t.replace(OLD, new), encoding="utf-8")
        if world:
            (copy / "worlds/find_the_hole.wbt").write_text(Path(world).read_text())
        if view:
            w = copy / "worlds/find_the_hole.wbt"
            v = view.split(",")
            s = re.sub(r"(?s)Viewpoint \{.*?\n\}", f"Viewpoint {{\n  fieldOfView {v[7]}\n  position {' '.join(v[:3])}\n  orientation {' '.join(v[3:7])}\n  near 0.01\n}}", w.read_text(), count=1)
            w.write_text(s)

    with Run("B3_find_the_hole", values, mode="realtime" if times else "fast", prepare=prepare) as run:
        run.wait("pictures are ready|hand stops|Traceback" if times else "pins are in|hand stops|Traceback", seconds)
        time.sleep(0.5)
        out = run.output()
    if "Traceback" in out or "hand stops" in out:
        print(out[-1500:])
    print(len(list(folder.glob("*.jpg"))), "pictures;", re.findall(r".*pins are in.*", out))
    return out


def records():
    """Columns: time, x, y, z, tilt x, tilt y (m, rad), force of the block on the pin x, y, up (N), place that the camera reported x, y (m)"""
    import numpy as np

    spiral = {"PATTERN": '"spiral"'}
    hand, tip = '"soft, turns at the hand"', '"soft, turns at the tip"'
    runs = {"none": {}, "spiral": spiral, "tilt stiff": {**spiral, "TILT": "4.0"}, "tilt hand": {**spiral, "TILT": "4.0", "WRIST": hand},
            "tilt tip": {**spiral, "TILT": "4.0", "WRIST": tip}}
    runs.update({f"depth {t}": {"TILT": f"{t}.0", "CAMERA_ERROR": "0.0"} for t in (1, 2, 3, 4, 5, 6)})
    runs.update({"press 2": {**spiral, "PRESS": "2"}, "press 3": {**spiral, "PRESS": "3"}, "press 50": {**spiral, "PRESS": "50"}, "speed 60": {**spiral, "SPEED": "60"},
                 "stiffness 500": {**spiral, "STIFFNESS": "500"}, "stiffness 20000": {**spiral, "STIFFNESS": "20000"}})
    out = {}
    for name, values in runs.items():
        place = Path(tempfile.mkdtemp()) / "record.txt"
        photos([], place.parent, values, record=place)
        a = np.array([[float(v) for v in r.split()] for r in place.read_text().splitlines() if r.count(" ") == 10])
        out[name] = a.astype(np.float32)
        print(name, a.shape, "deepest", -1000 * a[:, 3].min())
    np.savez_compressed(ROOT / "B3/B3_webots_records.npz", spiral=out["spiral"])     # the pictures need only this run; all 17 would be 12 MB


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "records":
        records()
    given = dict(a.split("=", 1) for a in sys.argv[2:] if "=" in a)
    place, world = given.pop("view", None), given.pop("world", None)
    if what == "shot":
        d = Path(tempfile.mkdtemp())
        photos([float(sys.argv[3])], d, given, place, world=world)
        im = Image.open(d / "0000.jpg")
        im.save(sys.argv[2], quality=93)
        print(im.size)
    if what == "frames":
        a, b, step = map(float, sys.argv[3:6])
        photos([round(a + i * step, 3) for i in range(round((b - a) / step) + 1)], sys.argv[2], given, place)
