import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *

do = do_(sys.argv[1:])
DW = (0.80, 0.86, 0.90)
MUT = (0.36, 0.45, 0.53)
S = 760


def mix(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


def glow(c, x, y, r, col, k=3):
    [c.circ(x, y, r * (1 + 0.55 * i), fill=col, a=0.13) for i in range(k, 0, -1)]
    c.circ(x, y, r, fill=col)


CHAIN = [
    ['pelvis', 'left_hip_pitch_link', 'left_hip_roll_link', 'left_hip_yaw_link', 'left_knee_link', 'left_ankle_pitch_link', 'left_ankle_roll_link'],
    ['pelvis', 'right_hip_pitch_link', 'right_hip_roll_link', 'right_hip_yaw_link', 'right_knee_link', 'right_ankle_pitch_link', 'right_ankle_roll_link'],
    [
        'torso_link',
        'left_shoulder_pitch_link',
        'left_shoulder_roll_link',
        'left_shoulder_yaw_link',
        'left_elbow_link',
        'left_wrist_roll_link',
        'left_wrist_pitch_link',
        'left_wrist_yaw_link',
    ],
    [
        'torso_link',
        'right_shoulder_pitch_link',
        'right_shoulder_roll_link',
        'right_shoulder_yaw_link',
        'right_elbow_link',
        'right_wrist_roll_link',
        'right_wrist_pitch_link',
        'right_wrist_yaw_link',
    ],
    ['pelvis', 'waist_yaw_link', 'waist_roll_link', 'torso_link'],
]


class G1:
    def __init__(s, W, H, fv, ss=1):
        s.W, s.H, s.fv = W, H, fv
        s.R = Robot('unitree_g1/g1.xml', w=W, h=H, ss=ss, key=0, fovy=fv, amb=0.6)
        m = s.R.m
        q = s.R.d.qpos
        for i in range(m.ngeom):
            if m.geom_type[i] == 7 and 'logo' in (m.mesh(m.geom_dataid[i]).name or ''):
                m.geom_group[i] = 5
                print('no logo')
        for n, v in (
            ('left_shoulder_roll_joint', 0.35),
            ('right_shoulder_roll_joint', -0.35),
            ('left_elbow_joint', 0.6),
            ('right_elbow_joint', 1.1),
            ('left_shoulder_pitch_joint', 0.1),
            ('right_shoulder_pitch_joint', -0.35),
            ('left_hip_roll_joint', 0.05),
            ('right_hip_roll_joint', -0.05),
        ):
            try:
                q[s.R.jq(n)] = v
            except Exception as e:
                print('no', n)
        mujoco.mj_forward(m, s.R.d)
        s.J = [(m.joint(j).name, s.R.d.xanchor[j].copy()) for j in range(m.njnt) if m.jnt_type[j] == 3]
        b = lambda n: s.R.d.xpos[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, n)].copy()
        s.C = []
        for ch in CHAIN:
            try:
                s.C.append([b(n) for n in ch])
            except Exception:
                print('chain', ch)
        s.T = b('torso_link')

    def xray(s, v, bg, col=(120, 190, 215), gain=1.0):
        R = s.R
        R.view(*v)
        mujoco.mj_forward(R.m, R.d)
        R.r.enable_depth_rendering()
        R.r.update_scene(R.d, R.cam, R.opt)
        z = R.r.render().copy()
        R.r.disable_depth_rendering()
        h, w = z.shape
        f = h / 2 / math.tan(math.radians(s.fv) / 2)
        ok = z < v[1] * 1.8
        z = np.where(ok, z, np.nan)
        yy, xx = np.mgrid[0:h, 0:w]
        P = np.dstack([(xx - w / 2) * z / f, (yy - h / 2) * z / f, z])
        dx = np.zeros_like(P)
        dy = np.zeros_like(P)
        dx[:, 1:-1] = P[:, 2:] - P[:, :-2]
        dy[1:-1] = P[2:] - P[:-2]
        n = np.cross(dx, dy)
        n /= np.linalg.norm(n, axis=2, keepdims=True) + 1e-12
        vd = P / np.linalg.norm(P, axis=2, keepdims=True)
        fr_ = 1 - np.abs((n * vd).sum(2))
        edge = ~ok
        a = np.where(ok, np.nan_to_num(fr_, nan=1.0), 0)
        a = 0.10 * ok + 0.85 * np.clip(a, 0, 1) ** 1.6
        a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 0.8)
        if R.ss > 1:
            a = cv2.resize(a, (s.W, s.H), interpolation=cv2.INTER_AREA)
        g_ = cv2.GaussianBlur(a, (0, 0), 9) * 0.35
        a = np.clip(a * gain + g_, 0, 1)[..., None]
        return bg * (1 - a) + np.array(col, np.float32) * a


