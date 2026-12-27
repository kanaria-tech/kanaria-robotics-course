"""Takes the pictures of the camera of the exercise, for all calculations without Webots.

    .venv/bin/python C0/C0_record_pictures.py            -> recordings/C0/shifts.npz, sad.npz, nut.npz (three runs of Webots, about two minutes)

A COPY of the exercise runs in a hidden Webots with another program: it puts one place of the belt after the other under the camera and stores
the picture. The picture of a place does not depend on the numbers that a student sets, so one recording is enough for all settings.
Result: pictures[light] = array (shifts x 60, 96, 128, 3), numbers 0 to 255, red green blue, without noise, exposure 4 ms.
Two kinds of trouble are only here and not in the exercise: "sad" (a biscuit with a sad face) and "nut" (a steel nut on the belt)."""
import sys
import time
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT / 'C0')]
from C0_make_webots_world import biscuit  # noqa: E402
from run_exercise import Run  # noqa: E402

PROGRAM = '''
import sys, time
from controller import Supervisor
import bakery
if {kinds!r}:
    bakery.KINDS.clear()
    bakery.KINDS.update({kinds!r})
robot = Supervisor(); dt = int(robot.getBasicTimeStep())
camera = robot.getDevice("camera"); camera.enable(dt)
shop = robot.getFromDef("SHOP").getField("children")
sun, hood, lamp = robot.getFromDef("SUN").getField("intensity"), robot.getFromDef("HOOD").getField("translation"), robot.getFromDef("SUN").getField("location")
sys.modules["controller"].Supervisor = lambda: robot
from tools import SUNSHINE, sun_at
out = {{l: open({out!r} + "." + l, "wb") for l in {lights!r}}}
t0 = time.time()
for number in {shifts!r}:
    places = bakery.shift(number)
    moves = []
    for i, place in enumerate(places):
        if place["kind"] == "nut":
            from math import cos, sin, pi
            place["pieces"] = [([(18 * cos(pi * k / 3), 18 * sin(pi * k / 3)) for k in range(6)], *place["pieces"][0][1:4], 0.9)]
        for text in bakery.nodes(place, "P%d" % i):
            if place["kind"] == "sad":
                text = text.replace("textures/biscuit.png", "textures/sad.png")
            if place["kind"] == "nut":
                text = text.replace("textures/biscuit.png", "textures/nut.png")
            shop.importMFNodeFromString(-1, text)
        moves.append([robot.getFromDef("P%d" % i + s).getField("translation") for s in ("", "_CRUMBS")])
    robot.step(dt)
    print("shift", number, "baked after", round(time.time() - t0, 1), "s", flush=True)
    for light in {lights!r}:
        sun.setSFFloat(0.0 if light == "morning" else SUNSHINE)
        hood.setSFVec3f([0, 0, 0 if light == "hood" else 5])
        for k, m in enumerate(moves):
            lamp.setSFVec3f(sun_at(k, light == 'hood'))
            [f.setSFVec3f([0, 0, 0]) for f in m]
            robot.step(dt)
            robot.step(dt)
            if {scene!r} and light == {lights!r}[0] and k == 20:
                robot.exportImage({scene!r}, 95)
            image = camera.getImage()
            out[light].write(image)
            [f.setSFVec3f([0, 0, -5]) for f in m]
    for i in range(shop.getCount() - 1, -1, -1):
        shop.removeMF(i)
    robot.step(dt)
[f.close() for f in out.values()]
print("RECORDED after", round(time.time() - t0, 1), "s", flush=True)
while robot.step(dt) != -1:
    pass
'''


def record(out, shifts, lights, scene='', kinds=None, seconds=900):
    raw = str(Path(out).resolve()) + '.raw'

    def prepare(copy):
        t = copy / 'worlds/textures'
        cv2.imwrite(str(t / 'sad.png'), cv2.resize(biscuit(True, sad=True), (256, 256), interpolation=cv2.INTER_AREA)[..., ::-1])
        cv2.imwrite(str(t / 'nut.png'), nut()[..., ::-1])
        (copy / 'controllers/inspector/inspector.py').write_text(PROGRAM.format(out=raw, lights=list(lights), shifts=list(shifts), scene=scene, kinds=kinds), encoding='utf-8')

    with Run('C0_good_biscuits', prepare=prepare) as run:
        ok = run.wait('RECORDED|Traceback|Error:', seconds)
        time.sleep(0.5)
        print(run.output()[-1500:])
    got = {}
    for light in lights:
        f = Path(raw + '.' + light)
        a = np.frombuffer(f.read_bytes(), np.uint8).reshape(-1, 96, 128, 4)
        got[light] = a[..., 2::-1]
        f.unlink()
    np.savez_compressed(out, **got)
    print(out, {k: v.shape for k, v in got.items()})
    return ok


def nut(n=256):
    y, x = np.mgrid[0:n, 0:n] * 64.0 / n - 32.0
    a = np.ones((n, n, 3)) * 190.0
    a[np.hypot(x, y) < 9] = 40
    return a.astype(np.uint8)


if __name__ == '__main__':
    out = ROOT / 'recordings/C0'
    out.mkdir(parents=True, exist_ok=True)
    what = sys.argv[1:] or ['shifts', 'sad', 'nut']
    if 'shifts' in what:
        record(out / 'shifts.npz', range(1, 41), ['morning', 'sun', 'hood'])
    if 'sad' in what:
        record(out / 'sad.npz', range(1001, 1041), ['morning'], kinds={'good': 30, 'sad': 30})
    if 'nut' in what:
        record(out / 'nut.npz', [2001], ['morning'], kinds={'nut': 60})
