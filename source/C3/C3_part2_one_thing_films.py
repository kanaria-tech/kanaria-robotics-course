"""Films for the slides about following one thing (C3.10, C3.G21): a small trolley with a printed box in the living room of the lecture.

    .venv/bin/python C3/C3_part2_one_thing_films.py [show | kind ...]      -> /tmp/robotics/C3/films/<kind>_<number>.npz

Three kinds: `turns` (the trolley turns and shows its other sides), `behind` (it drives behind two boxes), `double` (a trolley that looks the
same comes between it and the camera). 30 films of each kind for the test, 8 of each kind (numbers 100 and more) to choose the settings.
Every film: 160 pictures, 480 x 360, 20 pictures per second, 8 s. The camera is 0.62 m above the floor and sways a little, as on a robot that stands
and turns slowly. The simulator knows the truth: the box around the whole trolley, and how much of it can be seen.
Each file: jpg = the pictures as JPEG, box = u0, v0, u1, v1 of the whole trolley, seen = visible share, box2 = the same for the double, cam = x, y, direction."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import C3_shared_textured_room as T
from C3_shared_textured_room import *

OUT = '/tmp/robotics/C3/films/'
os.makedirs(OUT, exist_ok=True)
W, H, FOVY, CAM, FPS, N = 480, 360, 58, 0.62, 20, 160
F = H / 2 / math.tan(math.radians(FOVY / 2))  # focal length in pixels: 324.7
KINDS = ['turns', 'behind', 'double']
WHITE_, ORANGE, TEAL_, DARK_, YELLOW, VIOLET_, BROWN = (0.94, 0.94, 0.92, 1), (0.89, 0.34, 0.18, 1), (0.05, 0.54, 0.56, 1), (0.13, 0.17, 0.22, 1), (0.95, 0.66, 0.23, 1), (0.36, 0.32, 0.72, 1), (0.62, 0.47, 0.33, 1)


def trolley(sp, name, group):
    """a flat trolley with a box of 34 x 26 x 30 cm; every side of the box has another print"""
    b = sp.worldbody.add_body(name=name, pos=(0, 0, -3))
    b.mocap = True
    k = lambda size, pos, col, q=(1, 0, 0, 0), t=BX: setattr(g(b, t, size, pos, col, q), 'group', group)
    a, w, h, z = 0.17, 0.13, 0.15, 0.25
    k([0.19, 0.15, 0.015], (0, 0, 0.085), DARK_)
    for x in (-0.14, 0.14):
        for y in (-0.11, 0.11):
            k([0.035, 0.014, 0], (x, y, 0.036), (0.05, 0.05, 0.06, 1), quat(rx(pi / 2)), CY)
    k([a, w, h], (0, 0, z), BROWN)
    e = 0.002
    # the side +x: white with two orange bars; -x: dark with a yellow square; +y: green-blue with a white disc; -y: violet with three white bars
    k([e, w * 0.95, h * 0.95], (a, 0, z), WHITE_)
    k([e, w * 0.8, 0.025], (a + e, 0, z + 0.07), ORANGE)
    k([e, 0.03, 0.09], (a + e, 0.05, z - 0.04), ORANGE)
    k([e, w * 0.95, h * 0.95], (-a, 0, z), DARK_)
    k([e, 0.06, 0.06], (-a - e, -0.02, z), YELLOW)
    k([a * 0.95, e, h * 0.95], (0, w, z), TEAL_)
    k([0.08, e, 0], (0, w + e, z), WHITE_, quat(rx(pi / 2)), CY)
    k([a * 0.95, e, h * 0.95], (0, -w, z), VIOLET_)
    for x in (-0.09, 0, 0.09):
        k([0.02, e, 0.11], (x, -w - e, z), WHITE_)


def smooth(t):
    return t * t * (3 - 2 * t)


def path(kind, r):
    """x, y, direction of the trolley, and of its double, for every picture"""
    t = np.arange(N) / FPS
    s = t / t[-1]
    side = r.choice([-1, 1])
    turn0 = r.uniform(0, 6.28)
    far = np.c_[np.full(N, 9.0), np.full(N, 9.0), np.zeros(N)]
    wob = r.uniform(0.02, 0.08) * np.sin(2 * pi * r.uniform(0.15, 0.3) * t + r.uniform(0, 6))
    if kind == 'turns':
        y = -0.95 + side * (smooth(s) * 2 - 1) * r.uniform(0.3, 0.9)
        x = r.uniform(1.5, 2.6) + r.uniform(-0.4, 0.5) * s + wob
        a = turn0 + r.choice([-1, 1]) * np.radians(r.uniform(90, 220)) * (s + 0.05 * np.sin(2 * pi * s))
        return np.c_[x, y, a], far
    a = turn0 + np.radians(r.uniform(-25, 25)) * s
    if kind == 'behind':
        wait = r.uniform(0, 0.15)  # it may stand still for a moment behind the boxes
        q = np.clip(s / (1 - wait), 0, None)
        q = np.where(q < 0.5, q, np.maximum(0.5, q - wait / (1 - wait)))
        y = -0.95 + side * (q * 2 - 1) * r.uniform(0.95, 1.2)
        x = r.uniform(2.35, 2.8) + 0.2 * wob
        return np.c_[np.broadcast_to(x, N), y, a], far
    y = -0.95 + side * (s * 2 - 1) * r.uniform(0.6, 1.1)
    x = r.uniform(2.2, 2.8) + wob
    y2 = -0.95 - side * (np.clip(s * r.uniform(0.95, 1.1), 0, 1) * 2 - 1) * r.uniform(0.6, 1.1)
    x2 = x - r.uniform(0.42, 0.65)
    return np.c_[x, y, a], np.c_[x2, y2, a + np.radians(r.uniform(-15, 15))]


class Film:
    def __init__(s, w=W, h=H, ss=2):
        def extra(sp):
            trolley(sp, 'A', 1)
            trolley(sp, 'B', 2)

        s.q = T.R3(w, h, FOVY, ss, extra=extra)
        s.m, s.d, s.w, s.h, s.ss = s.q.m, s.q.d, w, h, ss
        p = s.d.geom_xpos
        s.boxes = [i for i in range(s.m.ngeom) if np.hypot(*(p[i, :2] - (1.87, -0.74))) < 0.1 and s.m.geom_bodyid[i] == 0 and p[i, 2] > 0.1]
        s.z0 = s.m.geom_pos[s.boxes, 2].copy()
        s.id = [s.m.body_mocapid[mujoco.mj_name2id(s.m, mujoco.mjtObj.mjOBJ_BODY, n)] for n in 'AB']
        s.dif0, s.amb0 = s.m.light_diffuse.copy(), np.array(s.m.vis.headlight.ambient)

    def put(s, a, b, boxes):
        for i, (x, y, t) in zip(s.id, (a, b)):
            s.d.mocap_pos[i] = (x, y, 0 if x < 6 else -3)
            s.d.mocap_quat[i] = (c_(t / 2), 0, 0, s_(t / 2))
        s.m.geom_pos[s.boxes, 2] = s.z0 if boxes else -5
        mujoco.mj_forward(s.m, s.d)

    def light(s, k):
        s.m.light_diffuse[:] = s.dif0 * k
        s.m.vis.headlight.ambient[:] = s.amb0 * k

    def groups(s, only=None):
        s.q.R.opt.geomgroup[:3] = 1 if only is None else 0
        if only is not None:
            s.q.R.opt.geomgroup[only] = 1

    def pixels(s, group, only):
        s.groups(group if only else None)
        k = np.isin(s.q.seg(), np.where(s.m.geom_group == group)[0])
        s.groups()
        return k

    def truth(s, group):
        whole, part = s.pixels(group, True), s.pixels(group, False)
        if whole.sum() < 40:
            return [0, 0, 0, 0], 0.0
        v, u = np.where(whole)
        return [u.min() / s.ss, v.min() / s.ss, (u.max() + 1) / s.ss, (v.max() + 1) / s.ss], part.sum() / whole.sum()

    def picture(s):
        return cv2.resize(s.q.fast(), (s.w, s.h), interpolation=cv2.INTER_AREA)


def camera(r):
    t = np.arange(N) / FPS
    c = np.c_[np.full(N, -0.6) + 0.10 * np.sin(2 * pi * t / r.uniform(7, 12) + r.uniform(0, 6)), np.full(N, -0.9), np.radians(5) * np.sin(2 * pi * t / r.uniform(5, 9) + r.uniform(0, 6))]
    return c, 1 + 0.12 * np.sin(2 * pi * t / r.uniform(4, 9) + r.uniform(0, 6))


def make(f, kind, number, n=N):
    r = np.random.default_rng([KINDS.index(kind), number])
    a, b = path(kind, r)
    cam, light = camera(r)
    o = dict(jpg=[], box=[], seen=[], box2=[], seen2=[], cam=cam, a=a, b=b)
    for i in range(0, N, N // n):
        f.put(a[i], b[i], kind == 'behind')
        f.q.pose(cam[i, 0], cam[i, 1], cam[i, 2], CAM)
        f.light(light[i])
        im = np.clip(f.picture() + r.normal(0, 4, (f.h, f.w, 3)), 0, 255).astype(np.uint8)
        o['jpg'].append(cv2.imencode('.jpg', im[..., ::-1], [1, 95])[1].ravel())
        q, s = f.truth(1)
        o['box'].append(q), o['seen'].append(s)
        q, s = f.truth(2) if kind == 'double' else ([0.0] * 4, 0.0)
        o['box2'].append(q), o['seen2'].append(s)
    return o


def store(fn, o):
    j = np.empty(len(o['jpg']), object)
    j[:] = o['jpg']
    np.savez(fn, **{**{k: np.array(v) for k, v in o.items() if k != 'jpg'}, 'size': np.array([len(a) for a in j]), 'jpg': np.concatenate(o['jpg'])})


def read(kind, number):
    q = dict(np.load(f'{OUT}{kind}_{number}.npz'))
    e = np.cumsum(q['size'])
    q['im'] = [cv2.imdecode(q['jpg'][b - n : b], 1) for b, n in zip(e, q['size'])]  # blue, green, red, as OpenCV wants it
    return q


if __name__ == '__main__':
    f = Film()
    if 'show' in sys.argv:
        rows = []
        for kind in KINDS:
            for k in (0, 1):
                o = make(f, kind, k, 8)
                row = []
                for j, q, s in zip(o['jpg'], o['box'], o['seen']):
                    im = cv2.imdecode(j, 1)
                    cv2.rectangle(im, (int(q[0]), int(q[1])), (int(q[2]), int(q[3])), (0, 255, 0) if s > 0.25 else (0, 0, 255), 2)
                    cv2.putText(im, f'{s:.2f}', (8, 30), 0, 1, (0, 0, 0), 2)
                    row.append(cv2.resize(im, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA))
                rows.append(np.hstack(row))
        cv2.imwrite(OUT + 'show.jpg', np.vstack(rows))
    else:
        for kind in [k for k in KINDS if k in sys.argv] or KINDS:
            for k in [*range(100, 108), *range(30)]:
                o = make(f, kind, k)
                store(f'{OUT}{kind}_{k}.npz', o)
            print(kind, 'visible share, smallest of each film', np.round(np.sort([np.load(f'{OUT}{kind}_{k}.npz')['seen'].min() for k in range(30)]), 2), flush=True)
