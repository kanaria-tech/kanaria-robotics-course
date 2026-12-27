"""Title picture and the animations of the topic openers of lecture B3.
    .venv/bin/python B3/B3_hand_and_key.py title | touch | push | turn | drawer | search | again      without a name: all
On a Mac set DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib (see docs/HOWTO.md).
Model of the hand: Shadow Hand from MuJoCo Menagerie (see the credits of the deck). Everything else is drawn here."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2', ROOT + '/B3']
_names = sys.argv[1:]
import start
sys.argv = [sys.argv[0], '-']
from B2_part2_animations_3d import *
from scipy.optimize import minimize
from B3_model import push as push_model, three_feet

do = lambda n: not _names or n in _names
BRASS = (0.93, 0.72, 0.28, 1)
WOOD = (0.74, 0.60, 0.42, 1)
STEEL = (0.80, 0.84, 0.87, 1)
TEAL = (0.05, 0.60, 0.62, 1)
W, H = 2000, 1125
TIPS = ('rh_thdistal', 'rh_ffdistal')
ease = lambda u: (1 - math.cos(math.pi * min(1, max(0, u)))) / 2


def closed_hand():
    """joint angles for which thumb and first finger hold something flat; place, and direction from thumb to finger"""
    m = hand('right', np.eye(3), dark=True).compile()
    d = mujoco.MjData(m)
    q0 = HQ(m, FFJ3=0.95, FFJ2=0.75, FFJ1=0.35, MFJ3=1.15, MFJ2=1.1, MFJ1=0.6, RFJ3=1.3, RFJ2=1.25, RFJ1=0.7, LFJ3=1.4, LFJ2=1.3, LFJ1=0.7, THJ5=0.35, THJ4=1.15, THJ2=0.25, THJ1=0.45)
    free = [m.joint('rh_' + n).qposadr[0] for n in ('FFJ3', 'FFJ2', 'THJ5', 'THJ4', 'THJ2', 'THJ1')]

    def pads(x):
        d.qpos[:] = q0
        d.qpos[free] = x
        mujoco.mj_kinematics(m, d)
        return [d.xpos[m.body(n).id] + d.xmat[m.body(n).id].reshape(3, 3) @ [0, 0, z] for n, z in zip(TIPS, (0.024, 0.018))]

    def cost(x):
        a, b = pads(x)
        return 1e4 * (np.linalg.norm(a - b) - 0.0215) ** 2 + 0.02 * ((x - q0[free]) ** 2).sum()

    x = minimize(cost, q0[free], method='Nelder-Mead', options=dict(maxiter=4000)).x
    a, b = pads(x)
    return d.qpos.copy(), (a + b) / 2, (b - a) / np.linalg.norm(b - a)


Q, MID, ACROSS = closed_hand()
SHAFT = np.array([0.35, 0.0, 1.0])
SHAFT -= ACROSS * (SHAFT @ ACROSS)
SHAFT /= np.linalg.norm(SHAFT)
FRAME = np.column_stack([SHAFT, np.cross(ACROSS, SHAFT), ACROSS])   # x along the key, z across its flat side
TIP = 0.058                                                        # from the pads to the tip of the key


def scene(gap, lock=True, w=800, h=800, fovy=26):
    """hand with key, and a lock whose slot begins 'gap' metres in front of the tip of the key"""
    sp = hand('right', np.eye(3), dark=True)
    k = sp.worldbody.add_body(name='key', pos=tuple(MID), quat=quat(FRAME))
    mesh(sp, 'bow', trimesh.creation.annulus(r_min=0.0045, r_max=0.0135, height=0.0024, sections=80))
    g(k, pos=(-0.006, 0, 0), rgba=BRASS, meshname='bow')
    g(k, BX, [0.026, 0.0036, 0.0012], (0.032, 0, 0), BRASS)
    for i, t in enumerate((0.0026, 0.0012, 0.0030, 0.0018, 0.0026)):
        g(k, BX, [0.0021, t, 0.0012], (0.034 + i * 0.0048, -0.0034 - t, 0), BRASS)
    if lock:
        b = sp.worldbody.add_body(name='lock', pos=tuple(MID + SHAFT * (TIP + gap)), quat=quat(FRAME))
        g(b, BX, [0.002, 0.036, 0.024], (0.0144, 0, 0), (0.62, 0.68, 0.73, 1))
        g(b, CY, [0.0135, 0.006, 0], (0.0064, 0, 0), BRASS, quat(ry(pi / 2)))
        g(b, BX, [0.0006, 0.0062, 0.0014], (0.0, -0.0012, 0), (0.05, 0.07, 0.09, 1))
    R = Robot(spec=sp, w=w, h=h, ss=2, fovy=fovy, amb=0.42)
    R.d.qpos[:24] = Q[:24]
    return R


def place(R, shift=(0, 0, 0), twist=0.0, open_=0.0):
    """moves hand and key together; twist: the key turns between the pads; open_: the fingers open"""
    m, s = R.m, np.array(shift, float)
    m.body_pos[m.body('rh_forearm').id] = s
    k = m.body('key').id
    m.body_pos[k] = MID + s
    m.body_quat[k] = quat(FRAME @ Rot.from_rotvec([0, 0, twist]).as_matrix())
    R.d.qpos[:24] = Q[:24]
    for n, a in (('THJ4', -0.5), ('THJ2', -0.3), ('FFJ3', -0.35), ('FFJ2', -0.3)):
        R.d.qpos[m.joint('rh_' + n).qposadr[0]] += a * open_


def film(name, n, frame, fps=14, hold=10, colors=160):
    fr = [frame(i) for i in range(n)]
    write_gif(fr, GIF + name, fps, colors, hold_last=hold)
    cv2.imwrite('/tmp/robotics/B3/pv_' + name[:-4] + '.jpg', np.hstack([cv2.resize(fr[int(i * (n - 1) / 3)], (400, 400)) for i in range(4)])[..., ::-1])


VIEW = (tuple(MID + SHAFT * 0.030 + np.array([0, 0, -0.016])), 0.30, 240, -10)

# FIGURE B3_title_picture.jpg
if do('title'):
    R = scene(0.030, w=1200, h=H)
    place(R)
    R.view(tuple(MID + SHAFT * 0.020 + np.array([0, 0, -0.022])), 0.44, 240, -10)
    f = R.frame().astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    bg = np.array([17, 26, 35.0]) + np.array([35, 44, 50.0]) * np.clip(1 - np.hypot((xx - 1430) / 1150, (yy - 560) / 760), 0, 1)[..., None]
    a = f[..., 3:] / 255
    book = bg.copy()                                               # for the book: 200 pixels farther to the right, more room for the title
    book[:, 1000:] = book[:, 1000:] * (1 - a[:, :1000]) + f[:, :1000, :3] * a[:, :1000]
    bg[:, 800:] = bg[:, 800:] * (1 - a) + f[..., :3] * a
    cv2.imwrite(AS + 'B3_title_picture.jpg', np.clip(bg, 0, 255).astype(np.uint8)[..., ::-1], [1, 93])
    cv2.imwrite(os.path.join(os.path.dirname(AS.rstrip('/')), '..', 'book', 'fig', 'B3', 'hero.jpg'), np.clip(book, 0, 255).astype(np.uint8)[..., ::-1], [1, 92])

side = FRAME[:, 1]
# FIGURE B3_topic1_opener.gif: the key comes to the lock and touches beside the slot
if do('touch'):
    R = scene(0.024)
    R.view(*VIEW)

    def fr(i):
        u = ease(i / 24) * 0.0236 if i < 40 else (1 - ease((i - 40) / 16)) * 0.0236
        place(R, SHAFT * u + side * 0.0085)
        c = from_arr(np.ascontiguousarray(over(R.frame(), DKB)))
        if 24 <= i < 40:                                      # the lock pushes back
            cam = Cam(*VIEW, 26, 800, 800)
            t = MID + SHAFT * (u + TIP) + side * 0.0085
            a, b = np.array(cam(t)), np.array(cam(t - SHAFT * 0.02))
            for r in (10 + (i - 24) * 3, ):
                c.circ(*a, r, stroke=(0.95, 0.66, 0.23), w=5, a=max(0, 1 - (i - 24) / 16))
        return c.arr()

    film('B3_topic1_opener.gif', 57, fr, hold=1)

# FIGURE B3_topic3_opener.gif: the key slips and turns between thumb and finger
if do('turn'):
    R = scene(0.0, lock=False)
    R.view(tuple(MID + SHAFT * 0.018 + np.array([0, 0, -0.012])), 0.26, 240, -14)

    def fr(i):
        u = ease(i / 20) if i < 34 else 1 - ease((i - 34) / 14)
        place(R, twist=0.75 * u)
        return over(R.frame(), DKB)

    film('B3_topic3_opener.gif', 49, fr, hold=1)

# FIGURE B3_topic5_opener.gif: the key searches the slot in a small spiral, then goes in
if do('search'):
    R = scene(0.0)
    R.view(tuple(MID + SHAFT * 0.026 + np.array([0, 0, -0.012])), 0.27, 240, -10)
    ns, ni = 34, 14

    def fr(i):
        up = FRAME[:, 2]
        if i < ns:
            a = 4.2 * pi * (1 - i / ns) ** 0.7
            r = 0.0068 * a / (4.2 * pi)
            p = side * r * math.cos(a) + up * r * math.sin(a) - SHAFT * 0.0004
        elif i < ns + ni:
            p = SHAFT * 0.024 * ease((i - ns) / (ni - 6))
        else:
            v = ease((i - ns - ni) / 12)
            p = SHAFT * 0.024 * (1 - v) - SHAFT * 0.0004 * v + side * 0.0068 * math.cos(4.2 * pi) * v
        place(R, p)
        return over(R.frame(), DKB)

    film('B3_topic5_opener.gif', ns + ni + 13, fr, fps=12, hold=1, colors=110)

# FIGURE B3_topic6_opener.gif: letting go, going back, and taking hold again
if do('again'):
    R = scene(-0.012)
    R.view(tuple(MID + SHAFT * 0.022 + np.array([0, 0, -0.018])), 0.32, 240, -10)

    def fr(i):
        o = ease(i / 12) if i < 40 else 1 - ease((i - 40) / 12)
        b = ease((i - 10) / 14) if i < 30 else 1 - ease((i - 30) / 12)
        place(R, open_=o)
        m = R.m
        m.body_pos[m.body('rh_forearm').id] = -SHAFT * 0.03 * b + side * 0.0
        return over(R.frame(), DKB)

    film('B3_topic6_opener.gif', 54, fr, hold=1)

# FIGURE B3_topic2_opener.gif: a finger pushes a block beside its middle (from the pushing model, one random pressure)
if do('push'):
    rng = np.random.default_rng(5)
    q, w = three_feet(rng, np.array([120.0, 80.0]))
    pose_, contact = [(0.0, 0.0, 0.0)], []
    at = np.array([22.0, -40.0])
    p, a = np.zeros(2), 0.0
    rt = lambda t: np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    contact.append(p + rt(a) @ at)
    for _ in range(70):
        u, t, how = push_model(q @ rt(a).T, w, rt(a) @ at, rt(a) @ [0, 1], [0, 1.0], 0.3)
        c0 = p + rt(a) @ at
        a2 = a + t
        p = c0 + np.array(u) - rt(a2) @ at
        a = a2
        f = c0 + np.array([0, 1.0])
        at = rt(a).T @ (f - p)
        at[1] = -40.0
        pose_.append((p[0], p[1], a))
        contact.append(p + rt(a) @ at)
    print('block turned', math.degrees(a), 'degrees after 70 mm')
    sp = mujoco.MjSpec()
    g(sp.worldbody, BX, [0.19, 0.19, 0.005], (0, 0, -0.005), (0.20, 0.28, 0.35, 1))
    b = sp.worldbody.add_body(name='block')
    g(b, BX, [0.06, 0.04, 0.02], (0, 0, 0.02), WOOD)
    for s in (-1, 1):
        g(b, BX, [0.0015, 0.04, 0.0204], (s * 0.0, 0, 0.02), (0.55, 0.42, 0.28, 1))
    f = sp.worldbody.add_body(name='finger')
    g(f, GT.mjGEOM_CAPSULE, [0.008, 0.045, 0], (0, 0, 0.055), TEAL)
    g(f, BX, [0.013, 0.013, 0.03], (0, 0, 0.125), (0.42, 0.49, 0.56, 1))
    R = Robot(spec=sp, w=800, h=800, ss=2, fovy=28, amb=0.42)
    R.view((0, 0.0, 0.02), 0.62, 75, -48)

    def fr(i):
        j = int(round(70 * ease(i / 40))) if i < 48 else int(round(70 * (1 - ease((i - 48) / 14))))
        x, y, a = pose_[j]
        m = R.m
        m.body_pos[m.body('block').id] = [x / 1000, (y - 35) / 1000, 0]
        m.body_quat[m.body('block').id] = quat(np.block([[rt(a), np.zeros((2, 1))], [np.zeros((1, 2)), np.eye(1)]]))
        n = rt(a) @ [0, 1]
        m.body_pos[m.body('finger').id] = [(contact[j][0] - 8 * n[0]) / 1000, (contact[j][1] - 8 * n[1] - 35) / 1000, 0]
        return over(R.frame(), DKB)

    film('B3_topic2_opener.gif', 63, fr, hold=1)

# FIGURE B3_topic4_opener.gif: a drawer that is pulled at one corner turns and sticks, then it is pulled in the middle
if do('drawer'):
    sp = mujoco.MjSpec()
    CAB = (0.33, 0.43, 0.52, 1)
    for s in (-1, 1):
        g(sp.worldbody, BX, [0.012, 0.20, 0.07], (s * 0.226, 0, 0.0), CAB)
    g(sp.worldbody, BX, [0.238, 0.20, 0.008], (0, 0, -0.078), CAB)
    g(sp.worldbody, BX, [0.238, 0.008, 0.07], (0, 0.20, 0.0), CAB)
    b = sp.worldbody.add_body(name='drawer')
    for pos, size in (((0, -0.19, 0), (0.205, 0.010, 0.055)), ((0, 0.18, 0), (0.205, 0.008, 0.045)), ((-0.197, 0, 0), (0.008, 0.185, 0.045)), ((0.197, 0, 0), (0.008, 0.185, 0.045)), ((0, 0, -0.05), (0.20, 0.185, 0.005))):
        g(b, BX, list(size), pos, WOOD)
    for s in (-1, 1):
        g(b, SP, [0.014, 0, 0], (s * 0.15, -0.21, 0.0), BRASS)
    R = Robot(spec=sp, w=800, h=800, ss=2, fovy=30, amb=0.45)
    v = ((0, -0.13, 0), 1.32, 115, -50)
    R.view(*v)
    cam = Cam(*v, 30, 800, 800)

    def fr(i):
        m = R.m
        if i < 26:
            out, turn, hands = 0.10 * ease(i / 14), -0.055 * ease((i - 6) / 10), (1,)
        elif i < 52:
            out, turn, hands = 0.10 + 0.13 * ease((i - 30) / 18), -0.055 * (1 - ease((i - 26) / 5)), (-1, 1)
        else:
            out, turn, hands = 0.23 * (1 - ease((i - 52) / 14)), 0, ()
        k = m.body('drawer').id
        m.body_pos[k] = [0, -out, 0]
        m.body_quat[k] = quat(rz(turn))
        c = from_arr(np.ascontiguousarray(over(R.frame(), DKB)))
        for s in hands:
            p = np.array([0, -out, 0]) + rz(turn) @ [s * 0.15, -0.23, 0]
            c.arrow(*cam(p), *cam(p + [0, -0.11, 0]), ACT, 13, 38)
        return c.arr()

    film('B3_topic4_opener.gif', 67, fr, hold=1)