def chip(c, x, y, s, col, ang=0, pins=4, hot=1.0):
    k = c.c
    k.save()
    k.translate(x, y)
    [c.circ(0, 0, s * (1.0 + 0.5 * i), fill=col, a=0.10 * hot) for i in (3, 2, 1)]
    for i in range(pins):
        q = -s * 0.62 + 1.24 * s * i / (pins - 1)
        [
            c.line([(q, -s * 1.05), (q, s * 1.05)], mix(col, (1, 1, 1), 0.4), s * 0.12),
            c.line([(-s * 1.05, q), (s * 1.05, q)], mix(col, (1, 1, 1), 0.4), s * 0.12),
        ]
    c.rrect(-s * 0.8, -s * 0.8, 1.6 * s, 1.6 * s, s * 0.2, fill=mix(col, (1, 1, 1), 0.12 * hot))
    c.rrect(-s * 0.42, -s * 0.42, 0.84 * s, 0.84 * s, s * 0.12, fill=mix(col, (0, 0, 0), 0.45))
    k.restore()


def deco(c, g, P, t, sc=1.0, big=1.0):
    """bus lines with running packets, one small chip in each joint, computer in the chest, chip in the head"""
    for ci, ch in enumerate(g.C):
        q = [P(p) for p in ch]
        q[0] = P(g.T + np.array([0, 0, 0.10])) if ci in (2, 3) else q[0]
        c.line(q, (0.55, 0.78, 0.88), 2.4 * sc, 0.55)
        L = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(q), axis=0).T))]
        for j in range(3):
            u = ((t + j / 3 + ci * 0.13) % 1) * L[-1]
            u = L[-1] - u if j == 1 else u
            x = np.interp(u, L, [p[0] for p in q])
            y = np.interp(u, L, [p[1] for p in q])
            c.circ(x, y, 4.6 * sc, fill=(1, 0.95, 0.8))
            c.circ(x, y, 9 * sc, fill=(1, 0.95, 0.8), a=0.25)
    for i, (n, p) in enumerate(g.J):
        x, y = P(p)
        chip(c, x, y, 10.5 * sc, ACT, pins=3, hot=0.6 + 0.4 * s_(2 * pi * (6 * t + i * 0.37)))
    a = P(g.T + np.array([0, 0, 0.02]))
    b = P(g.T + np.array([0, 0, 0.20]))
    h = P(g.T + np.array([0.03, 0, 0.43]))
    c.line([a, h], (0.55, 0.78, 0.88), 3 * sc, 0.6)
    chip(c, *P(g.T + np.array([0, 0, 0.13])), 30 * sc * big, THINK, pins=6, hot=0.7 + 0.3 * s_(2 * pi * t))
    chip(c, *h, 17 * sc, SENSE, pins=4, hot=0.7 + 0.3 * s_(2 * pi * 3 * t))


