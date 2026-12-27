"""Figures and animations made for the new version of lecture E2 (December 2026).

    export DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib        (only on a Mac on which cairo is not found)
    .venv/bin/python E2/E2_figures_december.py                 all, about 40 seconds
    .venv/bin/python E2/E2_figures_december.py lanes react     only these parts"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json
from E2_drawing_helpers import *
import E2_exercise_without_webots as fast
from E2_people_models import one_meeting

D = do_(sys.argv[1:])
PIC = ROOT + '/pictures/'


def save(c, name):
    cv2.imwrite(PIC + name, c.arr()[..., ::-1])
    print(name)


# FIGURE E2_topic2_discomfort.png
#        E2.2, "How unpleasant is the cart right now?": the same cart in front of a person, two distances, two speeds
if D('discomfort'):
    N = json.load(open(ROOT + '/E2/E2_numbers_d.json'))['disc']
    W, H, sc = 1240, 860, 245
    c = Cv(W, H, WHITE)
    rows_ = [(0.4, 0.8), (0.4, 0.4), (0.8, 0.8)]
    for j, (gap, v) in enumerate(rows_):
        y0 = j * 290
        c.rrect(0, y0, W, 278, 18, fill=FLOOR)
        px, py = 150, y0 + 130
        room = 1.04
        q = np.zeros((139, 620))
        yy, xx = np.mgrid[0:278:2, 0:1240:2]
        d = np.maximum(0, np.hypot((xx - px) / sc, (yy + y0 - py) / sc) - 0.25)
        q = np.where(xx > px, np.maximum(0, 1 - d / room), np.maximum(0, 1 - d / 0.8)) * (xx < 860)
        heat(c, q, 0, y0, W, 278, ACT, 1, 0.55)
        person(c, px, py, 0, sc, THINK, step=1.2)
        xc = px + (0.25 + gap + 0.25) * sc
        cart(c, xc, py, pi, sc)
        a, b = px + 0.25 * sc, xc - 0.25 * sc
        c.line([(a, py + 74), (a, py + 104)], INK, 4)
        c.line([(b, py + 74), (b, py + 104)], INK, 4)
        c.arrow((a + b) / 2, py + 89, b - 3, py + 89, INK, 4, 13)
        c.arrow((a + b) / 2, py + 89, a + 3, py + 89, INK, 4, 13)
        c.text((a + b) / 2, py + 138, f'gap {gap*100:.0f} cm', 34, INK, True, 'c')
        c.arrow(xc + 92 + 170 * v, py, xc + 84, py, ACT, 9, 24)
        c.text(xc + 88, py - 32, f'{v} m/s', 34, ACT, True)
        val = N[f'{gap} m front {v} m/s']
        c.text(W - 40, py - 2, f'{val:.2f}', 84, ACT if val > 0.7 else INK, True, 'r')
        c.text(W - 40, py + 52, 'discomfort', 32, GRY, False, 'r')
    save(c, 'E2_topic2_discomfort.png')

# FIGURE E2_topic2_lanes_question.png, E2_topic2_lanes_result.png
#        E2.2, "Four values of POLITE" (question) and "A little politeness is cheap" (result). The runs are those of the exercise
if D('lanes'):
    sys.argv = [sys.argv[0], 'only_the_function']  # the other script must not draw its own figures
    from E2_animations_space_and_prediction import corridor

    tx = [('p0', dict(polite=0), 'POLITE = 0'), ('p1', dict(polite=1), 'POLITE = 1'), ('p10', dict(polite=10), 'POLITE = 10'), ('ask', dict(polite=10, ask=True), 'POLITE = 10, and it asks')]
    for result in (0, 1):
        W, sc = 1240, 42
        H = 4 * 216
        c = Cv(W, H, WHITE)
        for j, (k, kw, t) in enumerate(tx):
            l = []
            r = fast.run(**{'ann': 8, **kw}, log=l)
            y0 = j * 216 + 58
            stop = k == 'p10'
            ii = len(l) - 1 if (stop and result) else min(range(len(l)), key=lambda q: abs(l[q][1] - 17.6)) if not stop else len(l) - 1
            if not result:
                ii = 0
            corridor(c, y0, sc, -0.8, W, l, ii, trail=bool(result), dots=False)
            if result:
                c.line([((q[1] + 0.8) * sc, y0 + 1.7 * sc - q[2] * sc) for q in l[::4]], ACT, 6, 0.85)
                if stop:
                    cart(c, (l[-1][1] + 0.8) * sc, y0 + 1.7 * sc - l[-1][2] * sc, l[-1][3], sc)
            c.rrect(0, y0 - 58, W, 46, 1, fill=WHITE)
            c.text(6, y0 - 22, t, 31, INK, True)
            if result:
                bad = r['x'] < 27 or r['c'] < 5
                c.text(W - 6, y0 - 22, f"{r['c']:.1f} points     " + (f"{r['t']:.1f} s" if r['x'] > 27 else 'does not arrive'), 31, ACT if bad else GRN, True, 'r')
            else:
                c.text(W - 6, y0 - 22, 'your guess?', 31, THINK, True, 'r')
        save(c, ('E2_topic2_lanes_question.png', 'E2_topic2_lanes_result.png')[result])

# FIGURE E2_topic2_people_react.gif
#        E2.2, "The way of the robot changes the way of the person": the same person meets three carts (E2_people_models.py)
if D('react'):
    W, H, sc = 1240, 860, 118
    kinds = [('straight', 'The cart keeps its line', AM), ('early', 'The cart moves aside early', SENSE), ('unsure', 'The cart changes its mind', ACT)]
    R = {k: one_meeting(k) for k, *_ in kinds}
    n = max(len(r['log']) for r in R.values())
    fr = []
    for f in list(range(0, n, 7)) + [n - 1]:
        c = Cv(W, H, WHITE)
        for j, (k, t, col) in enumerate(kinds):
            L = R[k]['log']
            i = min(f, len(L) - 1)
            y0 = j * 290
            c.rrect(0, y0, W, 278, 18, fill=FLOOR)
            c.c.save()
            c.c.rectangle(0, y0, W, 278)
            c.c.clip()
            X = lambda x, y: (70 + x * sc, y0 + 160 - y * sc * 0.88)
            c.line([X(-1, 1.25), X(11, 1.25)], WOOD, 8)
            c.line([X(-1, -1.25), X(11, -1.25)], WOOD, 8)
            c.line([X(q[1], q[2]) for q in L[: i + 1]] + [X(L[i][1], L[i][2])], ACT, 6, 0.8)
            c.line([X(q[3], q[4]) for q in L[: i + 1]] + [X(L[i][3], L[i][4])], THINK, 7, 0.8)
            q, q0 = L[i], L[max(0, i - 6)]
            moving = math.hypot(q[3] - q0[3], q[4] - q0[4]) > 0.02
            th = math.atan2(q[4] - q0[4], q[3] - q0[3]) if moving else pi
            person(c, *X(q[3], q[4]), th, sc, THINK, step=(q[3] + abs(q[4])) * 5 if moving else 0)
            cart(c, *X(q[1], q[2]), math.atan2(q[2] - q0[2], max(q[1] - q0[1], 0.02)) * 0.8, sc)
            c.c.restore()
            c.rrect(10, y0 + 8, 440, 46, 10, fill=WHITE, a=0.94)
            c.text(24, y0 + 42, t, 32, col, True)
            if i >= len(L) - 1:
                s_ = f"person: {R[k]['side']*100:.0f} cm to the side" + (f", {R[k]['lost']:.1f} s lost" if R[k]['lost'] > 0.2 else '')
                c.rrect(W - 610, y0 + 8, 600, 46, 10, fill=WHITE, a=0.94)
                c.text(W - 24, y0 + 42, s_, 32, THINK, True, 'r')
        fr.append(c.arr())
    fr = [fr[-1]] + fr  # the first frame shows the complete ways
    write_gif(fr, GIF + 'E2_topic2_people_react.gif', 14, 128, 'none', hold_last=30)

# FIGURE E2_topic6_pairs.png
#        E2.6, "Twelve people, two versions": invented answers, one line per person
if D('pairs'):
    N = json.load(open(ROOT + '/E2/E2_numbers_d.json'))['twelve']
    W, H = 1240, 860
    c = Cv(W, H, WHITE)
    c.rrect(0, 0, W, H, 18, fill=LT)
    xl, xr = 330, 820
    y = lambda v: 760 - (v - 1) * 100
    for v in range(1, 8):
        c.line([(130, y(v)), (1010, y(v))], (0.83, 0.86, 0.89), 2)
        c.text(108, y(v) + 12, str(v), 34, GRY, True, 'r')
    c.text(40, 60, 'I knew where the cart was going (1: no, 7: yes)', 32, INK, True)
    from collections import Counter

    for (a, b), m in sorted(Counter(zip(N['B'], N['A'])).items(), key=lambda q: q[0][1] - q[0][0]):
        col = GRN if b > a else ACT if b < a else GRY
        for q in range(m):
            o = (q - (m - 1) / 2) * 11
            c.line([(xl, y(a) + o), (xr, y(b) + o)], col, 6, 0.9)
    for x, vals in ((xl, N['B']), (xr, N['A'])):
        for v, m in Counter(vals).items():
            c.circ(x, y(v), 15 + 4 * m, fill=THINK)
            c.text(x, y(v) + 11, str(m), 30, WHITE, True, 'c')
    c.text(xl, 830, 'late arrow', 34, INK, True, 'c')
    c.text(xr, 830, 'early arrow', 34, INK, True, 'c')
    for i, (t, col) in enumerate([(f"{N['better']} higher", GRN), (f"{N['same']} the same", GRY), (f"{N['worse']} lower", ACT)]):
        c.line([(1040, 330 + i * 80), (1080, 330 + i * 80)], col, 8)
        c.text(1092, 341 + i * 80, t, 28, col, True)
    save(c, 'E2_topic6_pairs.png')

# FIGURE E2_topic5_arm_seven.png
#        E2.5, "Seven motions, one small stick": the rendered arm (E2_slide40_topic5_arm.png) with a drawing of the seven motions
if D('seven'):
    import cairocffi as cairo

    W, H = 1300, 800
    c = Cv(W, H, WHITE)
    k = c.c
    k.set_source_surface(cairo.ImageSurface.create_from_png(ROOT + '/pictures/' + 'E2_slide40_topic5_arm.png'), 0, 0)
    k.paint()
    c.rrect(948, 16, 340, 474, 18, fill=LT)
    ox, oy = 1106, 218
    # the gripper: palm, two fingers
    c.rrect(ox - 58, oy - 34, 26, 68, 6, fill=INK)
    for q in (-1, 1):
        c.rrect(ox - 34, oy + q * 27 - 7, 46, 14, 4, fill=INK)
        c.arrow(ox + 2, oy + q * 58, ox + 2, oy + q * 40, ACT, 6, 14)
    for dx, dy, r in ((1, 0, 84), (0, -1, 84), (-0.66, 0.75, 92)):  # forward, up, to the side
        x0, y0 = ox + dx * 40, oy + dy * (92 if dy < 0 else 64)
        x1, y1 = x0 + dx * r, y0 + dy * r
        c.arrow(x0, y0, x1, y1, SENSE, 9, 24)
        # an open ring around the arrow: turning around this axis
        mx, my, th = x0 + dx * r * 0.42, y0 + dy * r * 0.42, math.atan2(dy, dx)
        pts = [(mx + 9 * math.cos(a) * math.cos(th) - 30 * math.sin(a) * math.sin(th), my + 9 * math.cos(a) * math.sin(th) + 30 * math.sin(a) * math.cos(th)) for a in np.linspace(0.5, 5.5, 40)]
        c.line(pts, THINK, 5)
        c.arrow(*pts[-3], *pts[-1], THINK, 5, 15)
    for i, (t, col) in enumerate((('3 directions', SENSE), ('3 turns', THINK), ('open and close', ACT))):
        c.rrect(974, 382 + i * 36 - 20, 22, 22, 4, fill=col)
        c.text(1008, 382 + i * 36, t, 29, INK, True)
    save(c, 'E2_topic5_arm_seven.png')
