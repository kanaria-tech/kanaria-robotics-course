import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
import warnings

warnings.filterwarnings('ignore')
from B2_shared_arm_kinematics import *
import pickle

do = do_(sys.argv[1:])
D = pickle.load(open((ROOT + '/B2/intermediate/pick.pkl'), 'rb'))
LOG, SEQ = D['log'], D['seq']
COL = [OC, TC, VC]
B0 = np.array([0.50, 0.27])
S = 0.0225


def scene(cam=False, floor=True):
    sp = ursp()
    w = sp.worldbody
    if floor:
        g(w, BX, [0.62, 0.55, 0.01], (0.36, 0.02, -0.01), FLOOR)
    for i in range(3):
        b = w.add_body(name=f'b{i}')
        b.add_freejoint()
        g(b, BX, [S, S, S], (0, 0, 0), COL[i])
    for sx, sy, hx, hy in ((1, 0, 0.006, 0.13), (-1, 0, 0.006, 0.13), (0, 1, 0.17, 0.006), (0, -1, 0.17, 0.006)):
        g(w, BX, [hx, hy, 0.025], (B0[0] + sx * 0.17, B0[1] + sy * 0.13, 0.025), WOOD)
    g(w, BX, [0.17, 0.13, 0.004], (B0[0], B0[1], 0.004), (0.62, 0.36, 0.17, 1))
    if cam:
        w3 = [b for b in sp.bodies if b.name == 'wrist_3_link'][0]
        g(w3, BX, [0.036, 0.014, 0.016], (0, 0.118, -0.062), DARK)
        [g(w3, CY, [0.009, 0.006, 0], (x, 0.134, -0.066), TC, quat(rx(pi / 2))) for x in (-0.02, 0.02)]
    return sp


NM = {
    'look': ('1  look', 'the camera finds the block', THINK),
    'move': ('2  move above it', 'free space, fast', INK),
    'approach': ('3  straight down', 'slow, on a line', INK),
    'grip': ('4  grip', 'close, wait, check the width', ACT),
    'retreat': ('5  up again', 'on a line', INK),
    'transport': ('6  transport', 'free space, fast', INK),
    'lower': ('7  down into the box', 'slow', INK),
    'release': ('8  let go', 'open, wait', ACT),
    'done': ('done', '', GRN),
}

# FIGURE B2_part1_slide32_topic4_pick.gif
#        B2, part 1, slide 32 "Eight steps for one block" | topic B2.4 A pick-and-place job from end to end
#        only this one: python3 B2/B2_part1_pick_and_place_rendering.py gif
if do('gif'):
    W, H = 1240, 640
    R = Robot(spec=scene(True), w=880, h=H, ss=2, fovy=30, amb=0.5)
    R.view([0.34, -0.02, 0.24], 2.05, 142, -20)
    fr = []
    T = LOG[-1][0]
    nb = 0
    for k in range(0, len(LOG), 2):
        t, lab, q = LOG[k]
        R.d.qpos[:] = q
        im = np.full((H, W, 3), 255, np.uint8)
        im[:, :880] = over(R.frame(), PB)
        c = from_arr(im)
        c.rrect(892, 1, 346, H - 2, 18, fill=LT)
        a, b, col = NM[lab]
        c.text(914, 56, a, 36, col, True)
        c.text(914, 98, b, 28, GRY)
        nb = sum(1 for l, x, y in SEQ if l == 'release' and y <= t)
        c.text(914, 230, 'time', 28, GRY)
        c.text(914, 290, f'{t:.1f} s', 56, INK, True)
        c.text(914, 380, 'in the box', 28, GRY)
        c.text(914, 440, f'{nb} of 3', 56, GRN if nb == 3 else INK, True)
        x0, x1 = 914, 1216
        [
            c.rrect(
                x0 + (x1 - x0) * x / T,
                540,
                max(2, (x1 - x0) * (y - x) / T - 1),
                34,
                2,
                fill=dict(look=THINK, grip=ACT, release=ACT).get(l, SENSE if l in ('approach', 'lower', 'retreat') else INK),
                a=1 if t >= x else 0.18,
            )
            for l, x, y in SEQ
        ]
        fr.append(c.arr())
    write_gif(fr, GIF + 'B2_part1_slide32_topic4_pick.gif', 15, 128, hold_last=16)

# FIGURE B2_part1_slide33_topic4_grip.png
#        B2, part 1, slide 33 "Where is the block? A chain of three" | topic B2.4 A pick-and-place job from end to end
# FIGURE B2_notonslide_carry.png
#        not on a slide
#        only this one: python3 B2/B2_part1_pick_and_place_rendering.py still
if do('still'):
    R = Robot(spec=scene(True), w=1100, h=760, ss=2, fovy=30, amb=0.5)
    R.view([0.40, -0.05, 0.22], 1.75, 142, -20)
    for n, f in (('grip', lambda l: l == 'grip'),):
        k = [i for i, x in enumerate(LOG) if f(x[1])][18]
        R.d.qpos[:] = LOG[k][2]
        im = R.frame()
        save(trim(im), AS + 'B2_part1_slide33_topic4_grip.png')
    k = [i for i, x in enumerate(LOG) if x[1] == 'transport'][10]
    R.d.qpos[:] = LOG[k][2]
    save(trim(R.frame()), AS + 'B2_notonslide_carry.png')
    a = [cv2.resize(over(R.frame(), PB), (550, 380))]
    cv2.imwrite('/tmp/robotics/B2/g.jpg', a[0][..., ::-1])

# FIGURE B2_part1_slide34_topic4_f1.png
#        B2, part 1, slide 34 "One block needs five positions" | topic B2.4 A pick-and-place job from end to end
# FIGURE B2_part1_slide34_topic4_f2.png
#        B2, part 1, slide 34 "One block needs five positions" | topic B2.4 A pick-and-place job from end to end
# FIGURE B2_part1_slide34_topic4_f3.png
#        B2, part 1, slide 34 "One block needs five positions" | topic B2.4 A pick-and-place job from end to end
# FIGURE B2_part1_slide34_topic4_f4.png
#        B2, part 1, slide 34 "One block needs five positions" | topic B2.4 A pick-and-place job from end to end
# FIGURE B2_part1_slide34_topic4_f5.png
#        B2, part 1, slide 34 "One block needs five positions" | topic B2.4 A pick-and-place job from end to end
#        only this one: python3 B2/B2_part1_pick_and_place_rendering.py five
if do('five'):
    PW, PH = 248, 500
    R = Robot(spec=scene(False), w=PW, h=PH, ss=3, fovy=30, amb=0.5)
    out = []
    s1 = [x for x in SEQ[1:8]]
    tm = dict((l, y) for l, x, y in s1)
    ts = [tm['move'], tm['grip'], tm['retreat'], tm['transport'], tm['lower']]
    tt = np.array([x[0] for x in LOG])
    P1 = (0.45, -0.30, 0.13)
    P2 = (0.41, 0.29, 0.13)
    for i, t in enumerate(ts):
        k = int(np.argmin(abs(tt - t + 0.03)))
        R.d.qpos[:] = LOG[k][2]
        p = P1 if i < 3 else P2
        R.view([p[0], p[1], 0.165], 0.95, 150, -14)
        im = over(R.frame(), PB)
        out.append(im)
    save(out[0], AS + 'B2_part1_slide34_topic4_f1.png')
    [save(o, AS + full_name(f'b2_f{i+1}.png')) for i, o in enumerate(out)]
    cv2.imwrite('/tmp/robotics/B2/g.jpg', np.hstack(out)[..., ::-1])
