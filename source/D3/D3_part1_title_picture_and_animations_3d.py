import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from D3_shared_kitchen_scene import *
import pickle, json

do = do_(sys.argv[1:])
T = '/tmp/robotics/D3/'


def recol(sp, c=(0.90, 0.92, 0.94, 1), acc=(0.05, 0.54, 0.56, 1)):
    for mt in sp.materials:
        r = mt.rgba
        if r[0] > 0.8 and r[1] > 0.6 and r[2] < 0.4:
            mt.rgba = c
    for ge in sp.geoms:
        r = ge.rgba
        if r[0] > 0.8 and r[1] > 0.6 and r[2] < 0.4:
            ge.rgba = c


def arm_scene(**k):
    sp = so101()
    recol(sp)
    kitchen(sp, **k)
    return sp


HOME = np.array([0, -1.0, 0.9, 1.0, 0, 0.2])
LE = np.array([0.215, 0.085, 0.021])
BO = np.array([0.235, -0.115, 0.0])


def demo(fps=15, home=1.3):
    """list of (q, gripper point, lemon position). home: seconds for the way back"""
    m = arm_scene().compile()
    A = Arm(m)
    dn = np.array([0, 0, -1.0])
    way = [(HOME, None, 0.9)]
    q = HOME.copy()
    G0, G1 = 1.1, 0.42

    def go(p, gr, T, first=False):
        way.append((np.array(p), gr, T))

    pts = []
    x0, _ = A.fk(HOME)
    key = [
        (x0, 0.2, 0.5),
        (LE + [0, 0, 0.075], G0, 1.5),
        (LE + [0, 0, -0.004], G0, 0.8),
        (LE + [0, 0, -0.004], G1, 0.5),
        (LE + [0, 0, 0.09], G1, 0.8),
        (BO + [0, 0, 0.115], G1, 1.5),
        (BO + [0, 0, 0.075], G1, 0.5),
        (BO + [0, 0, 0.075], G0, 0.4),
        (BO + [0, 0, 0.115], G0, 0.6),
        ('home', 0.2, home),
    ]
    out = []
    p0, g0 = x0, 0.2
    lem = LE.copy()
    held = False
    for i, (p1, g1, Tm) in enumerate(key):
        n = max(1, int(round(Tm * fps)))
        qs = q.copy()
        for k in range(1, n + 1):
            s = ease(k / n)
            if isinstance(p1, str):
                q = qs + (HOME - qs) * s
                x, R = A.fk(q)
                out.append((q.copy(), x.copy(), lem.copy(), q[5]))
                continue
            p = p0 + (np.array(p1) - p0) * s
            gr = g0 + (g1 - g0) * s
            w = min(1, np.linalg.norm(p - x0) / 0.06)
            q = A.ik(q, p, down=dn, axis=(0, 1), wd=0.05 * w + 0.004)
            q[5] = gr
            x, R = A.fk(q)
            if i == 3 and k == n:
                held = True
            if i == 7 and k > n // 3:
                held = False
            if held:
                lem = x + np.array([0, 0, 0.0])
            elif i >= 7 or lem[2] > 0.05:
                lem = np.array([lem[0], lem[1], max(0.030, lem[2] - 0.035)])
            out.append((q.copy(), x.copy(), lem.copy(), gr))
        if not isinstance(p1, str):
            p0, g0 = np.array(p1), g1
    return out, x0


if do('demo'):
    o, x0 = demo()
    pickle.dump(o, open('D3/intermediate/demo.pkl', 'wb'))
    print(len(o), max(np.linalg.norm(o[i][1] - o[i - 1][1]) for i in range(1, len(o))), o[-1][2])


def pose(R, s):
    R.d.qpos[:6] = s[0]
    setb(R, 'lemon', s[2])


if do('test'):
    o = pickle.load(open('D3/intermediate/demo.pkl', 'rb'))
    R = Robot(spec=arm_scene(), w=560, h=420, ss=2, fovy=34, amb=0.42)
    R.view([0.19, 0.0, 0.07], 0.95, 150, -24)
    ims = []
    for k in (0, 20, 34, 45, 58, 80, 88, 95, len(o) - 1):
        pose(R, o[k])
        ims.append(over(R.frame(), (215, 222, 226))[..., ::-1])
    cv2.imwrite(T + 'demo.jpg', np.vstack([np.hstack(ims[i : i + 3]) for i in (0, 3, 6)]))

# FIGURE D3_part1_slide09_topic1_kitchen.png
#        D3, part 1, slide 9 "A VLM can talk about what it sees" | topic D3.1 From chatbot to VLA
#        only this one: python3 D3/D3_part1_title_picture_and_animations_3d.py kitchen
if do('kitchen'):
    o = pickle.load(open('D3/intermediate/demo.pkl', 'rb'))
    R = Robot(spec=arm_scene(table=(0.62, 0.54, 0.45, 1)), w=896, h=896, ss=2, fovy=36, amb=0.38)
    pose(R, o[0])
    R.view([0.215, 0.045, 0.035], 0.80, 180, -38)
    cv2.imwrite(AS + 'D3_part1_slide09_topic1_kitchen.png', over(R.frame(), (200, 208, 213))[..., ::-1])

