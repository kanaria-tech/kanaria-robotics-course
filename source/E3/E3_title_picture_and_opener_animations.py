import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from E3_helper_robot_model import *

do = do_(sys.argv[1:])
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
V_ = (0.60, 0.55, 0.92)
Y_ = (0.95, 0.72, 0.25)
GN = (0.40, 0.76, 0.50)


def floor(c, P, x0, x1, y0, y1, st=0.5, al=0.22):
    for x in np.arange(x0, x1 + 0.01, st):
        c.line([P((x, y0, 0)), P((x, y1, 0))], (0.55, 0.63, 0.70), 1.6, al)
    for y in np.arange(y0, y1 + 0.01, st):
        c.line([P((x0, y, 0)), P((x1, y, 0))], (0.55, 0.63, 0.70), 1.6, al)


def zone(c, P, x, y, rs, cols, al=(0.20, 0.26, 0.34)):
    for r, cl, a in zip(rs, cols, al):
        p = ring(P, x, y, r)
        poly(c, p, cl, a)
        c.line(p + [p[0]], cl, 4, 0.9)


def scene(sp):
    person(sp, 'p')
    person(sp, 'q', (0.36, 0.32, 0.72, 1))
    tray(sp)


# FIGURE E3_title_picture.jpg
#        E3, slide 1 "What if it goes wrong?" | Title picture
#        only this one: python3 E3/E3_title_picture_and_opener_animations.py hero
if do('hero'):
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([15, 23, 31.0])
    c1 = np.array([38, 54, 67.0])
    dd = np.clip(1 - np.hypot((xx - 1450) / 1100, (yy - 640) / 760), 0, 1)[..., None]
    bg = np.clip(c0 + (c1 - c0) * dd, 0, 255).astype(np.uint8)
    c = from_arr(bg)
    R = helper(W, H, ss=2, fovy=26, extra=scene)
    v = ([0.35, -1.05, 0.62], 6.3, 200, -17)
    P = Cam(*v, 26, W, H)
    hold(R)
    setb(R, 'p', (-0.15, 0.98, 0))
    setb(R, 'q', (-2.3, -0.75, 0))
    R.view(*v)
    for x in np.arange(-4, 6.1, 0.5):
        c.line([P((x, -1.6, 0)), P((x, 3.5, 0))], (0.55, 0.63, 0.70), 1.6, 0.10)
    zone(c, P, 0, 0, (1.75, 1.2, 0.7), (T_, Y_, O_), (0.14, 0.20, 0.30))
    im = over(R.frame(), c.arr())
    cv2.imwrite(AS + 'E3_title_picture.jpg', im[..., ::-1], [1, 92])
    R.r.close()

# FIGURE E3_slide03_opening_helper.png
#        E3, slide 3 "One robot, five questions" | Opening ; E3, slide 30 "Several laws look at the same robot" | topic E3.4 Regulation
#        only this one: python3 E3/E3_title_picture_and_opener_animations.py port
if do('port'):
    R = helper(900, 1000, ss=2, fovy=26, extra=scene)
    hold(R)
    R.view([0.12, 0, 0.62], 3.4, 205, -12)
    save(trim(R.frame()), AS + 'E3_slide03_opening_helper.png')
    R.r.close()

# FIGURE E3_slide04_topic1_opener.gif
#        E3, slide 4 "How dangerous is it?" | topic E3.1 Risk and standards
#        only this one: python3 E3/E3_title_picture_and_opener_animations.py o1
if do('o1'):
    S = 760
    N = 64
    R = helper(S, S, ss=2, fovy=30, extra=scene)
    v = ([0.35, 0.1, 0.45], 6.6, 205, -27)
    P = Cam(*v, 30, S, S)
    R.view(*v)
    fr = []
    # robot drives to and fro on a line; the zone follows the speed; the person crosses
    X = 1.15
    for k in range(N):
        u = 2 * pi * k / N
        x = -X * c_(u) * 0.8
        vv = abs(s_(u))
        d = 1 if s_(u) >= 0 else -1
        base(R, x, 0, 0)
        mujoco.mj_forward(R.m, R.d)
        hold(R)
        w = k / N
        py = 1.9 if w < 0.5 else 1.9
        setb(R, 'p', (x + 0.55 + 1.55 * vv + 0.35, 0.9 * c_(u) * 0 + 0.0 + 1.05 * (1 if 0 else 1), 0))
        setb(R, 'q', (-1.6, 0.92, 0))
        setb(R, 'p', (0.3, -1.38, 0))
        c = Cv(S, S, DK)
        floor(c, P, -3, 3.5, -2.5, 2.5)
        zone(c, P, x + 0.35 * vv * d, 0, (0.62 + 0.75 * vv, 0.45 + 0.42 * vv), (Y_, O_), (0.20, 0.34))
        fr.append(over(R.frame(), c.arr()))
    j = N // 4
    write_gif(fr[j:] + fr[:j], GIF + 'E3_slide04_topic1_opener.gif', 14, 128)
    R.r.close()

