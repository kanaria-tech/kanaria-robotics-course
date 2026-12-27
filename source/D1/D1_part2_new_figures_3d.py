"""New pictures in 3D of lecture D1, part 2.   python3 D1/D1_part2_new_figures_3d.py name ...      names: three cup scores
The grasps on the cup come from D1_part2_numbers.py cup (file /tmp/robotics/D1/cup_grasps.json)."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
_names, sys.argv = sys.argv[1:], [sys.argv[0], 'nothing']
import start
from D1_part2_title_picture_and_animations_grasps_3d import *

do = lambda n: not _names or n in _names


def hcat(ims, gap=20):
    h = max(i.shape[0] for i in ims)
    L = []
    for i in ims:
        L += [i, np.full((h, gap, 3), 255, np.uint8)]
    return np.hstack(L[:-1])


# FIGURE D1_part2_topic0_three.jpg
#        D1, part 2: "The same cup, three jobs" | Opening. Redrawn: the view shows handle and fingers in every picture
if do('three'):
    ims = []
    for k in range(3):
        sp = mujoco.MjSpec()
        b = sp.worldbody
        g(b, BX, [0.35, 0.35, 0.01], (0, 0, -0.01), (0.62, 0.68, 0.73, 1))
        cupm(sp, 'cupr')
        turn = [-0.55, -1.25, -0.55][k]
        g(b, meshname='cupr', pos=(0, 0, 0), rgba=(0.86, 0.20, 0.16, 1), quat=quat(rz(turn)))
        h = rz(turn) @ np.array([1.0, 0, 0])  # towards the handle
        per = np.cross([0, 0, 1.0], h)
        if k == 0:  # drink: two fingers on both sides of the ring, from the side of the handle
            z = -h * 0.80 + np.array([0, 0, -0.60])
            z /= np.linalg.norm(z)
            X_, C, w = per, h * 0.071 + [0, 0, 0.052], 0.012
        elif k == 1:  # put away: across the cup, from above
            z = np.array([0, 0, -1.0])
            X_, C, w = per, np.array([0, 0, 0.076]), 0.079
        else:  # hand over: the thin rim opposite the handle
            z = np.array([0, 0, -1.0])
            X_, C, w = h, -h * 0.0375 + [0, 0, 0.080], 0.006
        grip(sp, 'grip', tuple(C), np.stack([X_, np.cross(z, X_), z], 1), w)
        R = Robot(spec=sp, w=420, h=470, ss=2, fovy=26, amb=0.42)
        R.view([[0.03, -0.01, 0.075], [0.0, 0, 0.088], [-0.01, 0, 0.088]][k], 0.66, 60, -20)
        ims.append(over(R.frame(), PB))
        R.r.close()
    x = hcat(ims)
    cv2.imwrite(AS + 'D1_part2_topic0_three.jpg', x[..., ::-1], [1, 94])
    print('three', x.shape)

# FIGURE D1_part2_topic2_cup.jpg
#        D1, part 2: "Where to hold the cup?" | topic D1.2: grasps on the cup, coloured by the share of random errors that they survive
if do('cup'):
    rows = json.load(open('/tmp/robotics/D1/cup_grasps.json'))
    ims = []
    for kind in ('body', 'rim', 'handle'):
        q = [r for r in rows if r[0] == kind]
        sp = mujoco.MjSpec()
        b = sp.worldbody
        g(b, BX, [0.35, 0.35, 0.01], (0, 0, -0.01), (0.62, 0.68, 0.73, 1))
        cupm(sp, 'cupr')
        g(b, meshname='cupr', pos=(0, 0, 0), rgba=(0.86, 0.20, 0.16, 1))
        np.random.default_rng(1).shuffle(q)
        pts, v = [], []
        for r in q:
            C, d, z, w, L = np.array(r[1:4]), np.array(r[4:7]), np.array(r[7:10]), r[10], r[11:]
            if any(np.linalg.norm(C - p) < (0.014 if kind != 'handle' else 0.007) and abs(d @ e) > 0.8 for p, e in pts):
                continue
            glyph(sp, C, np.stack([d, np.cross(z, d), z], 1), w, rgbs(L[2]), 0.0013, 0.030)
            pts.append((C, d))
            v.append(L[2])
            if len(pts) >= 16:
                break
        print(kind, len(pts), np.round(v, 2))
        R = Robot(spec=sp, w=420, h=440, ss=2, fovy=26, amb=0.42)
        R.view([0.012, 0, 0.066], 0.60, 62, -24)
        ims.append(over(R.frame(), PB))
        R.r.close()
    x = hcat(ims)
    cv2.imwrite(AS + 'D1_part2_topic2_cup.jpg', x[..., ::-1], [1, 94])
    print('cup', x.shape)

# FIGURE D1_part2_G15_scores.jpg
#        D1, part 2: "A quarter turn, three things" | D1.G15: true pose (clear) and estimated pose (coloured), 90 degrees apart
if do('scores'):
    ims = []
    for kind in ('cup', 'can', 'orange'):
        sp = mujoco.MjSpec()
        b = sp.worldbody
        g(b, BX, [0.35, 0.35, 0.01], (0, 0, -0.01), (0.62, 0.68, 0.73, 1))
        cupm(sp, 'cupr')
        for a, al in ((0.4, 1.0), (0.4 + pi / 2, 0.30)):
            q = quat(rz(a))
            if kind == 'cup':
                g(b, meshname='cupr', rgba=(0.86, 0.20, 0.16, al), quat=q)
            elif kind == 'can':
                g(b, CY, [0.033, 0.06, 0], (0, 0, 0.06), (0.25, 0.55, 0.32, al), q)
                e = rz(a) @ np.array([0.0335, 0, 0])
                g(b, BX, [0.002, 0.010, 0.03], (e[0], e[1], 0.06), (0.93, 0.93, 0.90, al), q)
            else:
                g(b, SP, [0.036, 0, 0], (0, 0, 0.036), (0.96, 0.56, 0.12, al), q)
                e = rz(a) @ np.array([0.0345, 0, 0])
                g(b, SP, [0.004, 0, 0], (e[0], e[1], 0.040), (0.13, 0.19, 0.24, al))
        R = Robot(spec=sp, w=420, h=360, ss=2, fovy=26, amb=0.42)
        R.view([0.005, 0, 0.05], 0.50, 235, -30)
        ims.append(over(R.frame(), PB))
        R.r.close()
    x = hcat(ims)
    cv2.imwrite(AS + 'D1_part2_G15_scores.jpg', x[..., ::-1], [1, 94])
    print('scores', x.shape)
