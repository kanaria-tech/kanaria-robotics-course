"""Records the exercise C3_2_how_sure in hidden Webots and makes the animation of the slide.

    .venv/bin/python C3/C3_part2_webots_pictures.py record folder    runs a COPY of the exercise in real time: folder/NNN.jpg and folder/track.json
    .venv/bin/python C3/C3_part2_webots_pictures.py gif folder       animations/C3_part2_exercise_how_sure.gif

The copy differs from the exercise only in the place of the viewer, a very small board, and the lines that write the pictures."""

import json, math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT / 'lib'), str(ROOT / 'C3')]
import numpy as np

EYE, TARGET, FOV = np.array([0.0, -4.4, 8.9]), np.array([0.0, -0.05, 0.0]), 0.80


def camera():
    """axes of the viewer: forward, left, up (columns)"""
    f = (TARGET - EYE) / np.linalg.norm(TARGET - EYE)
    left = np.cross([0, 0, 1.0], f)
    left /= np.linalg.norm(left)
    return np.column_stack([f, left, np.cross(f, left)])


def axis_angle(R):
    a = math.acos((np.trace(R) - 1) / 2)
    v = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]) / (2 * math.sin(a))
    return *v, a


def record(out):
    from run_exercise import Run

    out.mkdir(parents=True, exist_ok=True)

    def prepare(copy):
        w = copy / 'worlds/how_sure.wbt'
        t = w.read_text()
        t, n = re.subn(r'orientation -0\.352031.*\n\s*position .*\n', 'orientation %.6f %.6f %.6f %.6f\n  position %.3f %.3f %.3f\n' % (*axis_angle(camera()), *EYE), t)
        t, m = re.subn('width 640 height 440', 'width 4 height 4', t)
        assert n == m == 1
        w.write_text(t)
        p = copy / 'controllers/estimate/estimate.py'
        t = p.read_text()
        old = '    log.append(board.show(state, P, world.truth()))\n'
        assert t.count(old) == 1
        t = t.replace(old, old + f'''    TRACK.append([*world.truth(), *state, P[0][0], P[0][1], P[1][1]])
    if len(log) % 5 == 0:
        world.robot.exportImage(r"{out}/%03d.jpg" % (len(log) // 5), 92)
''')
        t = t.replace('log = []\n', 'log, TRACK = [], []\n').replace('report(log)\n', f'report(log)\nimport json\njson.dump(TRACK, open(r"{out}/track.json", "w"))\n')
        p.write_text(t)

    with Run('C3_2_how_sure', {'USE_BEACONS': 'True'}, mode='realtime', prepare=prepare) as run:
        run.wait('The truth was', 150)
        print(run.output())
    print(len(list(out.glob('*.jpg'))), 'pictures')


def gif(folder):
    import cv2
    from canvas2d import Cv, from_arr, INK, GRY, SENSE, ACT, THINK, WHITE, PBf, write_gif, poly
    from start import ROOT as _

    tr = json.load(open(folder / 'track.json'))
    R, frames = camera(), []
    first = cv2.imread(str(folder / '001.jpg'))
    h, w = first.shape[:2]
    f = max(w, h) / 2 / math.tan(FOV / 2)
    W, H = 1240, 640

    def pixel(x, y, z=0.0):
        a, l, u = R.T @ (np.array([x, y, z]) - EYE)
        return w / 2 - f * l / a, h / 2 - f * u / a

    corners = np.array([pixel(x, y) for x in (-3.2, 3.2) for y in (-2.2, 2.2)] + [pixel(-3, 2, 0.7), pixel(3, 2, 0.7)])
    x0, y0 = corners.min(0) - 14
    x1, y1 = corners.max(0) + 14
    s = min(860 / (x1 - x0), H / (y1 - y0))
    x0, y0 = (x0 + x1) / 2 - 430 / s, (y0 + y1) / 2 - H / 2 / s
    for k in range(5, len(tr) // 5 + 1, 1):
        im = cv2.imread(str(folder / f'{k:03d}.jpg'))[..., ::-1].copy()
        im[:44, :44] = im[46, 2]  # the very small board of the copy
        M = np.float32([[s, 0, -s * x0], [0, s, -s * y0]])
        a = np.full((H, W, 3), [int(255 * v) for v in PBf], np.uint8)
        a[:, :860] = cv2.warpAffine(im, M, (860, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        c = from_arr(a)
        T = lambda x, y: tuple(s * (np.array(pixel(x, y)) - (x0, y0)))
        q = tr[: 5 * k]
        c.c.save()
        c.c.rectangle(0, 0, 860, H)
        c.c.clip()
        c.line([T(p[0], p[1]) for p in q[-190:]], WHITE, 9, 0.7)
        c.line([T(p[0], p[1]) for p in q[-190:]], SENSE, 5)
        c.line([T(p[3], p[4]) for p in q[-190:]], ACT, 3.5)
        x, y, _, ex, ey, _, a_, b_, c_ = q[-1]
        root = math.sqrt(max(0, (a_ - c_) ** 2 / 4 + b_ * b_))
        big, small, tn = 2.448 * math.sqrt((a_ + c_) / 2 + root), 2.448 * math.sqrt(max(1e-9, (a_ + c_) / 2 - root)), 0.5 * math.atan2(2 * b_, a_ - c_)
        P = [T(ex + big * math.cos(t) * math.cos(tn) - small * math.sin(t) * math.sin(tn), ey + big * math.cos(t) * math.sin(tn) + small * math.sin(t) * math.cos(tn)) for t in np.linspace(0, 2 * math.pi, 50)]
        poly(c, P, WHITE, 0.45)
        c.line(P, THINK, 6, close=True)
        c.c.restore()
        e = 100 * math.hypot(x - ex, y - ey)
        c.text(890, 62, 'teal: the real path', 31, SENSE, True)
        c.text(890, 108, 'orange: the estimate', 31, ACT, True)
        c.text(890, 154, 'violet: 95% ellipse', 31, THINK, True)
        c.text(890, 270, 'time', 29, GRY)
        c.text(890, 322, f'{5 * k * 0.096:.0f} s', 46, INK, True)
        c.text(890, 410, 'wrong by', 29, GRY)
        c.text(890, 462, f'{e:.0f} cm', 46, ACT, True)
        c.text(890, 572, 'Webots, seen from above', 27, GRY)
        c.text(890, 608, 'experiment 2', 27, GRY)
        frames.append(c.arr())
    write_gif(frames, str(ROOT / 'animations' / 'C3_part2_exercise_how_sure.gif'), 12, 128, dither='none', hold_last=14)


if __name__ == '__main__':
    {'record': record, 'gif': gif}[sys.argv[1]](Path(sys.argv[2]).resolve())