# FIGURE D4_part1_title_picture.jpg
#        D4, part 1, slide 1 "Which computer runs which loop?" | Title picture
#        only this one: python3 D4/D4_part1_title_picture_and_opener_animations.py hero
if do('hero'):
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([15, 23, 31.0])
    c1 = np.array([36, 52, 66.0])
    dd = np.clip(1 - np.hypot((xx - 1390) / 1000, (yy - 560) / 760), 0, 1)[..., None]
    bg = c0 + (c1 - c0) * dd
    g = G1(1300, H, 24)
    print(len(g.J), 'joints')
    v = ([0, 0, 0.86], 2.75, 158, -4)
    im = g.xray(v, np.zeros((H, 1300, 3), np.float32), gain=1.0)
    P0 = Cam(*v, 24, 1300, H)
    full = bg.copy()
    full[:, 700:] = np.clip(full[:, 700:] + im * 0.95, 0, 255)
    c = from_arr(full.astype(np.uint8))
    P = lambda p: (lambda q: (q[0] + 700, q[1]))(P0(p))
    deco(c, g, P, 0.21, 1.45)
    out = c.arr()
    cv2.imwrite(AS + 'D4_part1_title_picture.jpg', out[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/D4/h1.jpg', cv2.resize(out[..., ::-1], (1200, 675)))

# FIGURE D4_part1_topic1_opener.gif
#        D4, part 1, slide 5 "Many brains in one body" | topic D4.1 Computers on a robot
#        only this one: python3 D4/D4_part1_title_picture_and_opener_animations.py o1
if do('o1'):
    g = G1(S, S, 28, 1)
    N = 44
    fr = []
    bg = np.zeros((S, S, 3), np.float32) + np.array(DKB)
    for k in range(N):
        t = k / N
        v = ([0, 0, 0.98], 1.62, 158 + 22 * s_(2 * pi * t), -6)
        im = g.xray(v, bg)
        P = Cam(*v, 28, S, S)
        c = from_arr(np.clip(im, 0, 255).astype(np.uint8))
        deco(c, g, P, t, 1.25)
        a = c.arr().astype(np.float32)
        e = np.clip(np.minimum(np.arange(S), np.arange(S)[::-1]) / 60.0, 0, 1)[:, None, None]
        fr.append((a * e + np.array(DKB) * (1 - e)).astype(np.uint8))
    write_gif(fr, GIF + 'D4_part1_topic1_opener.gif', 11, 96, dither='none')  # December 2026: 44 instead of 64 pictures, 96 colours, below 4 MB

# FIGURE D4_part1_slide14_topic2_opener.gif
#        D4, part 1, slide 14 "Making a model fit" | topic D4.2 Making a model fit
#        only this one: python3 D4/D4_part1_title_picture_and_opener_animations.py o2
if do('o2'):
    r = np.random.default_rng(3)
    L = [5, 8, 8, 8, 3]
    N = 120
    fr = []
    E = []
    XY = [[(110 + 135 * l, 380 + (i - (n - 1) / 2) * (74 if n > 5 else 92)) for i in range(n)] for l, n in enumerate(L)]
    for l in range(4):
        for i in range(L[l]):
            for j in range(L[l + 1]):
                E.append((l, i, j, r.normal(), r.random()))
    ab = sorted(abs(e[3]) for e in E)
    cut = ab[int(0.72 * len(ab))]
    for k in range(N):
        t = k
        c = Cv(S, S, DK)
        pr = ease((t - 18) / 22)
        qz = ease((t - 46) / 12)
        sh = ease((t - 66) / 20)
        back = ease((t - 106) / 12)
        pr *= 1 - back
        qz *= 1 - back
        sh *= 1 - back
        z = 1 - 0.62 * sh
        T = lambda p: (380 + (p[0] - 380) * z, 380 + (p[1] - 380) * z)
        if sh > 0:
            chip(c, 380, 380, 270 * (1.25 - 0.25 * sh), mix(DK, THINK, sh), pins=9, hot=0)
            c.rrect(380 - 190, 380 - 190, 380, 380, 26, fill=mix(DK, (0.12, 0.17, 0.22), sh))
        for l, i, j, w, u in E:
            a = 1.0
            if abs(w) < cut:
                a = max(0, 1 - pr * 1.6 - (0.0 if pr == 0 else u * 0.3))
            if a <= 0:
                continue
            v = min(1, abs(w) / 1.6)
            v = v * (1 - qz) + qz
            col = mix(MUT, ACT if w > 0 else SENSE, 0.25 + 0.75 * v)
            c.line([T(XY[l][i]), T(XY[l + 1][j])], mix(col, (1, 1, 1), 0.15), (1.2 + 3.2 * v) * (0.6 + 0.4 * z), a * 0.9)
        for l, n in enumerate(L):
            [c.circ(*T(p), 15 * (0.45 + 0.55 * z), fill=DW) for p in XY[l]]
        fr.append(c.arr())
    fr = fr[88:] + fr[:88]
    write_gif(fr, GIF + 'D4_part1_slide14_topic2_opener.gif', 15, 96, dither='none')

# FIGURE D4_part1_slide27_topic4_opener.gif
#        D4, part 1, slide 27 "Too late is wrong" | topic D4.4 Real-time behaviour
#        only this one: python3 D4/D4_part1_title_picture_and_opener_animations.py o3
if do('o3'):
    N = 96
    fr = []
    B = 12
    late = 5
    for k in range(N):
        c = Cv(S, S, DK)
        ph = k / N * (N / B / 2) * 2 * pi
        th = 0.52 * s_(ph)
        o = (380, 560)
        poly(c, [(230, 590), (530, 590), (455, 120), (305, 120)], (0.18, 0.25, 0.32))
        c.line([(230, 590), (530, 590), (455, 120), (305, 120)], MUT, 6, close=True)
        e = (o[0] + 430 * s_(th), o[1] - 430 * c_(th))
        c.line([o, e], DW, 9)
        q = (o[0] + 270 * s_(th), o[1] - 270 * c_(th))
        c.rrect(q[0] - 30, q[1] - 22, 60, 44, 8, fill=ACT)
        c.circ(*o, 15, fill=DW)
        for b in range(-1, 14):
            xx = 90 + (b * B - (k % N)) * 7.0 + 0
            bb = b % 8
            x = xx + (24 if bb == late else 0)
            for off in (0,):
                if 30 < xx < 735:
                    c.line([(xx, 640), (xx, 700)], MUT, 4)
                if 30 < x < 735:
                    glow(c, x, 670, 11 if bb != late else 15, (0.25, 0.72, 0.72) if bb != late else ACT, 2)
        c.line([(30, 670), (730, 670)], MUT, 3, 0.7)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part1_slide27_topic4_opener.gif', 18, 64, dither='none')