AX = ['Δx', 'Δy', 'Δz', 'turn x', 'turn y', 'turn z', 'grip']  # the turn: a rotation vector in the frame of the base, not roll, pitch, yaw


def tokens(o, step):
    """OpenVLA style: 7 numbers per action, 256 bins. Position +-50 mm, angle +-0.35 rad, gripper 0..1.2 rad.
    The turn is one rotation vector: R1 = turn(rv) * R0, so its components belong to the axes of the base"""
    A = Arm(arm_scene().compile())
    out = []
    for i in range(0, len(o) - step, step):
        x0, R0 = A.fk(o[i][0])
        x1, R1 = A.fk(o[i + step][0])
        rv = Rot.from_matrix(R1 @ R0.T).as_rotvec()
        v = [*((x1 - x0) / 0.05), *(rv / 0.35), o[i + step][3] / 1.2 * 2 - 1]
        out.append([int(np.clip((q + 1) / 2 * 256, 0, 255)) for q in v])
    return out


# FIGURE D3_part1_slide04_opening_say.gif
#        D3, part 1, slide 4 "The whole lecture in one animation" | Opening | book: Figure 30.1 (page 453)
#        only this one: python3 D3/D3_part1_title_picture_and_animations_3d.py say
if do('say'):
    fps = 12
    o, x0 = demo(fps, 14 / 12)  # 100 poses are 33 answers of three pictures each: the last answer ends exactly at home
    st = 3
    K = tokens(o, st)
    assert len(o) - 1 == st * len(K), (len(o), len(K))
    print(len(o), 'poses', len(K), 'answers, number 18:', K[18], 'last:', K[-1])
    W, H = 1240, 620
    R = Robot(spec=arm_scene(), w=600, h=H, ss=2, fovy=30, amb=0.42)
    R.view([0.185, 0.012, 0.075], 1.02, 152, -23)
    fr = []
    for k in range(len(o)):
        pose(R, o[k])
        im = np.full((H, W, 3), PB, np.uint8)
        im[:, :600] = over(R.frame(), (222, 228, 231))
        c = from_arr(im)
        j = min(k // st, len(K) - 1)
        c.text(632, 52, '“Put the lemon into the blue bowl.”', 33, THINK, True)
        c.text(632, 112, 'The network answers with seven numbers:', 29, GRY)
        for i, v in enumerate(K[j]):
            x = 632 + i * 85
            col = SENSE if i < 3 else THINK if i < 6 else ACT
            c.rrect(x, 138, 78, 76, 10, fill=col)
            c.text(x + 39, 190, str(v), 35, WHITE, True, 'c')
            c.text(x + 39, 246, AX[i], 28, INK, False, 'c')
        c.text(632, 322, 'earlier answers', 28, GRY)
        for r_ in range(6):
            if j - 1 - r_ >= 0:
                c.text(632, 366 + r_ * 40, '   '.join(f'{v:3d}' for v in K[j - 1 - r_]), 31, INK, False, a=1 - 0.14 * r_)
        fr.append(c.arr())
    pickle.dump((o, K), open('D3/intermediate/say.pkl', 'wb'))
    write_gif(fr, GIF + 'D3_part1_slide04_opening_say.gif', fps, 128, hold_last=14)

# FIGURE D3_part1_title_picture.jpg
#        D3, part 1, slide 1 "From words to actions" | Title picture
#        only this one: python3 D3/D3_part1_title_picture_and_animations_3d.py hero
if do('hero'):
    o = demo(30)[0]
    W, H = 2000, 1125
    sp = arm_scene(table=(0.10, 0.14, 0.18, 1), extra=True)
    R = Robot(spec=sp, w=W, h=H, ss=1, fovy=30, amb=0.34)
    v = ([0.095, -0.20, 0.125], 0.96, 152, -20)
    R.view(*v)
    P = Cam(*v, 30, W, H)
    f = o[128]
    setb(R, 'cup', (9, 9, -9))
    pose(R, f)
    a = R.frame()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([15, 23, 31.0])
    c1 = np.array([40, 56, 69.0])
    dd = np.clip(1 - np.hypot((xx - 1430) / 1000, (yy - 560) / 700), 0, 1)[..., None]
    bg = np.clip(c0 + (c1 - c0) * dd, 0, 255)
    al = a[..., 3:].astype(np.float32) / 255
    im = (a[..., :3] * al + bg * (1 - al)).astype(np.float32)
    sh = np.clip((xx - 760) / 520, 0, 1)[..., None]
    im = im * (0.18 + 0.82 * sh) * 1.0 + c0 * (1 - sh) * 0.82
    c = from_arr(np.clip(im, 0, 255).astype(np.uint8))
    T_ = (0.27, 0.78, 0.80)
    O_ = (0.96, 0.45, 0.28)
    V_ = (0.66, 0.61, 0.96)
    pts = [P(q[1]) for q in o[99:186]]
    for w, al_ in ((26, 0.08), (14, 0.16), (6, 0.95)):
        c.line(pts, O_, w, al_)
    for p in pts[::6]:
        c.circ(*p, 16, fill=O_, a=0.25)
        c.circ(*p, 9, fill=(1, 0.72, 0.5))
    K = json.load(open('D3/intermediate/hero_tok.json')) if os.path.exists('D3/intermediate/hero_tok.json') else ['128', '91', '241', '5', '101', '127', '217']
    words = ['Put', 'the', 'lemon', 'into', 'the', 'blue', 'bowl']
    x = 980
    for i, w in enumerate(words):
        wd = c.text(0, -50, w, 44, WHITE, True) + 36
        c.rrect(x, 70, wd, 70, 14, fill=(0.25, 0.22, 0.50), stroke=V_, lw=3)
        c.text(x + 18, 120, w, 44, WHITE, True)
        x += wd + 12
    K = pickle.load(open('D3/intermediate/say.pkl', 'rb'))[1][18]
    x = 1100
    for i, w in enumerate(K):
        c.rrect(x, 1010, 96, 66, 14, fill=(0.42, 0.17, 0.11), stroke=O_, lw=3)
        c.text(x + 48, 1058, str(w), 42, WHITE, True, 'c')
        x += 108
    a = c.arr()
    cv2.imwrite(AS + 'D3_part1_title_picture.jpg', a[..., ::-1], [1, 93])
    cv2.imwrite(T + 'hero.jpg', cv2.resize(a[..., ::-1], (1000, 562)))

# FIGURE D3_part1_slide28_topic3_rb_so.png
#        D3, part 1, slide 28 "One network, many bodies" | topic D3.3 Training
# FIGURE D3_part1_slide28_topic3_rb_panda.png
#        D3, part 1, slide 28 "One network, many bodies" | topic D3.3 Training
# FIGURE D3_part1_slide28_topic3_rb_aloha.png
#        D3, part 1, slide 28 "One network, many bodies" | topic D3.3 Training
# FIGURE D3_part1_slide28_topic3_rb_stretch.png
#        D3, part 1, slide 28 "One network, many bodies" | topic D3.3 Training
# FIGURE D3_part1_slide28_topic3_rb_g1.png
#        D3, part 1, slide 28 "One network, many bodies" | topic D3.3 Training
#        only this one: python3 D3/D3_part1_title_picture_and_animations_3d.py robots
if do('robots'):
    L = [
        ('robotstudio_so101/so101.xml', None, ([0.10, 0, 0.12], 0.95, 140, -14), 'so'),
        ('franka_emika_panda/panda.xml', 0, ([0.15, 0, 0.42], 2.2, 140, -14), 'panda'),
        ('aloha/aloha.xml', None, ([0, 0, 0.18], 2.0, 90, -18), 'aloha'),
        ('hello_robot_stretch_3/stretch.xml', 0, ([0, -0.2, 0.65], 3.2, 150, -10), 'stretch'),
        ('unitree_g1/g1.xml', 0, ([0, 0, 0.68], 3.2, 150, -8), 'g1'),
    ]
    for f, key, v, n in L:
        sp = mujoco.MjSpec.from_file(MEN + f)
        if n == 'so':
            recol(sp)
        R = Robot(spec=sp, w=1000 if n == 'aloha' else 520, h=640, ss=2, fovy=28, amb=0.45 if n not in ('aloha', 'stretch') else 0.85, key=key)
        print(n, R.m.nu, R.m.nkey)
        if n == 'aloha' and R.m.nkey == 0:
            for s_n in ('left', 'right'):
                for j, v_ in (
                    ('waist', 0),
                    ('shoulder', -0.96),
                    ('elbow', 1.16),
                    ('forearm_roll', 0),
                    ('wrist_angle', -0.3),
                    ('wrist_rotate', 0),
                    ('left_finger', 0.02),
                    ('right_finger', 0.02),
                ):
                    R.d.qpos[R.jq(f'{s_n}/{j}')] = v_
        if n == 'so':
            R.d.qpos[:6] = [0, -0.6, 0.6, 1.0, 0, 0.7]
        R.view(*v)
        save(trim(R.frame()), AS + full_name(f'd3_rb_{n}.png'))
        R.r.close()
    ims = []
    for *_, n in L:
        a = cv2.imread(AS + full_name(f'd3_rb_{n}.png'), -1)
        h = 400
        a = cv2.resize(a, (int(a.shape[1] * h / a.shape[0]), h))
        ims.append(over(a, (241, 244, 246)))
    cv2.imwrite(T + 'rb.jpg', np.hstack(ims))
