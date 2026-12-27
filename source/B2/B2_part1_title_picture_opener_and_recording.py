import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
import warnings

warnings.filterwarnings('ignore')
from B2_shared_arm_kinematics import *
import pickle, glob

do = do_(sys.argv[1:])
COL = [OC, TC, VC]
B0 = np.array([0.50, 0.27])
S = 0.0225

# FIGURE B2_part1_slide31_topic4_opener.gif
#        B2, part 1, slide 31 "Take it there. Easy?" | topic B2.4 A pick-and-place job from end to end
#        only this one: python3 B2/B2_part1_title_picture_opener_and_recording.py o3
if do('o3'):
    D = pickle.load(open((ROOT + '/B2/intermediate/pick.pkl'), 'rb'))
    LOG, SEQ = D['log'], D['seq']
    sp = ursp()
    w = sp.worldbody
    g(w, CY, [0.20, 0.008, 0], (0.53, -0.265, -0.008), (0.33, 0.40, 0.47, 1))
    for i in range(3):
        b = w.add_body(name=f'b{i}')
        b.add_freejoint()
        g(b, BX, [S, S, S], (0, 0, 0), COL[i])
    R = Robot(spec=sp, w=900, h=900, ss=2, fovy=28, amb=0.5)
    R.view([0.47, -0.24, 0.16], 1.2, 150, -18)
    a = [i for i, x in enumerate(LOG) if x[1] == 'approach'][0] - 4
    b = [i for i, x in enumerate(LOG) if x[1] == 'transport'][0] + 1
    fr = []
    idx = list(range(a, b))
    idx = idx + [b - 1] * 4 + idx[::-1]
    for k in idx:
        R.d.qpos[:] = LOG[k][2]
        fr.append(over(R.frame(), DKB))
    print(len(fr))
    write_gif(fr, GIF + 'B2_part1_slide31_topic4_opener.gif', 18, 128)


def bgd(cx=1420):
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([17, 26, 35.0])
    c1 = np.array([52, 70, 85.0])
    dd = np.clip(1 - np.hypot((xx - cx) / 1150, (yy - 620) / 760), 0, 1)[..., None]
    return c0 + (c1 - c0) * dd


# FIGURE B2_part1_title_picture.jpg
#        B2, part 1, slide 1 "What can an arm do?" | Title picture
#        only this one: python3 B2/B2_part1_title_picture_opener_and_recording.py hero
if do('hero'):
    W, H = 2000, 1125
    bg = bgd()
    w, h = 1320, 1125
    ox = 680

    def put(sp, q, v, key=None, al=1.0):
        R = Robot(spec=sp, w=w, h=h, ss=2, fovy=26, amb=0.42)
        R.view(*v)
        if callable(q):
            q(R)
        else:
            R.d.qpos[: len(q)] = q
        f = R.frame().astype(np.float32)
        a = f[..., 3:] / 255 * al
        bg[:, ox : ox + w] = bg[:, ox : ox + w] * (1 - a) + f[..., :3] * a
        R.r.close()

    sys.argv = [sys.argv[0], '-']
    from B2_part1_animations_robot_types import scara, big, Delta

    rr = np.array([s_(math.radians(150)), -c_(math.radians(150))])

    def V(s, z, D=3.7, el=-7, c=(0, 0)):
        return ([c[0] - s * rr[0], c[1] - s * rr[1], z], D, 150, el)

    base = ursp()
    pan = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda.xml')
    [pan.delete(k) for k in list(pan.keys)]
    s1 = mujoco.MjSpec()
    big(s1)
    put(s1, lambda R: (setb(R, 'a1', R=rz(-1.2)), setb(R, 'a2', R=ry(-0.15)), setb(R, 'a3', R=ry(-0.35)), setb(R, 'a5', R=ry(1.35))), V(0.68, 0.52, 3.3))
    put(pan, np.array([-1.0, -0.45, 0, -2.1, 0, 1.75, 0.785, 0.03, 0.03]), V(0.20, 0.52, 3.3))
    put(base, lambda R: R.d.qpos.__setitem__(slice(0, 6), np.radians([120, -110, 95, -75, -90, 0])), V(-0.30, 0.52, 3.3))
    yy = np.mgrid[0:H, 0:W][0]
    a = np.clip(bg, 0, 255).astype(np.uint8)
    cv2.imwrite(AS + 'B2_part1_title_picture.jpg', a[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/B2/h.jpg', cv2.resize(a[..., ::-1], (1000, 562)))

# FIGURE B2_part1_slide50_simulation_ex1.gif
#        B2, part 1, slide 50 "This week in simulation: around the post" | Exercise and wrap-up | book: Figure 12.13 (page 189)
#        only this one: python3 B2/B2_part1_title_picture_opener_and_recording.py ex1
if do('ex1'):
    # the pictures come from B2_part1_webots_recording.py
    REC = '/tmp/robotics/recordings/B2_1_planner/'
    fr = []
    for p in sorted(glob.glob(REC + '[0-9]*.jpg')):
        a = cv2.imread(p)[..., ::-1]
        a = a[round(0.305 * a.shape[0]) :, round(0.20 * a.shape[1]) :]  # the empty border goes away
        w = round(0.67 * a.shape[1] / 0.80)
        m = cv2.imread(REC + 'map_' + os.path.basename(p).replace('.jpg', '.png'))[..., ::-1]
        o = np.full((482 + 12 + 324, 780, 3), 255, np.uint8)
        o[:482] = cv2.resize(a[: round(w * 482 / 780), :w], (780, 482), interpolation=cv2.INTER_AREA)
        o[494:] = cv2.resize(m[2:300, 2:720], (780, 324), interpolation=cv2.INTER_AREA)
        fr.append(o)
    write_gif([np.ascontiguousarray(x) for x in [fr[-1]] * 14 + fr], GIF + 'B2_part1_slide50_simulation_ex1.gif', 12, 128)
    cv2.imwrite('/tmp/robotics/B2/e.jpg', np.hstack([fr[28], fr[-1]])[..., ::-1])
