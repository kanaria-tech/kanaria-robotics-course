import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3', ROOT + '/A1', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from room import *
from A2_part1_animations_3d import urspec
import json

do = do_(sys.argv[1:])
import os

JP = ROOT + '/A3/A3_part1_chart_data.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}

# FIGURE A3_part1_slide35_topic7_ft.png
#        A3, part 1, "Six numbers at the wrist" | topic A3.7 Touch and beyond
#        only this one: python3 A3/A3_part1_pictures_and_chart_data.py ft
if do('ft'):
    sp = urspec()
    w3 = [b for b in sp.bodies if b.name == 'wrist_3_link'][0]
    f = w3.add_frame(pos=(0, 0.1, 0), quat=quat(rx(-pi / 2)))
    L = [
        g(w3, CY, [0.044, 0.017, 0], (0, 0, 0.017), (0.043, 0.541, 0.561, 1)),
        g(w3, CY, [0.020, 0.028, 0], (0, 0, 0.060), (0.13, 0.19, 0.24, 1)),
        g(w3, BX, [0.014, 0.024, 0.014], (0, 0, 0.10), (0.55, 0.6, 0.65, 1)),
        g(w3, CY, [0.010, 0.105, 0], (0.075, 0, 0.118), (0.75, 0.45, 0.22, 1), quat(ry(pi / 2))),
        g(w3, BX, [0.017, 0.017, 0.046], (0.19, 0, 0.118), (0.33, 0.37, 0.42, 1)),
    ]
    for e in L:
        e.set_frame(f)
    R = Robot(spec=sp, w=1300, h=1000, ss=2, fovy=28, amb=0.5)
    R.d.qpos[:6] = np.radians([200, -100, 95, -85, -90, 10])
    mujoco.mj_forward(R.m, R.d)
    b = mujoco.mj_name2id(R.m, mujoco.mjtObj.mjOBJ_BODY, 'wrist_3_link')
    p = R.d.xpos[b]
    print(p)
    R.view(p + np.array([0.0, 0, -0.12]), 1.25, float(sys.argv[2]) if len(sys.argv) > 2 else 215, -10)
    im = trim(R.frame())
    save(im, AS + 'A3_part1_slide35_topic7_ft.png')
    print(im.shape)
    R.r.close()

# FIGURE A3_part1_slide06_topic1_own_ur.png
#        A3, part 1, "The hidden senses of two robots" | topic A3.1 Sensing the robot itself
# FIGURE A3_part1_slide06_topic1_own_tb.png
#        A3, part 1, "The hidden senses of two robots" | topic A3.1 Sensing the robot itself
#        only this one: python3 A3/A3_part1_pictures_and_chart_data.py own
if do('own'):
    R = Robot(spec=urspec(), w=1000, h=1200, ss=2, fovy=28, amb=0.5)
    R.d.qpos[:6] = np.radians([200, -105, 95, -80, -90, 0])
    v = ([0.10, 0.0, 0.42], 2.4, 120, -12)
    R.view(*v)
    P = Cam(*v, 28, 1000, 1200)
    mujoco.mj_forward(R.m, R.d)
    im = R.frame()
    ys, xs = np.where(im[..., 3] > 4)
    x0, y0 = xs.min() - 6, ys.min() - 6
    im = trim(im)
    save(im, AS + 'A3_part1_slide06_topic1_own_ur.png')
    J['own'] = {
        'size': im.shape[:2],
        'pts': [[round(float((P(R.d.xanchor[i])[0] - x0) / im.shape[1]), 3), round(float((P(R.d.xanchor[i])[1] - y0) / im.shape[0]), 3)] for i in range(6)],
    }
    print(J)
    R.r.close()
    sys.path.insert(0, (ROOT + '/A1'))
    import A1_turtlebot_model as tb3

    R = Robot(spec=tb3.spec(), w=1000, h=1000, ss=2, fovy=28, amb=0.5)
    R.view([0, 0, 0.09], 0.62, 140, -18)
    im = trim(R.frame())
    save(im, AS + 'A3_part1_slide06_topic1_own_tb.png')
    print(im.shape)
if do('ch'):
    r = np.random.default_rng(4)
    fs = 100
    T = 60
    t = np.arange(0, T, 1 / fs)
    true = 12 * np.sin(2 * pi * t / 9) * np.minimum(1, t / 3)
    rate = np.gradient(true, 1 / fs)
    gy = rate + 1.0 + r.normal(size=len(t)) * 0.014 * np.sqrt(fs / 2)
    ga = np.cumsum(gy) / fs
    mv = cv2.GaussianBlur(r.normal(size=(1, len(t))), (0, 0), 12)[0]
    mv /= mv.std()
    ac = true + mv * 4.5 + r.normal(size=len(t)) * 1.0
    est = np.zeros_like(t)
    a = 0.98
    b = 0.99
    e = 0.0
    for i in range(len(t)):
        e = b * (e + gy[i] / fs) + (1 - b) * ac[i]
        est[i] = e
    J['imu'] = {}
    k = np.arange(0, len(t), 20)
    J['imu'] = dict(t=t[k].round(2).tolist(), true=true[k].round(2).tolist(), gyro=ga[k].round(2).tolist())
    k2 = np.arange(0, 2000, 10)
    J['imu2'] = dict(t=t[k2].round(2).tolist(), true=true[k2].round(2).tolist(), acc=ac[k2].round(2).tolist(), est=est[k2].round(2).tolist())
    print(
        'gyro end error',
        ga[-1] - true[-1],
        'acc rms',
        np.sqrt(np.mean((ac - true) ** 2)),
        'fused rms',
        np.sqrt(np.mean((est - true) ** 2)),
        'both over 60 s; in the first 20 s, as in the chart:',
        np.sqrt(np.mean((ac - true)[:2000] ** 2)),
        np.sqrt(np.mean((est - true)[:2000] ** 2)),
        'steady bias expected',
        b / (1 - b) / fs * 1.0,
    )
    z = np.arange(0.5, 10.01, 0.25)
    J['stereo'] = dict(z=z.round(2).tolist(), e=(z**2 * 0.25 / (700 * 0.12) * 100).round(2).tolist(), l=[2] * len(z))
    print('stereo err cm at 2,5,10', [round(q * q * 0.25 / 84 * 100, 1) for q in (2, 5, 10)])
