"""Pictures for the slides about masks (C3.5 second half, C3.G20). Own simulation and own drawings.

    .venv/bin/python C3/C3_part1_masks_figures.py [part ...]     parts: jobs names rooms count trap help distance light G20
    (jobs, names and count need nothing. The others need C3_part1_masks_rooms.py and C3_part1_masks_training.py first.
    into=FOLDER: pictures and results of a repeated experiment. The figures themselves always go to source/pictures.)"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json
from canvas2d import *
import C3_part1_masks_rooms as M
from C3_shared_textured_room import *

INTO = next((a[5:].rstrip('/') + '/' for a in sys.argv if a.startswith('into=')), None)
do = do_([a for a in sys.argv[1:] if '=' not in a])
NUMBERS = INTO + 'numbers.json' if INTO else ROOT + '/C3/C3_part1_masks_numbers.json'
JOB = json.load(open(NUMBERS)) if os.path.exists(NUMBERS) else {}
PICS = INTO or '/tmp/robotics/C3/masks/'
G255, O255, V255, S255 = np.array([46, 158, 91]), np.array([228, 87, 46]), np.array([91, 81, 184]), np.array([11, 138, 143])


def tint(im, mask, col, a=0.6):
    o = im.astype(float)
    o[mask] = o[mask] * (1 - a) + np.array(col) * a
    return o.clip(0, 255).astype(np.uint8)


def edge(mask, w=2):
    k = np.ones((2 * w + 1, 2 * w + 1), np.uint8)
    return cv2.dilate(mask.astype(np.uint8), k).astype(bool) & ~mask


def save(name, a, q=93):
    cv2.imwrite(AS + name, a[..., ::-1], [1, q] if name.endswith('jpg') else [])
    print(name, a.shape, round(os.path.getsize(AS + name) / 1e6, 2), 'MB')


def flat(sp, pts, col, z=0.004, h=0.0006):
    """thin discs on the floor: a wet place"""
    for i, (x, y, r) in enumerate(pts):
        g(sp.worldbody, GT.mjGEOM_ELLIPSOID, [r, r * 0.8, h], (x, y, z + i * 2e-5), col)


def person(sp, x, y, a, col, name):
    """a mannequin of simple shapes, no face"""
    f = sp.worldbody.add_frame(pos=(x, y, 0), quat=quat(rz(a)))
    skin, dark = (0.80, 0.62, 0.50, 1), (0.20, 0.24, 0.32, 1)
    for t, size, pos, c, q in (
        (GT.mjGEOM_CAPSULE, [0.065, 0.36, 0], (0.10, 0.09, 0.43), dark, quat(ry(-0.22))),
        (GT.mjGEOM_CAPSULE, [0.065, 0.36, 0], (-0.10, -0.09, 0.43), dark, quat(ry(0.22))),
        (GT.mjGEOM_CAPSULE, [0.15, 0.20, 0], (0, 0, 1.12), col, (1, 0, 0, 0)),
        (GT.mjGEOM_CAPSULE, [0.045, 0.24, 0], (-0.10, 0.21, 1.10), col, quat(ry(0.35))),
        (GT.mjGEOM_CAPSULE, [0.045, 0.24, 0], (0.10, -0.21, 1.10), col, quat(ry(-0.35))),
        (GT.mjGEOM_SPHERE, [0.115, 0, 0], (0, 0, 1.58), skin, (1, 0, 0, 0)),
    ):
        k = g(sp.worldbody, t, size, pos, c, q)
        k.set_frame(f)
        k.group = 2


# FIGURE C3_part1_topic5_job_floor.jpg
#        C3, part 1: "What does a robot do with a mask?" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_masks_figures.py jobs
# FIGURE C3_part1_topic5_job_cup.jpg
#        C3, part 1: "What does a robot do with a mask?" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_masks_figures.py jobs
# FIGURE C3_part1_topic5_job_stain.jpg
#        C3, part 1: "What does a robot do with a mask?" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_masks_figures.py jobs
# FIGURE C3_part1_topic5_job_cable.jpg
#        C3, part 1: "What does a robot do with a mask?" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_masks_figures.py jobs
# FIGURE C3_part1_topic5_job_people.jpg
#        C3, part 1: "What does a robot do with a mask?" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_masks_figures.py jobs
if do('jobs'):
    w, h = 560, 420
    # 1 the free floor, with rays
    q = R3(w, h, 58, 2)
    q.pose(-0.25, -0.30, 0.22, 0.62, 0.0)
    im = q.rgb()
    o = R3(w, h, 58, 1)
    o.pose(-0.25, -0.30, 0.22, 0.62, 0.0)
    fl = np.isin(o.seg(), np.where((o.m.geom_type == GT.mjGEOM_BOX) & (o.d.geom_xpos[:, 2] + o.m.geom_size[:, 2] < 0.01))[0])
    c = from_arr(tint(im, fl, G255, 0.55))
    ends = []
    for u in range(14, w, 38):
        k = h
        while k > h // 2 + 1 and fl[k - 1, u]:
            k -= 1
        ends.append((u, k))
        c.line([(w / 2 + (u - w / 2) * 0.55, h - 2), (u, k)], WHITE, 2.5, 0.8)
    [c.circ(u, k, 7, fill=ACT) for u, k in ends]
    save('C3_part1_topic5_job_floor.jpg', c.arr())

    # 2 a place for a suction cup in a heap of parcels, seen from above
    r = np.random.default_rng(12)
    sp = mujoco.MjSpec()
    b = sp.worldbody
    g(b, BX, [0.5, 0.4, 0.01], (0, 0, -0.01), (0.33, 0.37, 0.42, 1))
    for size, pos in (([0.01, 0.34, 0.09], (0.44, 0, 0.09)), ([0.01, 0.34, 0.09], (-0.44, 0, 0.09)), ([0.45, 0.01, 0.09], (0, 0.34, 0.09)), ([0.45, 0.01, 0.09], (0, -0.34, 0.09))):
        g(b, BX, size, pos, (0.20, 0.45, 0.75, 1))
    tops = []
    cols = [(0.72, 0.55, 0.38, 1), (0.80, 0.64, 0.45, 1), (0.62, 0.47, 0.33, 1), (0.93, 0.93, 0.91, 1), (0.95, 0.66, 0.23, 1)]
    for i in range(24):
        a, q_, e = r.uniform(0.05, 0.12), r.uniform(0.04, 0.09), r.uniform(0.02, 0.04)
        x, y = r.uniform(-0.32, 0.32), r.uniform(-0.23, 0.23)
        z = 0.03 + 0.012 * i
        k = g(b, BX, [a, q_, e], (x, y, z), cols[i % 5], quat(rz(r.uniform(0, 3)) @ rx(r.normal() * 0.12) @ ry(r.normal() * 0.12)))
        k.name = f'parcel{i}'
    R = Robot(spec=sp, w=w, h=h, ss=2, fovy=40, amb=0.45)
    R.view((0, 0, 0.1), 1.1, 90, -89.9)
    im = over(R.frame(), (200, 215, 225))
    R.r.enable_segmentation_rendering()
    R.r.update_scene(R.d, R.cam, R.opt)
    seg = R.r.render()[::2, ::2, 0]
    R.r.disable_segmentation_rendering()
    im2, best = im.copy(), (0, None, None)
    names = {mujoco.mj_name2id(R.m, mujoco.mjtObj.mjOBJ_GEOM, f'parcel{i}'): i for i in range(24)}
    for gid, i in names.items():
        m = seg == gid
        if m.sum() < 300:
            continue
        d = cv2.distanceTransform(np.pad(m, 1).astype(np.uint8), cv2.DIST_L2, 5)[1:-1, 1:-1]
        if d.max() + i * 0.8 > best[0]:  # large free place, and high in the heap
            best = (d.max() + i * 0.8, m, d)
    im2 = tint(im, best[1], G255, 0.55)
    im2[edge(best[1], 2)] = 255
    v, u = np.unravel_index(best[2].argmax(), best[2].shape)
    c = from_arr(im2)
    c.circ(u, v, best[2].max(), stroke=WHITE, w=4)
    c.circ(u, v, 9, fill=ACT, stroke=WHITE, w=2.5)
    save('C3_part1_topic5_job_cup.jpg', c.arr())

    # 3 a wet place on the floor, with its box
    way = [(1.25, -0.66, 0.11), (1.40, -0.47, 0.07), (1.58, -0.33, 0.055), (1.76, -0.24, 0.05), (1.93, -0.10, 0.055), (2.08, 0.02, 0.06), (2.24, 0.17, 0.10)]
    spots = [tuple(np.array(p) * (1 - t) + np.array(q_) * t) for p, q_ in zip(way, way[1:]) for t in (0, 0.25, 0.5, 0.75)] + [way[-1]]
    fn = lambda s: flat(s, spots, (0.34, 0.24, 0.16, 1), z=0.0055)
    q = R3(w, h, 50, 2, extra=fn)
    q.look(np.array([0.45, -0.2, 1.0]), np.array([1.65, -0.22, 0.0]))
    im = q.rgb()
    o = R3(w, h, 50, 1, extra=fn)
    o.look(np.array([0.45, -0.2, 1.0]), np.array([1.65, -0.22, 0.0]))
    m = np.isin(o.seg(), np.where(o.m.geom_type == GT.mjGEOM_ELLIPSOID)[0][-len(spots):])
    v, u = np.where(m)
    print('stain: share of its box %.0f%%' % (m.sum() / ((v.max() - v.min() + 1) * (u.max() - u.min() + 1)) * 100))
    im = tint(im, m, O255, 0.6)
    im[edge(m, 1)] = 255
    c = from_arr(im)
    c.rrect(u.min(), v.min(), u.max() - u.min(), v.max() - v.min(), 3, stroke=WHITE, lw=4)
    save('C3_part1_topic5_job_stain.jpg', c.arr())

    # 4 a cable with its middle line
    v_ = M.Views('home', w, h, 2)
    v_.cable(np.random.default_rng(20), (0.3, -1.0, 0.1))
    v_.look(np.array([0.0, -1.0, 0.62]), np.array([1.5, -0.9, 0.12]))
    im, la = v_.picture(), v_.names()
    m = la == M.CABLE
    im = tint(im, edge(m, 3) | m, O255, 0.85)
    c = from_arr(im)
    mid = [v_.d.geom_xpos[i] for i in v_.wire[::3]]
    for p in mid:
        uv = v_.P(p)
        if 0 < uv[0] < w and 0 < uv[1] < h and m[max(0, int(uv[1]) - 4) : int(uv[1]) + 5, max(0, int(uv[0]) - 4) : int(uv[0]) + 5].any():
            c.circ(uv[0], uv[1], 5, fill=WHITE, stroke=INK, w=1.5)
    save('C3_part1_topic5_job_cable.jpg', c.arr())

    # 5 people cut out before a map is made
    def two_people(s):
        person(s, 1.9, 0.35, 2.9, (0.18, 0.44, 0.70, 1), 'p')
        person(s, 2.6, -0.65, -1.2, (0.75, 0.30, 0.25, 1), 'q')

    q = R3(w, h, 58, 2, extra=two_people)
    q.look(np.array([-0.6, -0.4, 1.1]), np.array([2.0, -0.2, 0.95]))
    im = q.rgb()
    o = R3(w, h, 58, 1, extra=two_people)
    o.look(np.array([-0.6, -0.4, 1.1]), np.array([2.0, -0.2, 0.95]))
    m = np.isin(o.seg(), np.where(o.m.geom_group == 2)[0])
    pts = cv2.goodFeaturesToTrack(cv2.cvtColor(im, cv2.COLOR_RGB2GRAY), 170, 0.03, 9).reshape(-1, 2)
    im = tint(im, m, V255, 0.6)
    im[edge(m, 2)] = 255
    c = from_arr(im)
    big_ = cv2.dilate(m.astype(np.uint8), np.ones((9, 9), np.uint8))
    n = [0, 0]
    for x, y in pts:
        on = big_[int(y), int(x)]
        n[on] += 1
        if on:
            c.line([(x - 5, y - 5), (x + 5, y + 5)], ACT, 3)
            c.line([(x - 5, y + 5), (x + 5, y - 5)], ACT, 3)
        else:
            c.circ(x, y, 5, fill=SENSE, stroke=WHITE, w=1.5)
    print('corners kept, cut out', n)
    save('C3_part1_topic5_job_people.jpg', c.arr())

# FIGURE C3_part1_topic5_mask_count.png
#        C3, part 1: "How good is a mask? Count for each name" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_masks_figures.py count
T_ = ['oooooooo', 'oooffffo', 'ffffffff', 'ffccccff', 'ffffffff']  # truth: o = other, f = floor, c = cable
A_ = ['oooooooo', 'oooffffo', 'ffffffff', 'ffccffff', 'fffcffff']  # answer of the network
if do('count'):
    for n, k in (('floor', 'f'), ('cable', 'c'), ('other', 'o')):
        t, a = np.array([[x == k for x in r] for r in T_]), np.array([[x == k for x in r] for r in A_])
        print(n, 'both', (t & a).sum(), 'only truth', (t & ~a).sum(), 'only answer', (a & ~t).sum(), 'IoU', (t & a).sum() / (t | a).sum())
    print('right pixels', sum(x == y for r, s in zip(T_, A_) for x, y in zip(r, s)), 'of 40')
    e, W_ = 66, 1240
    c = Cv(W_, 470, WHITE)
    col = dict(o=(0.42, 0.48, 0.53), f=(0.55, 0.80, 0.64), c=ACT)
    for j, (name, q) in enumerate((('Truth', T_), ('Answer of the network', A_))):
        x0 = 20 + j * 640
        c.text(x0, 44, name, 34, INK, True)
        for i, r in enumerate(q):
            for k, x in enumerate(r):
                wrong = j == 1 and x != T_[i][k]
                c.rrect(x0 + k * (e + 4), 66 + i * (e + 4), e, e, 6, fill=col[x], stroke=INK if wrong else None, lw=6)
    [c.rrect(20 + 240 * i, 428, 34, 34, 5, fill=col[k]) or c.text(64 + 240 * i, 456, t, 31) for i, (k, t) in enumerate((('f', 'floor'), ('c', 'cable'), ('o', 'something else')))]
    c.rrect(842, 428, 34, 34, 5, fill=WHITE, stroke=INK, lw=6)
    c.text(890, 456, 'wrong square', 31)
    save('C3_part1_topic5_mask_count.png', c.arr())

# FIGURE C3_part1_topic5_mask_names.png
#        C3, part 1: "Few names, each with a meaning for the robot" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_masks_figures.py names
if do('names'):
    w, h = 720, 450
    v_ = M.Views('home', w, h, 2)
    v_.cable(np.random.default_rng(3), (0.1, -1.0, 0.0))
    v_.look(np.array([-0.35, -0.75, 0.62]), np.array([1.6, -0.55, 0.30]))
    im, la = v_.picture(), v_.names()
    lab = np.zeros((h, w, 3), np.uint8)
    for k, col in ((0, (140, 204, 163)), (1, (228, 87, 46)), (2, (107, 122, 135))):
        lab[la == k] = col
    # "I do not know": a band where floor and other things meet, and the far floor
    ring = cv2.dilate((la == 2).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool) & cv2.dilate((la == 0).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool) & (la != 1)
    lab[ring] = (242, 169, 58)
    c = Cv(w * 2 + 20, h, WHITE)
    a = c.arr()
    a[:, :w], a[:, w + 20 :] = im, lab
    save('C3_part1_topic5_mask_names.png', a)

# FIGURE C3_part1_topic5_mask_rooms.jpg
#        C3, part 1: "Guess first: more pictures, or more rooms?" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_masks_figures.py rooms
if do('rooms'):
    W_, w, h = 1240, 296, 222
    c = Cv(W_, 990, WHITE)
    a = c.arr()

    def put(room, k, x, y):
        a[y : y + h, x : x + w] = cv2.resize(np.load(PICS + room + '.npz')['im'][k], (w, h), interpolation=cv2.INTER_AREA)

    for i, k in enumerate((0, 3, 8, 11)):
        put('r1', k, i * (w + 18), 46)
    for i, room in enumerate(M.TRAIN):
        put(room, (3, 1, 5, 8, 1, 2, 7, 5)[i], (i % 4) * (w + 18), 340 + (i // 4) * (h + 14))
    for i, room in enumerate(M.NEW):
        pass
    c = from_arr(a)
    c.text(0, 34, 'One room, many pictures', 32, INK, True)
    c.text(0, 328, 'Eight rooms', 32, INK, True)
    save('C3_part1_topic5_mask_rooms.jpg', c.arr()[:812])

# FIGURE C3_part1_topic5_mask_curves.png
#        C3, part 1: "More rooms help more than more pictures" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_masks_figures.py curves
if do('curves'):
    W_, H_ = 1240, 720
    c = Cv(W_, H_, WHITE)
    N_ = (5, 20, 80, 320)
    X_ = lambda i: 150 + i * 235
    Y_ = lambda v: 620 - 530 * v
    iou = lambda kind, n, where: [JOB[f'rooms/{kind}/{n}/{s}'][where]['floor']['iou'] for s in range(8)]
    for v in (0, 0.25, 0.5, 0.75, 1):
        c.line([(90, Y_(v)), (905, Y_(v))], (0.85, 0.87, 0.89), 2)
        c.text(76, Y_(v) + 10, f'{v:g}', 29, GRY, al='r')
    c.text(20, 40, 'IoU of the floor, 1 is perfect', 31, INK, True)
    [c.text(X_(i), 666, str(n), 31, INK, al='c') for i, n in enumerate(N_)]
    c.text(500, 706, 'number of labelled pictures', 30, GRY, al='c')
    last = {}
    for kind, where, col, dash in (('one', 'same', GRY, (12, 9)), ('one', 'new', ACT, None), ('eight', 'new', GREEN, None)):
        md = [float(np.median(iou(kind, n, where))) for n in N_]
        print(kind, where, [round(m, 2) for m in md])
        c.line([(X_(i), Y_(m)) for i, m in enumerate(md)], col, 6 if not dash else 4, dash=dash)
        off = dict(one=-13, eight=13)[kind]
        if where == 'new':
            for i, n in enumerate(N_):
                [c.circ(X_(i) + off, Y_(q), 10, fill=col, stroke=WHITE, w=2.5) for q in iou(kind, n, where)]
        last[kind, where] = Y_(md[-1])
    for (kind, where), col, a, b in ((('one', 'same'), GRY, 'one room,', 'test in the same room'), (('eight', 'new'), GREEN, 'several rooms,', 'test in new rooms'), (('one', 'new'), ACT, 'one room,', 'test in new rooms')):
        y = last[kind, where] + {'same': -10, 'new': 14}[where]
        c.text(914, y - 4 if where == 'same' else y + 6, a, 31, col, True)
        c.text(914, y + 32 if where == 'same' else y + 42, b, 29, col)
    save('C3_part1_topic5_mask_curves.png', c.arr())

# ──────────────── the four figures below need the answers of the networks: C3_part1_masks_training.py examples
SHOW = 4  # the picture of the living room that all of them use (random start 0)
PALE = np.array([[140, 204, 163], [228, 87, 46], [107, 122, 135]], np.uint8)  # floor, cable, something else
if do('trap') or do('help') or do('distance') or do('light'):
    HOME, ANS = np.load(PICS + 'home.npz'), np.load(PICS + 'examples.npz')


def put_in(a, im, x, y, w, h, how=cv2.INTER_NEAREST):
    a[y : y + h, x : x + w] = cv2.resize(im, (w, h), interpolation=how)


# FIGURE C3_part1_topic5_mask_trap.png
#        C3, part 1: "97% right, and no cable" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_masks_figures.py trap
if do('trap'):
    im, la, got = HOME['im'][SHOW], HOME['la'][SHOW], ANS['plain_small'][SHOW]
    print('right pixels in this picture', (got == la).mean(), 'cable pixels', (la == 1).mean(), 'found', ((got == 1) & (la == 1)).sum())
    c = Cv(1280, 366, WHITE)
    a = c.arr()
    for i, q in enumerate((im, PALE[la], PALE[got])):
        put_in(a, q, i * 432, 50, 416, 312, cv2.INTER_AREA if i == 0 else cv2.INTER_NEAREST)
    c = from_arr(a)
    [c.text(i * 432, 34, t, 30, INK, True) for i, t in enumerate(('Picture', 'Truth', 'Answer of the network'))]
    save('C3_part1_topic5_mask_trap.png', c.arr())

# FIGURE C3_part1_topic5_mask_help.png
#        C3, part 1: "What helps against a rare name?" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_masks_figures.py help
if do('help'):
    la = HOME['la'][SHOW]
    c = Cv(1000, 790, WHITE)
    a = c.arr()
    for i, k in enumerate(('plain_small', 'plain_large', 'overlap_small', 'overlap_large')):
        got = ANS[k][SHOW]
        print(k, 'cable IoU in this picture', round(((got == 1) & (la == 1)).sum() / ((got == 1) | (la == 1)).sum(), 2))
        put_in(a, PALE[got][90:240], (i % 2) * 510, 48 + (i // 2) * 300, 490, 230)
    c = from_arr(a)
    for i, t in enumerate(('small picture', 'large picture', 'small + overlap loss', 'large + overlap loss')):
        c.text((i % 2) * 510, 34 + (i // 2) * 300, t, 31, INK, True)
    save('C3_part1_topic5_mask_help.png', c.arr()[:580])

# FIGURE C3_part1_topic5_mask_distance.png
#        C3, part 1: "The number that counts: the free distance" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_masks_figures.py distance
if do('distance'):
    F_, col_ = M.F, np.arange(4, 318, 6)
    ray = np.sqrt(1 + ((col_ - 159.5) / F_) ** 2)  # forward distance -> distance along the direction, the same rule as in C3_part1_masks_training.py

    def ends(la):
        """for some columns, from below: the last floor row, and the free way along this direction on the floor (4 m at most)"""
        rows, d = [], []
        for u in col_:
            k = 240
            while k > 128 and la[k - 1, u] == 0:
                k -= 1
            rows.append(k)
            d.append(M.CAM * F_ / max(1, k - 119.5))
        return np.array(rows), np.minimum(np.array(d) * ray, 4.0)

    im, la = HOME['im'][SHOW], HOME['la'][SHOW]
    rt, dt = ends(la)
    c = Cv(1240, 800, WHITE)
    a = c.arr()
    big_ = cv2.resize(im, (608, 456), interpolation=cv2.INTER_CUBIC)[180:456]
    for j in range(2):
        a[52 : 52 + 276, j * 632 : j * 632 + 608] = big_
    c = from_arr(a)
    for j, k in enumerate(('plain_small', 'overlap_large')):
        r, d = ends(ANS[k][SHOW])
        x0 = j * 632
        c.text(x0, 36, 'Network ' + 'AB'[j], 32, INK, True)
        c.line([(x0 + u * 1.9, 52 + q * 1.9 - 180) for u, q in zip(col_, r)], ACT, 6)
        c.rrect(x0, 344, 608, 452, 12, fill=PBf)
        ox, oy, s = x0 + 304, 780, 104.0
        p = lambda t, q: (ox + s * q * math.sin(t), oy - s * q * math.cos(t))  # t = direction, q = distance along it
        way = np.arctan((col_ - 159.5) / F_)
        poly(c, [(ox, oy)] + [p(t, q) for t, q in zip(way, dt)], GREEN, 0.35)
        [c.line([p(t, qt), p(t, q)], ACT, 5) for t, q, qt in zip(way, d, dt) if q > qt + 0.2]
        [c.circ(*p(t, q), 5, fill=ACT if q > qt + 0.2 else INK) for t, q, qt in zip(way, d, dt)]
        [arc(c, (ox, oy), s * m, 0.7, pi - 0.7, GRY, 2, 0.5) for m in (1, 2, 3, 4)]
        [c.text(ox + s * m * 0.80, oy - s * m * 0.60 + 8, f'{m} m', 26, GRY) for m in (1, 2, 3)]
        c.bot(ox, oy - 6, -pi / 2, 15)
        n = int((d > dt + 0.2).sum())
        print(k, 'directions in this picture', len(col_), 'more than 20 cm too far', n, 'in the results', JOB['summary']['examples'][k]['directions_too_far'])
        assert n == JOB['summary']['examples'][k]['directions_too_far']
    save('C3_part1_topic5_mask_distance.png', c.arr())

# FIGURE C3_part1_topic5_mask_light.png
#        C3, part 1: "From the mask to the action" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_masks_figures.py light
if do('light'):
    c = Cv(1660, 350, WHITE)
    a = c.arr()
    for i, gain in enumerate((1.0, 0.5, 0.25, 0.125)):  # the very pictures that the network has seen
        q, got = ANS[f'input_{gain}'].transpose(1, 2, 0), ANS[f'light_{gain}'][SHOW]
        t = HOME['la'][SHOW] == 0
        print(gain, 'IoU of the floor in this picture', round(((got == 0) & t).sum() / ((got == 0) | t).sum(), 3), 'in the results', round(JOB['summary']['examples'][f'light_{gain}']['floor']['iou'], 3))
        put_in(a, tint(q, got == 0, G255, 0.55), i * 420, 46, 400, 300, cv2.INTER_AREA)
    c = from_arr(a)
    [c.text(i * 420, 34, t, 30, INK, True) for i, t in enumerate(('full light', 'one half', 'one quarter', 'one eighth'))]
    save('C3_part1_topic5_mask_light.png', c.arr())
