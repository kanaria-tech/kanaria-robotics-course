"""3D pictures of D3, part 2, that were made new in December 2026 (MuJoCo, arm SO-101 from the MuJoCo Menagerie, Apache-2.0).
The three pictures wam1 to wam3 are still made by D3_part2_title_picture_and_pictures_3d.py.

    .venv/bin/python D3/D3_part2_pictures_3d.py                 all
    .venv/bin/python D3/D3_part2_pictures_3d.py hero film       only these

hero film places"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start

A_ = sys.argv[1:]
sys.argv = ['x', 'none']
from D3_part1_title_picture_and_animations_3d import *
import json

do = do_(A_)
o = pickle.load(open(ROOT + '/D3/intermediate/demo.pkl', 'rb'))

# FIGURE D3_part2_title_picture.jpg
#        D3, part 2, slide 1 (title)
if do('hero'):
    L = json.load(open(ROOT + '/D3/D3_part2_lemon_network.json'))
    k = L['distance_cm'].index(14)
    usual, moved = (f"{L['one']['mean'][j]:.0f}%" for j in (0, k))
    W, H = 2000, 1125
    sp = arm_scene(table=(0.10, 0.14, 0.18, 1))
    q = sp.worldbody.add_body(name='ghost', pos=(LE[0], LE[1], LE[2]))
    g(q, meshname='lemon', rgba=(0.98, 0.80, 0.12, 0.28), quat=(0.7071, 0.7071, 0, 0))
    R = Robot(spec=sp, w=W, h=H, ss=1, fovy=30, amb=0.34)
    v = ([0.10, -0.17, 0.115], 0.93, 152, -24)
    R.view(*v)
    P = Cam(*v, 30, W, H)
    R.d.qpos[:6] = demo(30)[0][84][0]
    R.d.qpos[5] = 0.60
    for nm in ('cup', 'tomato'):
        setb(R, nm, (9, 9, -9))
    new = np.array([0.355, 0.085, 0.021])  # 14 cm beside the usual place
    setb(R, 'lemon', new)
    a = R.frame()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0, c1 = np.array([15, 23, 31.0]), np.array([40, 56, 69.0])
    dd = np.clip(1 - np.hypot((xx - 1430) / 1000, (yy - 560) / 700), 0, 1)[..., None]
    al = a[..., 3:].astype(np.float32) / 255
    im = a[..., :3] * al + np.clip(c0 + (c1 - c0) * dd, 0, 255) * (1 - al)
    sh = np.clip((xx - 760) / 520, 0, 1)[..., None]
    im = im * (0.18 + 0.82 * sh) + c0 * (1 - sh) * 0.82
    c = from_arr(np.clip(im, 0, 255).astype(np.uint8))
    T_, Y_ = (0.27, 0.78, 0.80), (0.95, 0.66, 0.23)
    p, n = P(LE), P(new)
    c.c.set_dash([18, 14])
    c.circ(*p, 104, stroke=T_, w=6)
    c.c.set_dash([])
    c.circ(*n, 112, stroke=Y_, w=7)
    c.text(p[0] - 30, p[1] + 186, usual, 70, T_, True, 'c')
    c.text(n[0] + 10, n[1] + 186, moved, 70, Y_, True, 'c')
    cv2.imwrite(AS + 'D3_part2_title_picture.jpg', c.arr()[..., ::-1], [1, 93])
    print('hero', usual, moved)

# FIGURE D3_part2_opening_film.jpg   D3_part2_opening_kitchen.jpg
#        D3, part 2, slide "The film, and my kitchen"
if do('film'):
    CY_, BX_ = GT.mjGEOM_CYLINDER, GT.mjGEOM_BOX
    for name, kw, light, view, lemon in (
        ('film', dict(table=(0.84, 0.86, 0.87, 1), extra=False), 0.98, ([0.185, 0.012, 0.085], 0.96, 152, -23), LE),
        ('kitchen', dict(table=(0.42, 0.30, 0.22, 1)), 0.74, ([0.20, 0.03, 0.075], 1.02, 118, -30), (0.30, -0.035, 0.021)),
    ):
        sp = arm_scene(**kw)
        if name == 'kitchen':  # more things on the table
            b = sp.worldbody
            g(b, CY_, [0.028, 0.055, 0], (0.13, 0.20, 0.055), (0.86, 0.86, 0.84, 1))
            g(b, BX_, [0.05, 0.035, 0.012], (0.37, 0.14, 0.012), (0.55, 0.20, 0.30, 1))
            g(b, GT.mjGEOM_SPHERE, [0.032, 0, 0], (0.40, -0.06, 0.032), (0.93, 0.55, 0.16, 1))
            g(b, GT.mjGEOM_SPHERE, [0.030, 0, 0], (0.36, -0.20, 0.030), (0.93, 0.55, 0.16, 1))
            g(b, CY_, [0.04, 0.006, 0], (0.25, 0.23, 0.006), (0.30, 0.33, 0.36, 1))
        R = Robot(spec=sp, w=760, h=620, ss=2, fovy=30, amb=0.42)
        R.view(*view)
        if name == 'kitchen':
            setb(R, 'lemon', lemon)
            setb(R, 'plate', (0.14, 0.13, 0))
            setb(R, 'bowl', (0.21, -0.17, 0))
            R.d.qpos[:6] = o[36][0]  # the hand is on the way to the usual place
        else:
            pose(R, o[36])
        im = np.clip(over(R.frame(), (222, 228, 231) if name == 'film' else (150, 150, 146)).astype(np.float32) * light, 0, 255)
        if name == 'kitchen':  # evening: warm light
            im = im * np.array([1.06, 0.98, 0.84])
        cv2.imwrite(AS + f'D3_part2_opening_{name}.jpg', np.clip(im, 0, 255).astype(np.uint8)[..., ::-1], [1, 92])

# FIGURE D3_part2_slide17_topic6_places.png
#        D3, part 2, slide "Step 2, record: five places, ten times each"
if do('places'):
    sp = arm_scene(extra=False)
    PL = [(0.16, 0.17), (0.30, 0.19), (0.245, 0.095), (0.20, 0.0), (0.345, 0.03)]
    for i, p in enumerate(PL):
        q = sp.worldbody.add_body(name=f'l{i}', pos=(*p, 0.021))
        g(q, meshname='lemon', rgba=(0.98, 0.80, 0.12, 1), quat=(0.7071, 0.7071, 0, 0))
    R = Robot(spec=sp, w=900, h=560, ss=2, fovy=30, amb=0.42)
    setb(R, 'lemon', (9, 9, -9))
    R.d.qpos[:6] = HOME
    v = ([0.215, 0.03, 0.04], 0.86, 152, -42)
    R.view(*v)
    P = Cam(*v, 30, 900, 560)
    c = from_arr(over(R.frame(), (222, 228, 231)))
    for i, (x, y) in enumerate(PL):
        p = P((x, y, 0.021))
        c.circ(*p, 46, stroke=ACT, w=5)
        c.circ(p[0] + 46, p[1] - 34, 21, fill=ACT)
        c.text(p[0] + 46, p[1] - 23, str(i + 1), 32, WHITE, True, 'c')
    cv2.imwrite(AS + 'D3_part2_slide17_topic6_places.png', c.arr()[..., ::-1])
