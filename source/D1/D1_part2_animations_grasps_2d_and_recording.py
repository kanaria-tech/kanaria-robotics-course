import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path.insert(0, (ROOT + '/webots_exercises/D1_2_hold_it/controllers/hold'))
from D1_shared_table_scene import *
import json, random
import tools as TT

do = do_(sys.argv[1:])
JP = ROOT + '/D1/D1_part2_numbers.json'
J = {}


def dump():
    j = json.load(open(JP)) if os.path.exists(JP) else {}
    j.update(J)
    json.dump(j, open(JP, 'w'), default=float)


POWER = (0.95, 0.66, 0.23)
MID = lambda g: -g.angle - g.arm
ROOM = lambda g: -g.angle - g.arm + 2 * min(g.room, 20)

# FIGURE D1_part2_slide06_topic2_cone.gif
#        D1, part 2, slide 6 "A cone of allowed directions" | topic D1.2 What makes a grasp good | book: Figure 27.2 (page 410)
#        only this one: python3 D1/D1_part2_animations_grasps_2d_and_recording.py cone
if do('cone'):
    W, H = 1240, 560
    fr = []
    N = 72
    for k in range(N):
        ph = 2 * pi * k / N
        an = math.radians(34) * s_(ph)
        c = Cv(W, H)
        for j, (mu, nm) in enumerate(((0.5, 'rubber on wood'), (0.2, 'metal on wet metal'))):
            x0 = j * 632
            al = math.atan(mu)
            panel(c, x0, 608, H, f'Friction {mu}', nm, INK)
            y = 330
            c.rrect(x0 + 30, y, 548, 166, 6, fill=(0.80, 0.68, 0.52) if j == 0 else (0.68, 0.74, 0.80))
            cx = x0 + 304
            slide = 0 if abs(an) <= al else (abs(an) - al) * np.sign(an) * 230
            X_ = cx - slide  # the tip slips away sideways
            poly(c, [(cx, y), (cx - 150 * math.tan(al), y + 150), (cx + 150 * math.tan(al), y + 150)], POWER, 0.85)
            c.line([(cx, y), (cx, y + 165)], GRY, 2, 0.8, [6, 8])
            ok = abs(an) <= al
            col = GRN if ok else ACT
            u = np.array([s_(an), -c_(an)])
            tip = np.array([X_, y])
            a = tip + u * 210
            c.line([tuple(a), tuple(tip + u * 24)], INK, 44)
            c.circ(*(tip + u * 22), 22, fill=INK)
            b_ = tip - u * 150
            c.arrow(*tip, *b_, col, 9, 26)
            c.text(x0 + 584, 46, 'holds' if ok else 'slips', 38, col, True, 'r')
            c.text(x0 + 584, 84, f'cone {math.degrees(al):.0f}°', 29, (0.65, 0.42, 0.02), True, 'r')
            c.text(x0 + 34, 540, f'force {abs(math.degrees(an)):.0f}° from straight', 30, col, True)
        fr.append(c.arr())
    j = int(N * 0.13)
    write_gif(fr[j:] + fr[:j], GIF + 'D1_part2_slide06_topic2_cone.gif', 14, 96, dither='none')

