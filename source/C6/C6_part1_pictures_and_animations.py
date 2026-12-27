"""New pictures and animations of the lecture C6_1. All of them:

    .venv/bin/python C6/C6_part1_pictures_and_animations.py            (macOS: export DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib)
    .venv/bin/python C6/C6_part1_pictures_and_animations.py clocks     only one of them

The older ones (three robots, one tick after the other, topic openers, exercise) are in C6_part1_animations_layers_and_behaviour_trees.py
and C6_shared_opener_animations_part1_and_recordings.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, pickle, random, subprocess, tempfile

from canvas2d import *
import C6_part1_latency_simulation as la

do = do_(sys.argv[1:])
DAMB = (0.62, 0.38, 0.03)  # amber for text on a light ground
BAD = (0.75, 0.22, 0.17)


def png(c, name):
    im = c.arr()
    cv2.imwrite(AS + name, im[..., ::-1], [cv2.IMWRITE_PNG_COMPRESSION, 9])
    print(name, im.shape[1], 'x', im.shape[0])


def person(c, x, y, r=20, col=AMB, a=1):
    c.circ(x, y, r, fill=col, a=a)
    c.circ(x, y, r * 0.55, fill=INK, a=a)


def base(W, H, bg=LT):
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=bg)
    return c


# ------------------------------------------------------------------ the robot of today
if do('robot'):
    W, H = 1240, 700
    c = base(W, H)
    x, y, r = 620, 350, 190
    for i in range(-7, 8):
        a = i * 0.11
        c.line([(x + 60 * c_(a), y + 60 * s_(a)), (x + 560 * c_(a), y + 560 * s_(a))], SENSE, 3, 0.16)
    for sd in (-1, 1):
        c.rrect(x - 75, y + sd * r * 0.98 - 24, 150, 48, 14, fill=ACT)
    c.circ(x, y, r, fill=INK)
    k = c.c
    k.new_sub_path()
    k.arc(x, y, r + 12, -0.75, 0.75)
    c.col(SENSE)
    k.set_line_width(20)
    k.stroke()
    c.circ(x + 60, y, 48, fill=WHITE)
    c.circ(x + 60, y, 30, fill=SENSE)
    c.rrect(x - 150, y - 55, 82, 110, 10, fill=AMB)
    c.rrect(x - 48, y - 118, 70, 58, 8, fill=(0.62, 0.58, 0.88))
    c.rrect(x - 48, y + 62, 70, 58, 8, fill=(0.35, 0.75, 0.77))
    lab = [
        ((x + 60, y - 48), (820, 92), 'Laser scanner', '10 scans per second', SENSE, 'l'),
        ((x + r + 14, y + 90), (930, 480), 'Bumper', 'feels contact', SENSE, 'l'),
        ((x - 12, y - 118), (420, 92), 'Computer', 'all programs of today', THINK, 'r'),
        ((x - 150, y), (330, 340), 'Battery', '', DAMB, 'r'),
        ((x - 48, y + 100), (330, 600), 'Gyroscope', 'how fast do we turn?', SENSE, 'r'),
        ((x + 40, y + r + 20), (690, 630), 'Two driven wheels', '1 metre per second', ACT, 'l'),
    ]
    for p, q, t, s, col, al in lab:
        c.line([p, (q[0] + (-12 if al == 'l' else 12), q[1] - 10)], GRY, 3)
        c.text(q[0], q[1], t, 38, col, True, al)
        c.text(q[0], q[1] + 38, s, 34, GRY, False, al)
    png(c, 'C6_part1_opening_robot.png')

# ------------------------------------------------------------------ 2 seconds of thinking, 2.8 metres of walking
if do('think'):
    W, H = 1240, 620
    sc = 178.0  # pixels per metre
    fr = []
    N = 50
    v = 1.4

    def draw(t):
        """t < 0: takes the picture. 0..2 s: plans. later: drives"""
        c = base(W, H)
        tt = max(0, min(t, 2.0))
        c.text(28, 54, 'Takes a picture' if t < 0 else ('Computes a plan' if t < 2 else 'Drives after the plan'), 40, THINK if t >= 0 else SENSE, True)
        c.text(1212, 54, f'{tt:.1f} s', 40, GRY, True, 'r')
        c.rrect(28, 90, 1184, 330, 6, fill=WHITE)
        c.line([(28, 90), (1212, 90)], INK, 8)
        c.line([(28, 420), (1212, 420)], INK, 8)
        x0, y0 = 640, 190
        X = lambda q: x0 + q * sc
        # the plan: drives past the place where the person was
        c.bot(120, 330, 0, 44)
        if t >= 0:
            person(c, X(0), y0, 36, a=0.35)
            c.text(X(0), y0 + 78, 'in the picture', 32, GRY, False, 'c')
        if t >= 2:
            c.line([(170, 330), (760, 330), (950, 190), (1190, 190)], THINK, 6, 0.8, dash=[16, 14])
        px = X(v * tt)
        person(c, px, y0, 36)
        if t > 0.35:
            c.text(px, y0 - 50, 'now', 34, INK, True, 'c')
            c.arrow(X(0) + 42, 480, max(px, X(0) + 60), 480, ACT, 6, 20)
            c.line([(X(0), 462), (X(0), 498)], ACT, 5)
            c.text((X(0) + max(px, X(0) + 60)) / 2, 540, f'{v*tt:.1f} m', 42, ACT, True, 'c')
        c.text(28, 590, 'The person walks 1.4 metres in every second.', 34, INK)
        return c.arr()

    fr = [draw(-1)] * 12 + [draw(2.0 * i / N) for i in range(N)] + [draw(2.0)] * 14
    write_gif(fr, GIF + 'C6_part1_topic1_thinking_and_walking.gif', 14, 64, dither='none', hold_last=20)

# ------------------------------------------------------------------ one second, three clocks
if do('clocks'):
    W, H = 1240, 660
    x0, x1 = 400, 1205
    N = 1000
    v = u = I = 0.55
    I = 0.55
    ref, act = [], []
    v = 0.55 + 0.25 * s_(0)
    for i in range(N):
        t = i / 1000
        m = i // 50 * 50 / 1000
        r = 0.55 + 0.25 * s_(2 * pi * 0.8 * m)
        ref.append(r)
        if i % 10 == 0:  # the wheel program: 100 times per second
            e = r - v
            I += e * 0.01 * 14
            u = I + 4 * e
        load = 0.62 if 0.560 < t < 0.600 else 0.0  # door sill
        v += 0.001 * 14 * (u - v - load)
        act.append(v)
    print('largest dip after the sill: %.2f m/s, back within 0.03 after %d ms' % (max(ref[i] - act[i] for i in range(560, 700)), next(i for i in range(620, 1000) if abs(ref[i] - act[i]) < 0.03) - 560))
    Y = [(165, 'Where to?', '1 per second', THINK), (360, 'Which way round?', '20 per second', SENSE), (555, 'Turn the wheels', '100 per second', ACT)]
    fr = []
    for k in range(101):
        n = min(N, k * 10)
        c = base(W, H)
        X = lambda i: x0 + (x1 - x0) * i / N
        c.text(28, 52, 'One second in a delivery robot', 40, INK, True)
        c.text(x1, 52, f'{n} ms', 40, GRY, True, 'r')
        for (y, a, b, col), cnt in zip(Y, (1, min(20, n // 50 + 1), min(100, n // 10 + 1))):
            c.rrect(24, y - 86, 1192, 180, 12, fill=WHITE)
            c.text(44, y - 36, a, 38, col, True)
            c.text(44, y + 6, b, 34, GRY)
            c.text(44, y + 74, f'{cnt}', 52, col, True)
        c.circ(X(0) + 6, 165, 12, fill=THINK)
        c.text(X(0) + 34, 178, 'Room 202, along the left corridor', 38, THINK, True)
        f = lambda q, y: y + 74 - (q - 0.12) * 190
        pts = []
        for i in range(0, n + 1, 50):
            j = min(i, N - 1)
            pts += [(X(i), f(ref[j], Y[1][0])), (X(min(i + 50, n)), f(ref[j], Y[1][0]))]
        if len(pts) > 1:
            c.line(pts, SENSE, 5)
        [c.circ(X(i), f(ref[i], Y[1][0]), 7, fill=SENSE) for i in range(0, min(n, N - 1) + 1, 50)]
        c.text(X(0) + 10, Y[1][0] + 76, 'wanted speed', 34, SENSE)
        if n > 2:
            c.line([(X(i), f(act[i], Y[2][0])) for i in range(0, n, 2)], ACT, 6)
        c.text(X(0) + 10, Y[2][0] + 76, 'real speed', 34, ACT)
        if n >= 560:
            c.text(X(560) + 14, Y[2][0] - 50, 'door sill', 34, INK, True)
            c.line([(X(560), Y[2][0] - 78), (X(560), Y[2][0] + 86)], INK, 3, dash=[8, 8])
        c.line([(X(n), 84), (X(n), 646)], GRY, 2)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C6_part1_topic1_three_clocks.gif', 14, 64, dither='none', hold_last=24)

# ------------------------------------------------------------------ state machine with one token
if do('machine'):
    W, H = 1240, 700
    P = {
        'drive': (190, 130, 'Drive to room'),
        'knock': (640, 130, 'Knock and wait'),
        'give': (1080, 130, 'Hand over'),
        'note': (640, 345, 'Leave a note'),
        'next': (640, 560, 'Room done'),
        'home': (190, 560, 'Drive home'),
    }
    E = {
        ('drive', 'knock'): ('arrived', (415, 66), 'c'),
        ('knock', 'give'): ('door opens', (860, 66), 'c'),
        ('knock', 'note'): ('10 s, no answer', (664, 250), 'l'),
        ('give', 'next'): ('done', (905, 370), 'l'),
        ('note', 'next'): ('done', (664, 442), 'l'),
        ('next', 'drive'): ('another room', (330, 330), 'r'),
        ('next', 'home'): ('no more rooms', (415, 640), 'c'),
    }
    walk = [('drive', 'knock'), ('knock', 'give'), ('give', 'next'), ('next', 'drive'), ('drive', 'knock'), ('knock', 'note'), ('note', 'next'), ('next', 'home')]
    ROOM = [201, 201, 201, 201, 202, 202, 202, 202]
    BW, BH = 280, 84

    def ends(a, b):
        (x1, y1, _), (x2, y2, _) = P[a], P[b]
        d = math.dist((x1, y1), (x2, y2))
        ux, uy = (x2 - x1) / d, (y2 - y1) / d

        def cut(ux, uy):
            return min((BW / 2 + 8) / abs(ux) if ux else 1e9, (BH / 2 + 8) / abs(uy) if uy else 1e9)

        m = cut(ux, uy)
        return (x1 + ux * m, y1 + uy * m), (x2 - ux * m, y2 - uy * m)

    def draw(state, edge=None, u=0, room=201, words=True):
        c = base(W, H)
        for e, (t, q, al) in E.items():
            a, b = ends(*e)
            on = e == edge
            c.arrow(*a, *b, ACT if on else GRY, 7 if on else 4, 24)
            c.text(*q, t, 36, ACT if on else GRY, on, al)
        for k, (x, y, t) in P.items():
            on = k == state and edge is None
            c.rrect(x - BW / 2, y - BH / 2, BW, BH, 42, fill=ACT if on else WHITE, stroke=ACT if on else LINE, lw=4)
            c.text(x, y + 13, t, 38, WHITE if on else INK, True, 'c')
        if edge:
            a, b = ends(*edge)
            c.circ(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, 17, fill=ACT)
        c.text(28, 676, f'Room {room}' if state != 'home' or edge else 'All rooms done', 38, INK, True)
        return c.arr()

    fr = []
    for (a, b), rm in zip(walk, ROOM):
        fr += [draw(a, room=rm)] * 6 + [draw(a, (a, b), k / 5, rm) for k in range(6)]
    fr += [draw('home', room=202)] * 4
    # the first picture shows the interesting moment: nobody opens
    shift = 5 * 12 + 6
    fr = fr[shift + 2 :] + fr[: shift + 2]
    write_gif(fr, GIF + 'C6_part1_topic2_state_machine.gif', 9, 64, dither='none')

# ------------------------------------------------------------------ more faults: more arrows
FC = [AMB, THINK, ACT]
if do('arrows'):
    W, H = 1240, 700
    ST = ['drive', 'knock', 'wait', 'hand over', 'next room', 'go home']
    Ce = (440, 330)
    ps = [(Ce[0] + 320 * c_(-pi / 2 + i * pi / 3), Ce[1] + 205 * s_(-pi / 2 + i * pi / 3) - 20) for i in range(6)]
    Fp = [(160, 640, 'charge'), (440, 640, 'stop, call'), (720, 640, 'stand still')]
    NAME = ['battery low', 'laser silent', 'stop button']

    def draw(nf, u):
        c = base(W, H)
        for f in range(3):
            a = 1 if f < nf else (u if f == nf else 0)
            for i, p in enumerate(ps):
                if a * 6 > i:
                    c.line([p, (Fp[f][0], Fp[f][1] - 32)], FC[f], 5, 0.7)
        for i in range(6):
            a, b = ps[i], ps[(i + 1) % 6]
            d = math.dist(a, b)
            ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
            m = min(105 / abs(ux) if abs(ux) > 1e-6 else 1e9, 44 / abs(uy) if abs(uy) > 1e-6 else 1e9)
            c.arrow(a[0] + ux * m, a[1] + uy * m, b[0] - ux * m, b[1] - uy * m, INK, 5, 20)
        for i, p in enumerate(ps):
            c.rrect(p[0] - 98, p[1] - 35, 196, 70, 35, fill=SENSE)
            c.text(p[0], p[1] + 12, ST[i], 36, WHITE, True, 'c')
        for f in range(3):
            if f < nf or (f == nf and u > 0.1):
                x, y, t = Fp[f]
                c.rrect(x - 110, y - 35, 220, 70, 35, fill=FC[f])
                c.text(x, y + 12, t, 36, INK if f == 0 else WHITE, True, 'c')
        extra = 6 * nf + (int(6 * u + 0.01) if nf < 3 else 0)
        c.text(1010, 110, str(6 + extra), 120, INK, True, 'c')
        c.text(1010, 158, 'arrows', 40, INK, True, 'c')
        c.text(870, 250, '6 for the work', 36, GRY)
        for f in range(3):
            n = 6 if f < nf else (int(6 * u + 0.01) if f == nf else 0)
            if n:
                c.rrect(870, 282 + f * 58, 26, 26, 5, fill=FC[f])
                c.text(910, 306 + f * 58, f'+ {n}  {NAME[f]}', 36, INK, True)
        return c.arr()

    fr = [draw(0, 0)] * 8
    for f in range(3):
        fr += [draw(f, (k + 1) / 12) for k in range(12)] + [draw(f + 1, 0)] * 9
    write_gif(fr, GIF + 'C6_part1_topic2_more_arrows.gif', 10, 64, dither='none', hold_last=22)

if do('branches'):
    W, H = 1240, 560
    root = (720, 80)
    BX = [(1010, 'the work', '', SENSE, WHITE), (720, 'Battery good?', 'else charge', AMB, INK), (430, 'Laser alive?', 'else stop, call', THINK, WHITE), (140, 'Start given?', 'else stand still', ACT, WHITE)]
    ST = ['drive', 'knock', 'hand over', 'go home']

    def draw(m, u):
        c = base(W, H)
        for f in range(4):
            a = 1 if f <= m else (u if f == m + 1 else 0)
            if a <= 0:
                continue
            x, t, s, col, fg = BX[f]
            x0 = x
            y = 270
            c.line([(root[0], root[1] + 38), (x0, y - 44)], LINE if a >= 1 else col, 7)
            c.rrect(x - 132, y - 44, 264, 88, 14, fill=col, a=a)
            c.text(x, y + 13, t, 38, fg, True, 'c', a)
            c.text(x, y + 88, s, 36, GRY, False, 'c', a)
        for i, p in enumerate(ST):
            c.text(1010, 352 + i * 44, p, 36, GRY, False, 'c')
        c.rrect(root[0] - 190, root[1] - 38, 380, 76, 38, fill=INK)
        c.text(root[0], root[1] + 13, 'ReactiveSequence', 40, WHITE, True, 'c')
        n = min(3, m + (1 if u > 0.4 else 0))
        c.text(28, 530, f'{n} new branch{"es" if n != 1 else ""}. The work is unchanged.' if n else 'The work, without any fault', 40, INK, True)
        return c.arr()

    fr = [draw(0, 0)] * 9
    for m in range(3):
        fr += [draw(m, (k + 1) / 8) for k in range(8)] + [draw(m + 1, 0)] * 12
    write_gif(fr, GIF + 'C6_part1_topic2_more_branches.gif', 10, 64, dither='none', hold_last=20)


# ------------------------------------------------------------------ the battery guard: asked once or at every tick (runs the exercise)
def run_exercise_tree(code):
    """runs a tree of the exercise in plain Python and returns the log of all time steps"""
    EX = ROOT + '/webots_exercises/C6_1_room_service/controllers/hotel'
    with tempfile.TemporaryDirectory(prefix='c6_') as d:
        code = (
            'import tools\nL=[]\no=tools.Hotel.step\n'
            'def st(s,t):\n    r=o(s,t); L.append((round(s.time,3),s.s,s.battery,sorted(s.delivered),s.dead,s.goal)); return r\n'
            'tools.Hotel.step=st\n' + code.replace('panel.result(**hotel.report(answer))\nhotel.wait()', f'import pickle; pickle.dump((L,answer),open("{d}/log.pkl","wb"))')
        )
        open(d + '/run.py', 'w').write(code)
        subprocess.run(['python3', d + '/run.py'], env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONPATH=f'{ROOT}/C6/C6_fake_webots:{EX}'), check=True)
        return pickle.load(open(d + '/log.pkl', 'rb'))


def on_ring(s, W=6.0, H=2.6, X0=1.0):
    s %= 2 * (W + H)
    if s < X0:
        return X0 - s, 0.0
    if s < X0 + H:
        return 0.0, s - X0
    if s < X0 + H + W:
        return s - X0 - H, H
    if s < X0 + 2 * H + W:
        return W, H - (s - X0 - H - W)
    return W - (s - X0 - 2 * H - W), 0.0


if do('guard'):
    import C6_part1_webots_variants as v

    A = [run_exercise_tree(v.code('3 bat once')), run_exercise_tree(v.code('3 bat done'))]
    print([(l[0][-1][0], l[1]) for l in A])
    W, H = 1240, 660
    sc = 72.0
    PL = {201: 1.5, 202: 3.0, 203: 4.5}
    ttl = [('Sequence', 'asked once, at the start'), ('ReactiveSequence', 'asked at every tick')]

    def draw(t):
        c = Cv(W, H)
        for i, (L, ans) in enumerate(A):
            x = i * 630
            panel(c, x, 610, H, *ttl[i], sz=40)
            tm, s, b, dl, dead, goal = L[min(len(L) - 1, int(t / 0.032))]
            b = max(b, 0)
            f = lambda p: (x + 90 + p[0] * sc, 420 - p[1] * sc)
            c.line([f(p) for p in ((0, 0), (6, 0), (6, 2.6), (0, 2.6))], WHITE, 44, close=True)
            c.circ(*f((1, 0)), 20, fill=GRN)
            c.text(f((1, 0))[0] + 10, f((1, 0))[1] + 58, 'reception', 34, GRN, True, 'c')
            for r, px in PL.items():
                u = f((px, 2.6))
                ok = r in dl
                c.rrect(u[0] - 42, u[1] - 76, 84, 48, 8, fill=GRN if ok else WHITE, stroke=GRN if ok else GRY, lw=3)
                c.text(u[0], u[1] - 40, str(r), 36, WHITE if ok else GRY, True, 'c')
            u = f(on_ring(s))
            c.circ(*u, 19, fill=INK if not dead else ACT)
            c.circ(*u, 8, fill=ACT if not dead else WHITE)
            col = GRN if b > 25 else (AMB if b > 10 else ACT)
            c.rrect(x + 24, 512, 340, 50, 8, fill=WHITE, stroke=GRY, lw=3)
            c.rrect(x + 28, 516, max(16, 332 * b / 100), 42, 6, fill=col)
            c.text(x + 380, 552, f'{b:.0f}%', 42, INK, True)
            done = t >= L[-1][0]
            home = s < 0.03 or s > 17.17
            m = (
                'battery empty in the corridor' if dead and done
                else 'all three rooms, and home' if done
                else 'charges at the reception' if home and b < 99.5 and tm > 3 and i
                else 'drives home to charge' if i and goal and goal[0] == 'reception' and len(dl) < 3
                else f'{len(dl)} of 3 rooms done'
            )
            c.text(x + 24, 626, m, 38, (ACT if dead else GRN) if done else INK, True)
            c.text(x + 586, 552, f'{min(t, L[-1][0]):.0f} s', 40, GRY, True, 'r')
        return c.arr()

    n = 100
    e = A[1][0][-1][0] + 0.5
    write_gif([draw(e * k / n) for k in range(n + 1)], GIF + 'C6_part1_topic2_battery_guard.gif', 12, 64, dither='none', hold_last=26)

# ------------------------------------------------------------------ the guard that switches back and forth (Go deeper C6.G4)
if do('chatter'):
    import C6_part1_webots_variants as v

    RF = '''

class ReactiveFallback(ReactiveSequence):
    name = "ReactiveFallback"

    def work(self):
        for i, child in enumerate(self.children):
            answer = child.tick()
            if answer != "failure":
                for later in self.children[i + 1:]:
                    later.halt()
                return answer
        return "failure"
'''
    a = v.code('3 bat done')
    b = a.replace('hotel = Hotel(FAULT, panel)', 'hotel = Hotel(FAULT, panel)\n' + RF).replace('    Fallback(Check(hotel.battery_ok)', '    ReactiveFallback(Check(hotel.battery_ok)')
    J = {}
    for k, code in (('memory', a), ('reactive', b)):
        L, ans = run_exercise_tree(code)
        J[k] = dict(t=[], b=[], end=L[-1][0], delivered=len(L[-1][3]), answer=ans)
        for q in L[::15]:
            if q[0] <= 60:
                J[k]['t'].append(round(q[0], 2))
                J[k]['b'].append(round(q[2], 1))
        z = [q for q in L if 18.9 <= q[0] <= 23.8]  # a close look at the switching
        J[k]['zt'], J[k]['zb'] = [round(q[0], 3) for q in z], [round(q[2], 2) for q in z]
        up = [b[2] > a[2] for a, b in zip(L, L[1:])]
        J[k]['charging_s'] = round(sum(up) * 0.032, 2)
        J[k]['charges'] = sum(1 for a, b in zip([False] + up, up) if b and not a)
        away = [q[1] > 0.02 and q[1] < 17.18 for q in L]
        J[k]['starts'] = sum(1 for p, q in zip(away, away[1:]) if q and not p)
        print(k, {q: J[k][q] for q in ('end', 'delivered', 'answer', 'starts', 'charges', 'charging_s')})
    json.dump(J, open(ROOT + '/C6/C6_part1_chattering.json', 'w'))

# ------------------------------------------------------------------ a guest steps out
if do('guest'):
    best = min(((abs(la.one(random.Random(q))[0] - 330), q) for q in range(4000)))
    T0, waited, ks = la.one(random.Random(best[1]))
    print('reading', best[1], 'total %.1f waited %.1f' % (T0, waited), [(n, round(a), round(b), round(c)) for n, a, b, c in ks])
    v, dec, D0 = 1.0, 2.0, 1.0
    r0 = T0 / 1000
    dist = lambda t: v * t if t < r0 else (v * t - dec / 2 * (t - r0) ** 2 if t < r0 + v / dec else v * r0 + v * v / 2 / dec)
    Tend = r0 + v / dec
    stop = dist(9)
    W, H = 1240, 680
    sc = 640.0
    names = ['Laser', 'Map', 'Path follower', 'Wheels', 'Motor']
    sub = ['every 100 ms', 'every 200 ms', 'every 50 ms', 'every 10 ms', 'needs 50 ms']

    def draw(t):
        c = base(W, H)
        ms = t * 1000
        c.text(28, 52, 'A guest steps out of a door', 40, INK, True)
        c.text(1212, 52, f'{ms:.0f} ms', 42, GRY, True, 'r')
        c.rrect(24, 84, 1192, 210, 6, fill=WHITE)
        c.line([(24, 84), (954, 84)], INK, 8)
        c.line([(1100, 84), (1216, 84)], INK, 8)
        c.line([(24, 294), (1216, 294)], INK, 8)
        X = lambda d: 150 + d * sc
        person(c, X(D0) + 145, 84 + 105 * min(1, 0.15 + t / 0.35), 36)
        d = dist(t)
        on = ms >= T0
        c.line([(X(0), 185), (X(d), 185)], ACT if on else SENSE, 9, 0.5)
        c.bot(X(d), 185, 0, 50, eye=ACT if on else SENSE)
        c.text(X(0) - 90, 280, f'driven {d*100:.0f} cm', 36, ACT if on else INK, True)
        bw = 232
        for i, (n, a, b, e) in enumerate(ks):
            x = 24 + i * (bw + 8)
            st = 'wait' if a <= ms < b else ('work' if b <= ms < e else ('done' if ms >= e else 'no'))
            col = {'wait': AMB, 'work': SENSE, 'done': GRN, 'no': WHITE}[st]
            c.rrect(x, 340, bw, 120, 12, fill=col, stroke=LINE, lw=3)
            fg = WHITE if st in ('work', 'done') else INK if st == 'wait' else GRY
            c.text(x + bw / 2, 390, names[i], 38, fg, True, 'c')
            c.text(x + bw / 2, 434, sub[i], 34, fg, False, 'c')
            if ms >= a:
                if i < 4:
                    c.text(x + bw / 2, 506, f'waits {min(ms, b) - a:.0f} ms', 36, DAMB, True, 'c')
                if ms >= b:
                    c.text(x + bw / 2, 548, f'works {max(0, min(ms, e) - b):.0f} ms', 36, SENSE, True, 'c')
        m = (
            'The news waits' if any(a <= ms < b for n, a, b, e in ks) else 'A program works on the news'
        ) if ms < T0 else (f'The robot starts to brake after {T0:.0f} ms' if t < Tend - 1e-6 else f'The robot stands after {stop*100:.0f} cm')
        c.text(28, 640, m, 40, ACT if on else INK, True)
        return c.arr()

    n = 96
    write_gif([draw(Tend * k / n) for k in range(n + 1)], GIF + 'C6_part1_topic3_guest.gif', 13, 64, dither='none', hold_last=28)

# ------------------------------------------------------------------ half a period
if do('wait'):
    W, H = 1240, 640
    c = base(W, H)
    x0, per = 60, 370
    Y = 500
    c.text(28, 56, 'A program that looks for messages every 200 ms', 40, INK, True)
    c.line([(x0, Y), (x0 + 3 * per + 20, Y)], INK, 5)
    for i in range(4):
        x = x0 + i * per
        c.line([(x, 96), (x, Y)], SENSE, 5, dash=[10, 10])
        c.circ(x, Y, 13, fill=SENSE)
        c.text(x if i else x - 6, Y + 52, f'{i*200} ms', 36, SENSE, True, 'c' if i else 'l')
    arr = [(0, 0.06, 188), (0, 0.42, 116), (0, 0.80, 40), (1, 0.18, 164), (1, 0.62, 76), (1, 0.93, 14), (2, 0.13, 174), (2, 0.50, 100), (2, 0.86, 28)]
    W_ = []
    for j, (i, u, w) in enumerate(arr):
        y = 140 + j * 38
        x = x0 + (i + u) * per
        xe = x0 + (i + 1) * per
        w = round((1 - u) * 200)
        W_.append(w)
        c.line([(x, y), (xe, y)], AMB, 18)
        c.circ(x, y, 13, fill=ACT)
        lbl = f'{w}'
        if xe - x > 110:
            c.text((x + xe) / 2, y + 11, lbl, 32, INK, True, 'c')
        else:
            c.text(x - 26, y + 11, lbl, 32, INK, True, 'r')
    c.circ(44, 604, 13, fill=ACT)
    c.text(70, 616, 'message arrives', 36, INK)
    c.line([(390, 604), (450, 604)], AMB, 18)
    c.text(476, 616, 'waits (ms)', 36, INK)
    c.text(1212, 616, f'average {sum(W_)/len(W_):.0f} ms', 40, DAMB, True, 'r')
    print('waits', W_, sum(W_) / len(W_))
    png(c, 'C6_part1_topic3_half_a_period.png')

# ------------------------------------------------------------------ the ladder
if do('ladder'):
    W, H = 1240, 680
    RU = ['clear the map', 'turn on the spot', 'wait 5 seconds', 'back up, other way', 'call a person']
    fr = []

    def f(title, x, y, th, ghost, box, at, ok, failed, msg, plan=None, col=INK):
        c = base(W, H)
        c.text(28, 54, title, 40, INK, True)
        c.line([(80, 220), (660, 220), (660, 500), (80, 500)], WHITE, 90, close=True)
        c.circ(660, 220, 32, stroke=GRN, w=7)
        c.text(660, 150, 'goal', 38, GRN, True, 'c')
        if plan:
            c.line(plan, THINK, 6, 0.7, dash=[14, 14])
        if ghost:
            c.rrect(362, 182, 66, 76, 8, fill=ACT, a=0.35)
            c.text(395, 234, '?', 46, ACT, True, 'c')
        if box:
            c.rrect(362, 178, 66, 84, 6, fill=(0.62, 0.42, 0.22))
            c.line([(362, 220), (428, 220)], (0.45, 0.30, 0.15), 4)
        c.bot(x, y, th, 34)
        for i, t in enumerate(RU):
            yy = 130 + i * 92
            on = i == at
            cc = (GRN if ok else ACT) if on else WHITE
            c.rrect(752, yy, 464, 74, 10, fill=cc, stroke=LINE if not on else cc, lw=3)
            wide = c.text(776, yy + 50, f'{i+1}  {t}', 38, WHITE if on else ((0.62, 0.67, 0.71) if i in failed else INK), True)
            if i in failed and not on:
                c.line([(810, yy + 38), (782 + wide, yy + 38)], GRY, 3)
        c.text(28, 650, msg, 38, col, True)
        return c.arr()

    P1 = [(120, 220), (660, 220)]
    P2 = [(280, 220), (80, 220), (80, 500), (660, 500), (660, 220)]
    t1, t2 = 'Case 1: an old entry in the map', 'Case 2: a box in the corridor'
    for k in range(12):
        fr.append(f(t1, 120 + 180 * k / 11, 220, 0, True, False, -1, 0, (), 'drives'))
    fr += [f(t1, 300, 220, 0, True, False, -1, 0, (), 'no way through')] * 5
    fr += [f(t1, 300, 220, 0, False, False, 0, 1, (), 'the new scan shows a free way', P1, GRN)] * 7
    for k in range(9):
        fr.append(f(t1, 300 + 360 * (k + 1) / 9, 220, 0, False, False, 0, 1, (), 'solved on rung 1', P1, GRN))
    fr += [fr[-1]] * 4
    for k in range(10):
        fr.append(f(t2, 120 + 170 * k / 9, 220, 0, False, True, -1, 0, (), 'drives', P1))
    fr += [f(t2, 290, 220, 0, False, True, -1, 0, (), 'no way through')] * 4
    fr += [f(t2, 290, 220, 0, False, True, 0, 0, (), 'the box is still there', col=ACT)] * 6
    fr += [f(t2, 290, 220, 2 * pi * k / 11, False, True, 1, 0, (0,), 'the box is still there', col=ACT) for k in range(12)]
    fr += [f(t2, 290, 220, 0, False, True, 2, 0, (0, 1), f'waits {k//2+1} s', col=ACT) for k in range(10)]
    L = [math.dist(a, b) for a, b in zip(P2, P2[1:])]
    for k in range(26):
        s = sum(L) * (k + 1) / 26
        for (a, b), l in zip(zip(P2, P2[1:]), L):
            if s <= l + 1e-6:
                break
            s -= l
        th = 0 if k < 2 else math.atan2(b[1] - a[1], b[0] - a[0])
        fr.append(f(t2, a[0] + (b[0] - a[0]) * s / l, a[1] + (b[1] - a[1]) * s / l, th, False, True, 3, 1, (0, 1, 2), 'takes the other corridor', P2, GRN))
    fr += [f(t2, 660, 220, -pi / 2, False, True, 3, 1, (0, 1, 2), 'solved on rung 4', P2, GRN)] * 4
    write_gif(fr, GIF + 'C6_part1_topic7_ladder.gif', 10, 64, dither='none', hold_last=10)

# ------------------------------------------------------------------ two robots, 1,000 orders
if do('orders'):
    J = json.load(open(ROOT + '/C6/C6_part1_numbers.json'))['two']
    COL = [('right at the first try', SENSE, 'first'), ('right after a second or third try', THINK, 'recovered'), ('a person had to help', AMB, 'person'), ('wrong, and not noticed', ACT, 'wrong')]
    W, H = 1240, 620
    c = Cv(W, H)
    for i, (k, t) in enumerate((('A', 'Robot A'), ('B', 'Robot B'))):
        x = i * 630
        c.rrect(x + 1, 1, 608, H - 2, 18, fill=LT)
        c.text(x + 24, 52, t, 42, INK, True)
        n = [round(1000 * J[k][q[2]]) for q in COL]
        n[0] = 1000 - sum(n[1:])
        print(k, n, sum(n))
        cells = [q[1] for q, m in zip(COL, n) for _ in range(m)]
        for j, col in enumerate(cells):
            c.rrect(x + 24 + (j % 40) * 14.1, 78 + (j // 40) * 14.1, 11.6, 11.6, 1.5, fill=col)
        for j, (q, m) in enumerate(zip(COL, n)):
            y = 482 + j * 38
            c.rrect(x + 24, y - 24, 26, 26, 5, fill=q[1])
            c.text(x + 130, y, str(m), 36, INK, True, 'r')
            c.text(x + 146, y, q[0], 34, INK)
    png(c, 'C6_part1_topic7_thousand_orders.png')

# ------------------------------------------------------------------ G7: the way of one event through four clocks
if do('chain'):
    W, H = 1240, 520
    c = base(W, H)
    J = [('Laser', 100, 5, 60), ('Map', 200, 15, 130), ('Path follower', 50, 10, 25), ('Wheels', 10, 1, 4)]
    x0, x1, T = 250, 1210, 480.0
    X = lambda t: x0 + (x1 - x0) * t / T
    ev = 72.0
    t = ev
    path = []
    for i, (n, p, w, ph) in enumerate(J):
        y = 90 + i * 100
        c.text(24, y + 12, n, 36, INK, True)
        c.line([(x0, y), (x1, y)], LINE, 4)
        k = ph % p
        while k < T:
            c.rrect(X(k), y - 22, max(4, X(k + w) - X(k)), 44, 2, fill=SENSE, a=0.35 if n != 'Wheels' else 0.5)
            k += p
        s = t + (ph - t) % p
        c.line([(X(t), y), (X(s), y)], AMB, 14)
        c.rrect(X(s), y - 24, max(6, X(s + w) - X(s)), 48, 3, fill=SENSE)
        path.append((n, t, s, s + w))
        if i < 3:
            c.line([(X(s + w), y + 24), (X(s + w), y + 100)], ACT, 4)
        t = s + w
    c.line([(X(ev), 40), (X(ev), 90)], ACT, 5)
    c.circ(X(ev), 90, 11, fill=ACT)
    c.text(X(ev) + 14, 50, 'event', 36, ACT, True)
    print(path, 'first command after', t - ev)
    y = 462
    c.arrow(X(ev), y, X(t), y, ACT, 5, 18)
    c.arrow(X(t), y, X(ev), y, ACT, 5, 18)
    c.text(X(t) + 20, y + 12, f'{t-ev:.0f} ms', 38, ACT, True)
    c.text((X(ev) + X(t)) / 2, y + 44, 'reaction time, without the motor', 34, INK, False, 'c')
    png(c, 'C6_part1_G7_four_clocks.png')
