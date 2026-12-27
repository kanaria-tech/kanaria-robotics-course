"""Pictures with perfect masks for the slides about masks (C3.5, C3.G20): eight rooms for the training, four new rooms for the test.

    .venv/bin/python C3/C3_part1_masks_rooms.py [show] [into=FOLDER]        -> /tmp/robotics/C3/masks/<room>.npz, or FOLDER/<room>.npz

The rooms r1 to r8 (training) and n1 to n3 (new) are made by chance, with a fixed start for each room: size of the furniture, colours,
pattern of the floor. The fourth new room is `home`, the living room of the lecture (C3_shared_textured_room.py).
The camera is the one of "Where can I drive?": 0.62 m above the floor, looking level, 58 degrees from top to bottom.
In every picture an extension lead lies on the floor in another way, 10 mm thick. It lies on whatever is flat there: floor, tile or carpet.
It may run under the furniture. All furniture stands on the floor.
Three names: 0 = floor, 1 = cable, 2 = everything else. The simulator knows them for every pixel.
Each file: im (n, 240, 320, 3), la (n, 240, 320), z = depth in metres (n, 240, 320), po = x, y, direction of the camera."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import C3_shared_textured_room as T
from C3_shared_textured_room import *

OUT = next((a[5:].rstrip('/') + '/' for a in sys.argv if a.startswith('into=')), '/tmp/robotics/C3/masks/')
os.makedirs(OUT, exist_ok=True)
W, H, FOVY, CAM = 320, 240, 58, 0.62
F = H / 2 / math.tan(math.radians(FOVY / 2))  # focal length in pixels: 216.5
FLOOR, CABLE, OTHER = 0, 1, 2
NAMES = ['floor', 'cable', 'everything else']
TRAIN, NEW = [f'r{k}' for k in range(1, 9)], ['n1', 'n2', 'n3', 'home']
SEG = 70  # pieces of the cable
RAD = 0.005  # its radius in metres


def colour(r, s=0.35, lo=0.25, hi=0.9):
    """a colour with little (s small) or much saturation"""
    v = r.uniform(lo, hi)
    c = v * (1 - s * r.uniform(0, 1, 3))
    return (*np.clip(c, 0.03, 0.97), 1)


def any_room(seed):
    """one furnished room made by chance; returns the MjSpec and the places of the furniture"""
    r = np.random.default_rng(1000 + seed)
    sp = mujoco.MjSpec()
    b = sp.worldbody
    base = colour(r, 0.35)
    second = tuple(np.clip(np.array(base[:3]) + r.uniform(-0.18, 0.18, 3), 0.03, 0.97)) + (1,)
    g(b, BX, [3.1, 2.6, 0.02], (2.0, 0, -0.02), base)
    kind = ['tiles', 'planks', 'stones', 'plain'][seed % 4]
    if kind == 'tiles':
        a = r.uniform(0.15, 0.45)
        for i in range(int(6.2 / a)):
            for j in range(int(5.2 / a)):
                if (i + j) % 2:
                    g(b, BX, [a / 2, a / 2, 0.0008], (-1.1 + a * (i + 0.5), -2.6 + a * (j + 0.5), 0.0008), second)
    elif kind == 'planks':
        a = r.uniform(0.08, 0.16)
        for j in range(int(5.2 / a)):
            x = -1.1
            while x < 5.1:
                l = r.uniform(0.6, 1.6)
                q = r.uniform(-0.08, 0.08)
                g(b, BX, [l / 2 - 0.004, a / 2 - 0.004, 0.0008], (x + l / 2, -2.6 + a * (j + 0.5), 0.0008), tuple(np.clip(np.array(second[:3]) + q, 0.03, 0.97)) + (1,))
                x += l
    elif kind == 'stones':
        for i in range(260):
            a, q = r.uniform(0.02, 0.12, 2)
            g(b, BX, [a, q, 0.0008], (r.uniform(-1, 5), r.uniform(-2.5, 2.5), 0.0008 + i * 5e-6), colour(r, 0.4), quat(rz(r.uniform(0, 3))))
    if r.uniform() < 0.5 or kind == 'plain':  # a flat carpet counts as floor: the robot may drive on it
        g(b, BX, [r.uniform(0.6, 1.1), r.uniform(0.5, 0.9), 0.003], (r.uniform(1, 3), r.uniform(-1, 1), 0.003), colour(r, 0.7), quat(rz(r.uniform(0, 3))))
    wall = colour(r, 0.2, 0.55, 0.95)
    for size, pos in (([0.05, 2.6, 1.25], (5.05, 0, 1.25)), ([3.1, 0.05, 1.25], (2.0, 2.62, 1.25)), ([3.1, 0.05, 1.25], (2.0, -2.62, 1.25)), ([0.05, 2.6, 1.25], (-1.05, 0, 1.25))):
        g(b, BX, size, pos, tuple(np.clip(np.array(wall[:3]) + r.uniform(-0.05, 0.05), 0, 1)) + (1,))
    for _ in range(5):  # pictures on the walls
        w, h = r.uniform(0.2, 0.6), r.uniform(0.2, 0.45)
        side = r.integers(4)
        u = r.uniform(-1.8, 1.8)
        pos, size = [((4.98, u, 1.5), [0.012, w, h]), ((2 + u, 2.55, 1.5), [w, 0.012, h]), ((2 + u, -2.55, 1.5), [w, 0.012, h]), ((-0.98, u, 1.5), [0.012, w, h])][side]
        g(b, BX, size, pos, colour(r, 0.9))
    busy = []  # x, y, radius of everything that stands on the floor

    def place(rad):
        for _ in range(200):
            x, y = r.uniform(-0.6, 4.6), r.uniform(-2.2, 2.2)
            if all(np.hypot(x - a, y - q) > rad + c for a, q, c in busy):
                busy.append((x, y, rad))
                return x, y
        return None

    for what in ['table', 'chair', 'chair', 'chair', 'cupboard', 'sofa', 'box', 'box', 'bin', 'plant', 'lamp'][: 8 + int(r.integers(4))]:
        p = place({'table': 0.65, 'cupboard': 0.5, 'sofa': 0.75}.get(what, 0.3))
        if p is None:
            continue
        x, y = p
        a, c, dark = r.uniform(0, 6.28), colour(r, 0.8), colour(r, 0.3, 0.1, 0.5)
        n0 = len(b.geoms)
        if what == 'table':
            table(b, x, y, a, (r.uniform(0.4, 0.6), r.uniform(0.3, 0.4)), r.uniform(0.68, 0.78))
            for e in b.geoms[n0:]:
                e.rgba = c
        elif what == 'chair':
            chair(b, x, y, a, c)
            for e in b.geoms[n0 + 2 :]:
                e.rgba = dark
        elif what == 'cupboard':
            half = [0.2, r.uniform(0.3, 0.5), r.uniform(0.4, 0.95)]
            g(b, BX, half, (x, y, half[2]), c, quat(rz(a)))
        elif what == 'sofa':
            f = b.add_frame(pos=(x, y, 0), quat=quat(rz(a)))
            for size, pos in (([0.35, 0.65, 0.17], (0, 0, 0.23)), ([0.08, 0.65, 0.2], (-0.3, 0, 0.55)), ([0.35, 0.07, 0.12], (0, 0.6, 0.48)), ([0.35, 0.07, 0.12], (0, -0.6, 0.48))):
                g(b, BX, size, pos, c).set_frame(f)
            for sx in (-0.3, 0.3):  # four feet: the seat begins 6 cm above the floor
                for sy in (-0.58, 0.58):
                    g(b, BX, [0.025, 0.025, 0.03], (sx, sy, 0.03), (0.15, 0.13, 0.12, 1)).set_frame(f)
        elif what == 'box':
            h = r.uniform(0.08, 0.2)
            g(b, BX, [r.uniform(0.08, 0.22), r.uniform(0.08, 0.2), h], (x, y, h), c, quat(rz(a)))
        elif what == 'bin':
            g(b, CY, [r.uniform(0.1, 0.16), 0.17, 0], (x, y, 0.17), c)
        elif what == 'plant':
            g(b, CY, [0.13, 0.14, 0], (x, y, 0.14), dark)
            for t in np.linspace(0, 6.28, 8)[:-1]:
                g(b, EL, [0.09, 0.05, 0.24], (x + 0.12 * c_(t), y + 0.12 * s_(t), 0.49), (0.18, r.uniform(0.4, 0.6), 0.30, 1), quat(rz(t) @ ry(0.45)))
        else:
            g(b, CY, [0.13, 0.012, 0], (x, y, 0.012), dark)
            g(b, CY, [0.012, 0.75, 0], (x, y, 0.75), dark)
            g(b, CY, [0.16, 0.11, 0], (x, y, 1.55), c)
    return sp, busy


HOME_BUSY = [(2.9, 0.85, 0.75), (2.25, 0.75, 0.35), (2.95, 1.62, 0.35), (4.55, -1.5, 0.6), (1.85, -0.75, 0.32), (4.35, 0.15, 0.3)]


class Views:
    def __init__(s, room, w=W, h=H, ss=2):
        if room == 'home':
            sp, s.busy = T.spec(), HOME_BUSY
        else:
            sp, s.busy = any_room(int(room[1:]) + (0 if room[0] == 'r' else 100))
        sp.visual.map.znear, sp.visual.map.zfar = 0.02, 60
        for _ in range(SEG):
            g(sp.worldbody, GT.mjGEOM_CAPSULE, [RAD, 0.02, 0], (0, 0, -1), (0, 0, 0, 1), (0.9, 0.3, 0.3, 0.1))  # turned: MuJoCo would ignore a later turn of a piece that starts straight
        s.R = Robot(spec=sp, w=w, h=h, ss=ss, fovy=FOVY, amb=0.55)
        s.m, s.d, s.w, s.h, s.ss, s.fovy = s.R.m, s.R.d, w, h, ss, FOVY
        s.wire = np.arange(s.m.ngeom - SEG, s.m.ngeom)
        mujoco.mj_forward(s.m, s.d)
        top = s.d.geom_xpos[:, 2] + s.m.geom_size[:, 2]
        s.flat = np.where((s.m.geom_type == GT.mjGEOM_BOX) & (top < 0.01))[0]
        s.dif0, s.amb0 = s.m.light_diffuse.copy(), s.m.vis.headlight.ambient.copy()

    def ground(s, p):
        """height of the highest flat thing (floor, tile, stone, carpet) at the place p"""
        d = p - s.d.geom_xpos[s.flat, :2]
        M = s.d.geom_xmat[s.flat].reshape(-1, 3, 3)
        a, q = d[:, 0] * M[:, 0, 0] + d[:, 1] * M[:, 1, 0], d[:, 0] * M[:, 0, 1] + d[:, 1] * M[:, 1, 1]  # in the frame of each flat box
        on = (abs(a) <= s.m.geom_size[s.flat, 0]) & (abs(q) <= s.m.geom_size[s.flat, 1])
        return max(0.0, (s.d.geom_xpos[s.flat, 2] + s.m.geom_size[s.flat, 2])[on].max(initial=0.0))

    look, depth = T.R3.look, T.R3.depth

    def cable(s, r, view):
        """a new cable: it starts anywhere in front of the camera, turns slowly and stays in the room"""
        L = r.uniform(0.045, 0.06)
        d, q = r.uniform(0.9, 2.4), view[2] + r.uniform(-0.5, 0.5)
        p, a, k = np.clip([view[0] + d * c_(q), view[1] + d * s_(q)], [-0.8, -2.3], [4.8, 2.3]), r.uniform(0, 6.28), 0.0
        col = [(0.08, 0.08, 0.09), (0.93, 0.93, 0.92), (0.90, 0.35, 0.12), (0.45, 0.45, 0.47), (0.12, 0.25, 0.6)][r.integers(5)]
        hp = s.ground(p)
        for i in s.wire:
            k = 0.85 * k + r.normal() * 0.11
            a += k
            n = p + L * np.array([c_(a), s_(a)])
            if not (-0.9 < n[0] < 4.9 and -2.4 < n[1] < 2.4):
                a += pi
                n = p + L * np.array([c_(a), s_(a)])
            hn = s.ground(n)
            s.m.geom_pos[i] = [*(p + n) / 2, (hp + hn) / 2 + RAD]  # both ends of each piece lie on the floor or on the carpet
            s.m.geom_quat[i] = quat(rz(a) @ ry(pi / 2 - math.atan2(hn - hp, L)))
            s.m.geom_size[i] = [RAD, L / 2, 0]
            s.m.geom_rgba[i] = (*col, 1)
            p, hp = n, hn
        mujoco.mj_forward(s.m, s.d)

    def pose(s, x, y, yaw):
        e = np.array([x, y, CAM])
        return s.look(e, e + np.array([c_(yaw), s_(yaw), 0]))

    def free_place(s, r):
        while True:
            x, y, a = r.uniform(-0.8, 4.7), r.uniform(-2.3, 2.3), r.uniform(0, 6.28)
            if all(np.hypot(x - p, y - q) > c + 0.3 for p, q, c in s.busy):
                ex, ey = x + 2 * c_(a), y + 2 * s_(a)  # at least 2 m to the wall in front
                if -1 < ex < 5 and -2.55 < ey < 2.55:
                    return x, y, a

    def light(s, k):
        s.m.light_diffuse[:] = s.dif0 * k
        s.m.vis.headlight.ambient[:] = np.asarray(s.amb0) * k

    def names(s):
        """the names of all pixels. A pixel is cable if two of its four parts show the cable"""
        r = s.R.r
        r.enable_segmentation_rendering()
        r.update_scene(s.d, s.R.cam, s.R.opt)
        q = r.render()[..., 0]
        r.disable_segmentation_rendering()
        parts = q.reshape(s.h, s.ss, s.w, s.ss).transpose(0, 2, 1, 3).reshape(s.h, s.w, -1)
        wire, flat = np.isin(parts, s.wire).sum(-1), np.isin(parts, s.flat).sum(-1)
        half = s.ss * s.ss / 2
        return np.where(wire >= half, CABLE, np.where(flat + wire >= half, FLOOR, OTHER)).astype(np.uint8)

    def picture(s):
        r = s.R.r
        r.update_scene(s.d, s.R.cam, s.R.opt)
        return cv2.resize(r.render(), (s.w, s.h), interpolation=cv2.INTER_AREA)


def make(room, n, seed):
    v, r = Views(room), np.random.default_rng(seed)
    out = dict(im=[], la=[], z=[], po=[])
    for _ in range(n):
        p = v.free_place(r)
        v.cable(r, p)
        v.pose(*p)
        v.light(r.uniform(0.75, 1.15))
        out['im'].append(np.clip(v.picture() + r.normal(0, 3, (H, W, 3)), 0, 255).astype(np.uint8))
        out['la'].append(v.names())
        if room in NEW:
            out['z'].append(cv2.resize(v.depth(), (W, H), interpolation=cv2.INTER_NEAREST).astype(np.float16))
        out['po'].append(p)
    out = {k: np.array(q) for k, q in out.items()}
    np.savez(OUT + room + '.npz', **out)
    la = out['la']
    print(room, len(la), 'pictures; share of the pixels: floor %.1f%%, cable %.2f%%, pictures with a cable %d' % ((la == 0).mean() * 100, (la == 1).mean() * 100, ((la == 1).sum((1, 2)) > 20).sum()))
    return out


if __name__ == '__main__':
    rows = []
    for k, room in enumerate(TRAIN + NEW):
        n = 420 if room in TRAIN else 100  # up to 320 for the training, 100 for the test in the same room
        o = make(room, 6 if 'show' in sys.argv else n, 50 + k)
        rows.append(np.hstack([np.vstack([o['im'][i], np.array([[46, 158, 91], [228, 87, 46], [60, 70, 80]], np.uint8)[o['la'][i]]]) for i in range(4)]))
    cv2.imwrite(OUT + 'show.jpg', np.vstack([np.hstack(rows[i : i + 2]) for i in range(0, 12, 2)])[..., ::-1])
