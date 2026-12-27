import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys

w_ = sys.argv[1:]
sys.argv = [sys.argv[0], '-']
from B2_part1_motion_planning import *

do = do_(w_)
J = json.load(open(JP))


def rs(alpha=False, floor=True):
    sp = ursp(True)
    L = scenery(sp.worldbody, False) if floor else []
    return sp


def tcp(q):
    return A0.A.fk(q)[0]


def smoothpath(n=70):
    """the fastest of the 100 finished paths (planned with 1 cm of padding, corners cut and rounded, all of it tested), with a soft start and stop"""
    N_ = json.load(open(ROOT + '/B2/B2_part1_numbers_all.json'))
    x = pickle.load(open(ROOT + '/B2/intermediate/runs100.pkl', 'rb'))[N_['best_run']]
    D = np.array(dens(x['r'], 0.01))
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(D, axis=0), axis=1))]
    u = np.array([quintic(k / (n - 1)) for k in range(n)]) * L[-1]
    return np.column_stack([np.interp(u, L, D[:, j]) for j in range(6)]), length(D)


# FIGURE B2_part1_slide17_topic2_plan2.gif
#        B2, part 1, slide 17 "The goal is right, the way is wrong" | topic B2.2 Motion planning with MoveIt 2 | book: Figure 12.5 (page 180)
#        only this one: python3 B2/B2_part1_motion_planning_rendering.py two
if do('two'):
    W, H = 1240, 640
    N = 72
    Q2, Ld = smoothpath(N)
    Q1 = np.array([q0 + (q1 - q0) * quintic(k / (N - 1)) for k in range(N)])
    hit = [k for k in range(N) if A0.hit(Q1[k])][0]
    print('first hit frame', hit, 'planned length', Ld, 'direct', length([q0, q1]))
    v = ([0.36, 0.0, 0.28], 2.25, 146, -27)
    R = Robot(spec=rs(), w=612, h=520, ss=2, fovy=28, amb=0.5)
    R.view(*v)
    P = Cam(*v, 28, 612, 520)
    im = []
    t1 = [P(tcp(q)) for q in Q1]
    t2 = [P(tcp(q)) for q in Q2]
    fr = []

    def fr_(q):
        R.d.qpos[:6] = q
        return over(R.frame(), PB)

    a1 = [fr_(q) for q in Q1[: hit + 1]]
    a2 = [fr_(q) for q in Q2]
    for k in range(N):
        c = Cv(W, H)
        im = np.full((H, W, 3), 255, np.uint8)
        for j, (A, t, T1, T2) in enumerate(
            (
                (a1, t1, 'Turn every joint straight to its goal', 'the end is right, the way is not'),
                (a2, t2, 'Planned path', 'every step was tested before moving'),
            )
        ):
            x = j * 628
            c = Cv(612, H)
            c.rrect(1, 1, 610, H - 2, 18, fill=LT)
            f = A[min(k, len(A) - 1)]
            pm = c.arr()
            pm[92:612] = f
            c = from_arr(pm)
            c.text(22, 42, T1, 33, ACT if j == 0 else GRN, True)
            c.text(22, 80, T2, 28, GRY)
            kk = min(k, hit) if j == 0 else k
            if kk > 1:
                c.line([(p[0], p[1] + 92) for p in t[: kk + 1]], AMB, 6, 0.95)
            if j == 0 and k >= hit:
                p = P((0.5, 0.0, 0.45))
                c.rrect(180, 560, 252, 56, 14, fill=ACT)
                c.text(306, 599, 'COLLISION', 34, WHITE, True, 'c')
            if j == 1 and k == N - 1:
                c.rrect(180, 560, 252, 56, 14, fill=GRN)
                c.text(306, 599, 'arrived', 34, WHITE, True, 'c')
            im[:, x : x + 612] = c.arr()
        fr.append(im)
    write_gif(fr, GIF + 'B2_part1_slide17_topic2_plan2.gif', 16, 144, hold_last=26)