# FIGURE D1_part2_slide07_topic2_anti.gif
#        D1, part 2, slide 7 "Look along the line" | topic D1.2 What makes a grasp good
#        only this one: python3 D1/D1_part2_animations_grasps_2d_and_recording.py anti
if do('anti'):
    # a smooth outline: walk around it, the other finger comes from exactly the opposite side of the line
    t = np.linspace(0, 2 * pi, 1440, endpoint=False)
    rad = 150 + 46 * np.cos(2 * t) + 26 * np.cos(3 * t + 0.6) + 12 * np.cos(5 * t)
    Q = np.stack([rad * np.cos(t) * 1.25, rad * np.sin(t) * 0.92], 1)
    d = np.roll(Q, -1, 0) - Q
    Nn = np.stack([-d[:, 1], d[:, 0]], 1)
    Nn /= np.linalg.norm(Nn, axis=1)[:, None]
    al = math.atan(0.5)
    W, H = 1240, 620
    cx, cy = 430, 322
    px = lambda p: (cx + p[0], cy - p[1])
    state = []
    ln = len(Q)
    # pairs: for a, the partner b where the line between them is closest to both normals within the opening
    fr = []
    good = np.zeros(ln, bool)
    part = np.zeros(ln, int)
    ang = np.zeros((ln, 2))
    for i in range(ln):
        # ray along the inward normal
        o = Q[i]
        u = Nn[i]
        A = Q
        B = np.roll(Q, -1, 0)
        e = B - A
        det = u[0] * e[:, 1] - u[1] * e[:, 0]
        s = ((A[:, 0] - o[0]) * e[:, 1] - (A[:, 1] - o[1]) * e[:, 0]) / np.where(np.abs(det) < 1e-9, 1e9, det)
        k = ((A[:, 0] - o[0]) * u[1] - (A[:, 1] - o[1]) * u[0]) / np.where(np.abs(det) < 1e-9, 1e9, det)
        ok = (s > 5) & (k >= 0) & (k < 1)
        b = int(np.where(ok, s, 1e9).argmin())
        part[i] = b
        a2 = math.acos(np.clip(-(Nn[b] @ u), -1, 1))
        ang[i] = (0, a2)
        good[i] = a2 < al
    print('share good', good.mean())
    J['anti'] = float(good.mean())
    dump()
    N = 96
    for k in range(N):
        i = int(k * ln / N)
        b = part[i]
        ok = good[i]
        col = GRN if ok else ACT
        c = Cv(W, H)
        c.rrect(1, 1, 858, H - 2, 18, fill=LT)
        poly(c, [px(q) for q in Q], (0.80, 0.84, 0.88))
        for m in range(0, i + 1, 3):
            c.line([px(Q[m]), px(Q[min(m + 3, ln - 1)])], GRN if good[m] else ACT, 7, 0.9)
        for q, nn in ((Q[i], Nn[i]), (Q[b], Nn[b])):
            for sg in (1,):
                L = 120
                R1 = np.array(rot(nn, al))
                R2 = np.array(rot(nn, -al))
                poly(c, [px(q), px(q + R1 * L / c_(al)), px(q + R2 * L / c_(al))], POWER, 0.45)
        c.line([px(Q[i]), px(Q[b])], col, 6)
        u = (Q[b] - Q[i]) / np.linalg.norm(Q[b] - Q[i])
        for q, sg in ((Q[i], -1), (Q[b], 1)):
            e1 = q + u * sg * 8
            e2 = q + u * sg * 78
            c.line([px(e1), px(e2)], INK, 30)
            c.circ(*px(q + u * sg * 14), 15, fill=SENSE)
        c.text(24, 48, 'friction 0.5: cone of 27°', 30, (0.65, 0.42, 0.02), True)
        c.text(890, 60, 'This finger', 30, GRY)
        c.text(890, 110, '0° crooked', 40, INK, True)
        c.text(890, 180, 'The other finger', 30, GRY)
        c.text(890, 230, f'{math.degrees(ang[i][1]):.0f}° crooked', 40, col, True)
        c.text(890, 330, 'The line is inside' if ok else 'The line leaves', 34, col, True)
        c.text(890, 372, 'both cones: it holds' if ok else 'one cone: it slips out', 34, col, True)
        c.text(890, 520, 'Share of the outline', 28, GRY)
        c.text(890, 556, f'that works: {100*good.mean():.0f}%', 32, INK, True)
        fr.append(c.arr())
    j = [k for k in range(N) if good[int(k * ln / N)]][-1]
    write_gif([fr[-1]] * 8 + fr, GIF + 'D1_part2_slide07_topic2_anti.gif', 9, 96, dither='none')