json.dump(J, open(JP, 'w'), default=float)

# FIGURE A3_part1_slide08_topic1_discs.png
#        A3, part 1, "After switching on, some encoders have forgotten the angle" | topic A3.1 Sensing the robot itself
#        only this one: python3 A3/A3_part1_pictures_and_chart_data.py disc
if do('disc'):
    c = Cv(1180, 520)
    c.rrect(1, 1, 580, 518, 18, fill=LT)
    c.rrect(601, 1, 578, 518, 18, fill=LT)
    k = c.c

    def seg(o, r0, r1, a0, a1, col):
        k.new_sub_path()
        k.arc(o[0], o[1], r1, -a1, -a0)
        k.arc_negative(o[0], o[1], r0, -a0, -a1)
        k.close_path()
        c.col(col)
        k.fill()

    o = (290, 290)
    R = 175
    c.circ(*o, R, fill=INK)
    n = 24
    for i in range(n):
        a = 2 * pi * i / n
        seg(o, R * 0.68, R * 0.93, a - pi / n / 2, a + pi / n / 2, WHITE)
    c.circ(*o, 28, fill=LT)
    c.text(24, 46, 'Incremental', 36, INK, True)
    c.text(24, 84, 'one ring of slots: count them', 29, GRY)
    c.arrow(520, 290, 480, 290, ACT, 6, 18)
    o = (890, 290)
    c.circ(*o, R, fill=INK)
    for i in range(16):
        gr = i ^ (i >> 1)
        a0 = 2 * pi * i / 16
        a1 = 2 * pi * (i + 1) / 16
        for b in range(4):
            r1 = R * (0.38 + 0.15 * (b + 1) - 0.015)
            r0 = R * (0.38 + 0.15 * b + 0.015)
            if (gr >> b if 0 else gr >> (3 - b)) & 1:
                seg(o, r0, r1, a0 - 0.002, a1 + 0.002, WHITE)
    c.circ(*o, 28, fill=LT)
    c.text(624, 46, 'Absolute', 36, INK, True)
    c.text(624, 84, 'four rings: 16 different patterns', 29, GRY)
    c.line([(o[0] + R * 0.22 * c_(0.2), o[1] - R * 0.22 * s_(0.2)), (o[0] + R * 1.14 * c_(0.2), o[1] - R * 1.14 * s_(0.2))], ACT, 5)
    a = c.arr()
    cv2.imwrite(AS + 'A3_part1_slide08_topic1_discs.png', a[..., ::-1])

# FIGURE A3_part1_slide19_topic2_pix.png
#        A3, part 1, "A camera sends numbers, and no names" | topic A3.2 Sensing the world
#        only this one: python3 A3/A3_part1_pictures_and_chart_data.py pix
if do('pix'):
    im = cv2.imread(AS + 'A3_part1_slide20_topic2_cups_cam.jpg')[..., ::-1]
    h, w = im.shape[:2]
    g_ = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY)
    s = 5
    x0, y0 = 512, 196
    nx, ny = 9, 7
    W, H = 1240, 600
    c = Cv(W, H)
    a = c.arr()
    b = cv2.resize(im, (560, round(560 * h / w)))
    y1 = 130
    a[y1 : y1 + b.shape[0], :560] = b
    c = from_arr(a)
    f = 560 / w
    sm = cv2.resize(im, (w // s, h // s), interpolation=cv2.INTER_AREA)
    gs = cv2.cvtColor(sm, cv2.COLOR_RGB2GRAY)
    X0, Y0 = x0 // s, y0 // s
    q = 66
    c.rrect(X0 * s * f, y1 + Y0 * s * f, nx * s * f, ny * s * f, 2, stroke=ACT, lw=5)
    ox, oy = 640, 70
    for j in range(ny):
        for i in range(nx):
            col = tuple(sm[Y0 + j, X0 + i] / 255.0)
            v = int(gs[Y0 + j, X0 + i])
            c.rrect(ox + i * q, oy + j * q, q - 2, q - 2, 2, fill=col)
            c.text(ox + i * q + q / 2 - 1, oy + j * q + 42, str(v), 25, WHITE if v < 135 else INK, False, 'c')
    c.line([((X0 + nx) * s * f, y1 + Y0 * s * f), (ox, oy)], ACT, 3, 0.8)
    c.line([((X0 + nx) * s * f, y1 + (Y0 + ny) * s * f), (ox, oy + ny * q)], ACT, 3, 0.8)
    c.text(ox, oy + ny * q + 44, 'the same place, as the computer gets it', 30, GRY)
    a = c.arr()
    cv2.imwrite(AS + 'A3_part1_slide19_topic2_pix.png', a[..., ::-1])