# FIGURE E3_slide29_topic4_opener.gif
#        E3, slide 29 "Is it allowed?" | topic E3.4 Regulation
#        only this one: python3 E3/E3_title_picture_and_opener_animations.py o4
if do('o4'):
    S = 760
    N = 60
    R = helper(S, S, ss=2, fovy=30, extra=scene)
    v = ([0, 0, 0.75], 7.2, 228, -13)
    P = Cam(*v, 30, S, S)
    R.view(*v)
    fr = []
    L = 1.5
    base(R, 0, 0, 0)
    mujoco.mj_forward(R.m, R.d)
    hold(R)
    rob = R.frame()
    R.r.close()

    def seg(c, q, cl, al):
        for w, z in ((26, 0.12), (15, 0.2), (7, 1)):
            c.line(q, cl, w, al * z)

    A_, B_ = 0.95, 1.75

    def parts(x):
        return [
            (0.67 * x - 0.74 * A_, [P((x, -A_, 0)), P((x, -A_, B_))]),
            (0.67 * x, [P((x, -A_, B_)), P((x, A_, B_))]),
            (0.67 * x + 0.74 * A_, [P((x, A_, B_)), P((x, A_, 0))]),
        ]

    for k in range(N):
        c = Cv(S, S, DK)
        sh = k / N * L
        for x in np.arange(-3.5, 4.6, 0.5):
            c.line([P((x - sh % 0.5, -1.4, 0)), P((x - sh % 0.5, 1.4, 0))], (0.55, 0.63, 0.70), 1.6, 0.25)
        for y in (-1.4, 1.4):
            c.line([P((-3.5, y, 0)), P((4.5, y, 0))], (0.55, 0.63, 0.70), 2, 0.4)
        L_ = []
        for i in range(-2, 4):
            x = L * i - sh + 0.35
            al = max(0, min(1, (4.4 - x) / 1.2, (x + 3.0) / 1.0))
            L_ += [(d, q, GN if x < 0.1 else Y_, al) for d, q in parts(x)]
        L_.sort(key=lambda r: r[0])
        for d, q, cl, al in L_:
            if d < 0:
                seg(c, q, cl, al)
        c = from_arr(over(rob, c.arr()))
        for d, q, cl, al in L_:
            if d >= 0:
                seg(c, q, cl, al)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E3_slide29_topic4_opener.gif', 14, 128)

# FIGURE E3_slide36_topic6_opener.gif
#        E3, slide 36 "Who watches the neural network?" | topic E3.6 Guarding learned robots
#        only this one: python3 E3/E3_title_picture_and_opener_animations.py o6
if do('o6'):
    S = 760
    N = 72
    sp = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda.xml')
    sp.compiler.fusestatic = False
    b = sp.worldbody.add_body(name='gh', pos=(9, 9, 9))
    g(b, SP, [0.035, 0, 0], (0, 0, 0), (0.60, 0.55, 0.92, 1))
    R = Robot(spec=sp, w=S, h=S, ss=2, fovy=30)
    v = ([0.22, 0, 0.42], 2.7, 215, -14)
    P = Cam(*v, 30, S, S)
    R.view(*v)
    lo, hi = np.array([0.25, -0.32, 0.18]), np.array([0.62, 0.32, 0.72])
    hb = R.m.body('hand').id
    q = np.array([0, -0.5, 0, -2.2, 0, 1.8, 0.8])
    R.d.qpos[:7] = q
    fr = []
    tr = []
    vt = []
    c3 = lambda t: np.array([0.44 + 0.30 * s_(2 * t + 0.4), 0.52 * s_(t), 0.45 + 0.38 * s_(3 * t + 1.0)])
    for k in range(-24, N):
        w = c3(2 * pi * k / N)
        tg = np.clip(w, lo, hi)
        for _ in range(12):
            mujoco.mj_forward(R.m, R.d)
            p = R.d.xpos[hb] + R.d.xmat[hb].reshape(3, 3)[:, 2] * 0.10
            Jp = np.zeros((3, R.m.nv))
            mujoco.mj_jac(R.m, R.d, Jp, None, p, hb)
            Jq = Jp[:, :7]
            e = tg - p
            dq = Jq.T @ np.linalg.solve(Jq @ Jq.T + 0.003 * np.eye(3), e) + 0.05 * (np.array([0, -0.5, 0, -2.2, 0, 1.8, 0.8]) - R.d.qpos[:7])
            R.d.qpos[:7] += np.clip(dq, -0.15, 0.15)
        if k < 0:
            continue
        setb(R, 'gh', w)
        c = Cv(S, S, DK)
        C8 = [np.array([(lo, hi)[i][0], (lo, hi)[j][1], (lo, hi)[m][2]]) for i in (0, 1) for j in (0, 1) for m in (0, 1)]
        E = [(a, b_) for a in range(8) for b_ in range(a) if bin(a ^ b_).count('1') == 1]
        poly(c, [P(C8[i]) for i in (0, 2, 6, 4)], T_, 0.16)
        im = over(R.frame(), c.arr())
        c = from_arr(im)
        for a, b_ in E:
            c.line([P(C8[a]), P(C8[b_])], T_, 9, 0.18)
            c.line([P(C8[a]), P(C8[b_])], T_, 3.5, 0.95)
        out = np.linalg.norm(w - tg) > 0.01
        c.line([P(w), P(p)], V_, 4, 0.9) if out else 0
        q2 = P(w)
        c.circ(*q2, 24, fill=V_, a=0.25)
        c.circ(*q2, 13, fill=V_)
        c.circ(*P(p), 11, fill=O_)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E3_slide36_topic6_opener.gif', 14, 128)
    R.r.close()