# FIGURE D1_part2_slide11_topic2_sample.gif
#        D1, part 2, slide 11 "Guess four hundred, keep the best" | topic D1.2 What makes a grasp good | book: Figure 27.6 (page 413)
#        only this one: python3 D1/D1_part2_animations_grasps_2d_and_recording.py sample
if do('sample'):
    W, H = 1240, 480
    ids = (2, 3, 4)
    nm = ('hammer', 'angle iron', 'slice of cake')
    fr = []
    C = [TT.candidates(TT.THINGS[i][3], TT.THINGS[i][4], 400, i) for i in ids]
    Sc = [np.array([ROOM(g) for g in c_]) for c_ in C]  # the rule of the slides: crooked, arm and room
    k_ = 1.62
    ctr = [(-6, 0), (15, 15), (-20, 0)]

    def frame(n, phase):
        c = Cv(W, H)
        for j, i in enumerate(ids):
            x0 = j * 418
            c.rrect(x0 + 1, 1, 400, H - 2, 18, fill=LT)
            o = TT.THINGS[i][3]
            px = lambda p: (x0 + 200 + k_ * (p[0] - ctr[j][0]), 245 - k_ * (p[1] - ctr[j][1]))
            poly(c, [px(p) for p in o], (0.80, 0.84, 0.88))
            m = TT.THINGS[i][4]
            q = C[j]
            sc = Sc[j]
            if phase < 2:
                for g_, v in list(zip(q, sc))[:n]:
                    s = float(np.clip(1 + (v - 30) / 90, 0, 1))
                    c.line([px(g_.a), px(g_.b)], rg(s), 2.2, 0.75 if phase == 0 else 0.10)
            if phase >= 1:
                g_ = q[int(sc.argmax())]
                a, b = px(g_.a), px(g_.b)
                c.line([a, b], GRN, 8)
                for s in (-1, 1):
                    r_ = s * (g_.width / 2 + 9)
                    e = (g_.x + r_ * c_(g_.turn), g_.y + r_ * s_(g_.turn))
                    t = (-s_(g_.turn), c_(g_.turn))
                    c.line([px((e[0] - 7 * t[0], e[1] - 7 * t[1])), px((e[0] + 7 * t[0], e[1] + 7 * t[1]))], SENSE, 18)
                c.text(x0 + 24, H - 62, f'{g_.angle:.0f}° crooked', 30, INK, True)
                c.text(x0 + 24, H - 24, f'arm {g_.arm:.0f} mm, room {g_.room:.0f} mm', 30, INK, True)
                print(nm[j], round(g_.angle, 1), round(g_.arm, 1), round(g_.room, 1), round(float(sc.max()), 1))
            c.circ(*px(m), 9, fill=INK, stroke=WHITE, w=3)
            c.text(x0 + 24, 48, nm[j], 34, INK, True)
            c.text(x0 + 24, 86, f'{n} tries' if phase == 0 else 'the best of 400', 29, GRY)
        return c.arr()

    def rg(s):
        a, b, m = np.array([0.89, 0.34, 0.18]), np.array([0.18, 0.62, 0.36]), np.array([0.95, 0.66, 0.23])
        v = a + (m - a) * 2 * s if s < 0.5 else m + (b - m) * (2 * s - 1)
        return tuple(v)

    for n in np.unique(np.round(np.geomspace(1, 400, 42)).astype(int)):
        fr.append(frame(int(n), 0))
    fr += [fr[-1]] * 8
    e = frame(400, 1)
    write_gif([e] * 22 + fr, GIF + 'D1_part2_slide11_topic2_sample.gif', 10, 128, dither='none')

# FIGURE D1_part2_slide09_topic2_hammer.gif
#        D1, part 2, slide 9 "Find the heavy middle" | topic D1.2 What makes a grasp good | book: Figure 27.4 (page 411)
#        only this one: python3 D1/D1_part2_animations_grasps_2d_and_recording.py hammer
if do('hammer'):
    A = [cv2.imread(f'{ROOT}/D1/rec2b/{i:03d}.jpg')[..., ::-1] for i in range(30)]
    B = [cv2.imread(f'{ROOT}/D1/rec2/{i:03d}.jpg')[..., ::-1] for i in range(30)]
    fr = []
    x0, x1, y0, y1 = 985, 1490, 228, 628
    for a, b in zip(A, B):
        c = Cv(1240, 560)
        x = c.arr()
        w = 608
        h = int(w * (y1 - y0) / (x1 - x0))
        x[78 : 78 + h, 0:w] = cv2.resize(a[y0:y1, x0:x1], (w, h), interpolation=cv2.INTER_AREA)
        x[78 : 78 + h, 632:1240] = cv2.resize(b[y0:y1, x0:x1], (w, h), interpolation=cv2.INTER_AREA)
        c = from_arr(x)
        c.text(0, 46, '102 mm from the heavy middle', 34, ACT, True)
        c.text(632, 46, '13 mm from the heavy middle', 34, GRN, True)
        fr.append(c.arr())
    write_gif([fr[-6]] * 10 + fr[:26] + [fr[25]] * 4, GIF + 'D1_part2_slide09_topic2_hammer.gif', 8, 160)

# FIGURE D1_part2_slide30_simulation_ex2.gif
#        D1, part 2, slide 30 "This week in simulation: hold it" | Exercise and summary | book: Figure 27.13 (page 420)
#        only this one: python3 D1/D1_part2_animations_grasps_2d_and_recording.py ex
if do('ex'):
    import glob

    fr = [cv2.resize(cv2.imread(f)[:, :, ::-1], (1200, 586), interpolation=cv2.INTER_AREA) for f in sorted(glob.glob((ROOT + '/D1/rec2/*.jpg')))]
    write_gif([fr[16]] * 8 + fr, GIF + 'D1_part2_slide30_simulation_ex2.gif', 10, 160)