# FIGURE B2_part1_slide16_topic2_opener.gif
#        B2, part 1, slide 16 "Past the wall, but how?" | topic B2.2 Motion planning with MoveIt 2
#        only this one: python3 B2/B2_part1_motion_planning_rendering.py o2
if do('o2'):
    N = 84
    Q2, _ = smoothpath(N)
    Qs = list(Q2) + [Q2[-1]] * 6 + list(Q2[::-1]) + [Q2[0]] * 6
    Qs = Qs[::2]
    v = ([0.30, 0.0, 0.30], 2.75, 146, -22)
    sq = ursp(True)
    scenery(sq.worldbody, False)
    [
        setattr(e, 'type', CY) or setattr(e, 'size', [0.56, 0.01, 0]) or setattr(e, 'pos', [0.27, 0, -0.012]) or setattr(e, 'rgba', [0.33, 0.40, 0.47, 1])
        for e in sq.worldbody.geoms
        if e.size[0] > 0.6 and e.size[2] < 0.02 and e.size[1] > 0.6
    ]
    R = Robot(spec=sq, w=900, h=900, ss=2, fovy=28, amb=0.5)
    R.view(*v)
    P = Cam(*v, 28, 900, 900)
    T = [P(tcp(q)) for q in Q2]
    fr = []
    for q in Qs:
        R.d.qpos[:6] = q
        c = from_arr(over(R.frame(), DKB))
        c.line(T, AMB, 5, 0.9, [3, 13])
        fr.append(c.arr())
    write_gif(fr, GIF + 'B2_part1_slide16_topic2_opener.gif', 18, 128)

# FIGURE B2_part1_slide19_topic2_scene_true.jpg
#        B2, part 1, slide 19 "The planning scene is a world of simple shapes" | topic B2.2 Motion planning with MoveIt 2 | book: Figure 12.6 (page 180)
# FIGURE B2_part1_slide19_topic2_scene_model.jpg
#        B2, part 1, slide 19 "The planning scene is a world of simple shapes" | topic B2.2 Motion planning with MoveIt 2 | book: Figure 12.6 (page 180)
#        only this one: python3 B2/B2_part1_motion_planning_rendering.py scene
if do('scene'):
    v = ([0.30, 0.0, 0.33], 2.2, 146, -22)
    for n in ('true', 'model'):
        sp = rs(floor=False)
        w = sp.worldbody
        if n == 'true':
            g(w, BX, [0.62, 0.55, 0.01], (0.32, 0.0, -0.012), FLOOR)
            scenery(w, False)
            mesh(sp, 'cup', cup_mesh())
            g(w, meshname='cup', pos=(0.42, 0.30, 0.0), rgba=(0.95, 0.66, 0.23, 1))
            [
                g(w, EL, [0.05, 0.03, 0.10], (0.60 + 0.05 * c_(t), 0.33 + 0.05 * s_(t), 0.20), (0.18, 0.5, 0.3, 1), quat(rz(t) @ ry(0.45)))
                for t in np.linspace(0, 2 * pi, 7)[:-1]
            ]
            g(w, CY, [0.05, 0.055, 0], (0.60, 0.33, 0.055), (0.62, 0.30, 0.20, 1))
        else:
            al = 0.62
            [setattr(e, 'rgba', (0.357, 0.318, 0.722, al)) for e in scenery(w, False)]
            g(w, BX, [0.055, 0.055, 0.055], (0.42, 0.30, 0.05), (0.357, 0.318, 0.722, al))
            g(w, BX, [0.11, 0.11, 0.16], (0.60, 0.33, 0.16), (0.357, 0.318, 0.722, al))
        R = Robot(spec=sp, w=760, h=640, ss=2, fovy=28, amb=0.5)
        R.view(*v)
        R.d.qpos[:6] = q0 + (q1 - q0) * 0 + np.radians([22, -14, -10, 24, 0, 0])
        R.opt.geomgroup[:] = 0
        R.opt.geomgroup[: 3 if n == 'true' else 1] = 1
        if n == 'model':
            R.opt.geomgroup[3] = 1
            for i in range(R.m.ngeom):
                if R.m.geom_group[i] == 3:
                    R.m.geom_rgba[i] = (0.95, 0.55, 0.25, 0.9)
                    R.m.geom_matid[i] = -1
        im = over(R.frame(), PB)
        cv2.imwrite(AS + full_name(f'b2_scene_{n}.jpg'), im[..., ::-1], [1, 93])
        cnt = sum(1 for i in range(R.m.ngeom) if R.m.geom_group[i] == 3)
        print(n, 'collision geoms', cnt, 'mesh faces', int(R.m.nmeshface))
        R.r.close()
