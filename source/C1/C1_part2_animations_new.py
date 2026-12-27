import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json
import sys

from C1_shared_drawing_helpers import *

do = do_(sys.argv[1:])
W = 1240
AMD = (0.62, 0.40, 0.03)  # dark amber for text
PALE = (0.80, 0.84, 0.87)
sm = lambda u: clamp(u) ** 2 * (3 - 2 * clamp(u))


def cart(c, x, y, s=1.0, col=ACT):
    c.rrect(x - 46 * s, y - 30 * s, 92 * s, 30 * s, 7 * s, fill=col)
    c.circ(x - 26 * s, y, 12 * s, fill=INK)
    c.circ(x + 26 * s, y, 12 * s, fill=INK)
    c.rrect(x + 6 * s, y - 46 * s, 26 * s, 16 * s, 4 * s, fill=SENSE)


def laptop(c, x, y, s=1.0, col=THINK):
    c.rrect(x - 46 * s, y - 62 * s, 92 * s, 58 * s, 6 * s, fill=INK)
    c.rrect(x - 40 * s, y - 56 * s, 80 * s, 46 * s, 4 * s, fill=col)
    c.rrect(x - 58 * s, y - 4 * s, 116 * s, 10 * s, 4 * s, fill=INK)


# FIGURE C1_part2_topic4_round.gif
#        C1, part 2, "Read, update, write" | topic C1.4. The missed round follows the code of ros2_control (sleep_for_periodic_cycle)
#        only this one: python3 C1/C1_part2_animations_new.py round
if do('round'):
    H, N, fr = 560, 140, []
    parts = [(1.6, 3.0, 1.2)] * 4 + [(1.6, 9.2, 1.2)] + [(1.6, 3.0, 1.2)] * 2
    st = [0, 10, 20, 30, 40, 60, 70]  # the round of 40 ms ends at 52: the appointment at 50 is left out
    K = 1160 / 80
    X = lambda ms: 40 + K * ms
    for k in range(N):
        now = min(80, 84 * k / (N - 14))
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        c.text(24, 48, '100 rounds per second: one appointment every 10 ms', 34, INK, True)
        for i in range(9):
            c.line([(X(i * 10), 120), (X(i * 10), 400)], LINE, 3, 1, [8, 8])
            c.text(X(i * 10), 438, f'{i * 10}', 28, GRY, False, 'c') if i < 8 else None
        c.text(1210, 438, 'ms', 28, GRY, False, 'r')
        for a, q in zip(st, parts):
            for d, col, y in zip(q, (SENSE, THINK, ACT), (150, 230, 310)):
                if now > a:
                    c.rrect(X(a), y, max(4, K * (min(now, a + d) - a) - 2), 62, 6, fill=col)
                a += d
        c.line([(X(now), 110), (X(now), 400)], INK, 4)
        x = 24
        for n, col in (('read the sensors', SENSE), ('update: think', THINK), ('write to the motors', ACT)):
            c.circ(x + 14, 506, 13, fill=col)
            x += 36 + c.text(x + 36, 516, n, 30, INK, True) + 34
        if now > 50:
            c.rrect(X(40), 92, K * 12, 42, 8, fill=AMB)
            c.text(X(46), 122, 'too long', 28, INK, True, 'c')
        if now > 52:
            c.rrect(X(52) + 6, 220, K * 8 - 12, 82, 8, stroke=ACT, lw=4)
            c.text(X(56), 254, 'left', 28, ACT, True, 'c')
            c.text(X(56), 286, 'out', 28, ACT, True, 'c')
        fr.append(c.arr())
    write_gif([fr[-1]] * 10 + fr, GIF + 'C1_part2_topic4_round.gif', 13, 48, dither='none')

# FIGURE C1_part2_topic4_mux.gif
#        C1, part 2, "Several programs want to drive" | topic C1.4; priorities and times as in part2_twist_mux.yaml, measured with twist_mux
#        only this one: python3 C1/C1_part2_animations_new.py mux
if do('mux'):
    H, fps, T, fr = 600, 13, 10.0, []
    J0, J1 = 3.0, 6.0  # the joystick sends between these times; its last command counts for 0.3 s more
    for k in range(int(T * fps)):
        t = k / fps
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        joy = J0 <= t < J1
        jwin = J0 <= t < J1 + 0.3
        for y, n, u, col, on in ((70, 'joystick', 'priority 100', ACT, joy), (290, 'navigator', 'priority 10', THINK, True)):
            nd(c, 30, y, 260, 110, n, col if on else PALE, u, 36, WHITE if on else GRY)
            c.line([(296, y + 55), (520, y + 55), (560, 235)], LINE, 10)
        nd(c, 560, 170, 250, 130, 'twist_mux', INK, 'who may drive?', 36)
        c.line([(816, 235), (990, 235)], LINE, 10)
        win = ACT if jwin else THINK
        gap = J1 <= t < J1 + 0.3                      # the joystick is silent, its time limit is running: nothing passes
        for y, col, on, passes in ((125, ACT, joy, True), (345, THINK, True, not jwin)):
            for j in range(4):
                z = (t * 1.0 + j / 4) % 1
                if on and (col == THINK or t - z * 0.6 >= J0 - 0.3):
                    p = (296 + 224 * z, y)
                    c.circ(*p, 12, fill=col, stroke=WHITE, w=3, a=1 if passes else 0.45)
        for j in range(3):
            z = (t * 1.0 + j / 3) % 1
            if not gap:
                c.circ(816 + 170 * z, 235, 12, fill=win, stroke=WHITE, w=3)
        cart(c, 1090, 258, 1.7)
        c.text(1090, 318, '0.1 m/s' if jwin else '0.3 m/s', 36, win, True, 'c')
        c.text(30, 226, 'a person takes over' if joy else 'silent' if t >= J1 or t < J0 else '', 30, ACT if joy else GRY, True)
        c.text(30, 446, 'sends all the time', 30, THINK, True)
        s = 'The navigator drives.' if t < J0 else 'The joystick has the higher priority. It drives.' if t < J1 else 'The joystick is silent. twist_mux waits 0.3 s.' if gap else 'No command from the joystick for 0.3 s: the navigator drives again.'
        c.text(30, 556, s, 34, INK, True)
        fr.append(c.arr())
    j = int(4.2 * fps)
    write_gif(fr[j:] + fr[:j], GIF + 'C1_part2_topic4_mux.gif', fps, 64, dither='none', hold_first=8)

# FIGURE C1_part2_topic5_discovery.gif
#        C1, part 2, "How do programs find each other?" | topic C1.5
#        only this one: python3 C1/C1_part2_animations_new.py discovery
if do('discovery'):
    H, N, fr, n = 640, 132, [], 6
    for k in range(N):
        t = k / 12
        c = Cv(W, H)
        for s, (x, ti, su) in enumerate(((0, 'Everybody calls', 'DDS, the standard way'), (630, 'One router introduces', 'Zenoh, as ROS 2 uses it'))):
            panel(c, x, 610, H, ti, su, SENSE if s else ACT)
            o, R = (x + 305, 330), 170
            Q = [(o[0] + R * c_(2 * pi * j / n - pi / 2), o[1] + R * s_(2 * pi * j / n - pi / 2)) for j in range(n)]
            u = clamp((t - 0.6) / 3.0)
            done = t > 4.2
            if done:
                for a in range(n):
                    for b in range(a + 1, n):
                        c.line([Q[a], Q[b]], GRN, 5, 0.85)
            if s == 0:
                if not done:
                    for a in range(n):
                        z = (t * 0.7 + a / n) % 1
                        c.circ(*Q[a], 28 + 96 * z, stroke=ACT, w=6, a=0.75 * (1 - z)) if t > 0.4 else None
                label = ('Hello, who is there?', 'Now they talk directly.')[done]
            else:
                for a in range(n):
                    c.line([Q[a], o], SENSE, 5, 0.25 if done else 0.7)
                    if not done and t > 0.4:
                        z = (t * 0.8 + a / n) % 1
                        p = lerp(Q[a], o, z * 2) if z < 0.5 else lerp(o, Q[a], z * 2 - 1)
                        c.circ(*p, 10, fill=SENSE, stroke=WHITE, w=2)
                c.rrect(o[0] - 62, o[1] - 38, 124, 76, 12, fill=INK)
                c.text(o[0], o[1] + 11, 'router', 32, WHITE, True, 'c')
                label = ('Router, who is there?', 'Now they talk directly.')[done]
            for p in Q:
                c.circ(*p, 26, fill=THINK, stroke=WHITE, w=4)
            c.text(x + 305, 596, label, 36, GRN if done else (SENSE if s else ACT), True, 'c')
        fr.append(c.arr())
    j = int(2.4 * 12)
    write_gif(fr[j:] + fr[:j], GIF + 'C1_part2_topic5_discovery.gif', 12, 64, dither='none', hold_first=8)

# FIGURE C1_part2_topic5_call_to_all.gif
#        C1, part 2, "Wi-Fi carries a call to all badly" | topic C1.5
#        only this one: python3 C1/C1_part2_animations_new.py call
if do('call'):
    H, N, fr = 640, 132, []
    for k in range(N):
        t = k / 12
        c = Cv(W, H)
        for s, (x, ti, su) in enumerate(((0, 'To one computer', 'the receiver answers: “got it”'), (630, 'To all computers', 'no receiver answers'))):
            panel(c, x, 610, H, ti, su, GRN if s == 0 else ACT)
            c.rrect(x + 40, 270, 130, 34, 8, fill=INK)
            c.text(x + 105, 344, 'Wi-Fi', 30, INK, True, 'c')
            ys = (290,) if s == 0 else (170, 330, 490)
            for i, y in enumerate(ys):
                if s == 0:
                    cart(c, x + 500, y + 20, 1.5)
                else:
                    (cart if i == 0 else laptop)(c, x + 500, y + 20, 1.2)
        # left: lost, no answer, again, arrives, answer
        a, b = (180, 286), (425, 286)
        q = t % 11
        if q < 0.9:
            c.circ(*lerp(a, lerp(a, b, 0.6), q / 0.9), 15, fill=SENSE, stroke=WHITE, w=3)
        elif q < 3.0:
            p = lerp(a, b, 0.6)
            c.line([(p[0] - 14, p[1] - 14), (p[0] + 14, p[1] + 14)], ACT, 8)
            c.line([(p[0] - 14, p[1] + 14), (p[0] + 14, p[1] - 14)], ACT, 8)
        elif q < 4.2:
            c.circ(*lerp(a, b, (q - 3.0) / 1.2), 15, fill=SENSE, stroke=WHITE, w=3)
        elif 4.6 < q < 5.8:
            z = (q - 4.6) / 1.2
            p = lerp((425, 330), (180, 330), z)
            c.rrect(p[0] - 48, p[1] - 22, 96, 44, 12, fill=GRN)
            c.text(p[0], p[1] + 10, 'got it', 28, WHITE, True, 'c')
        tx = 'sent once' if q < 0.9 else 'lost, no answer' if q < 3 else 'sent again' if q < 4.2 else 'arrived'
        c.text(28, 520, tx, 38, ACT if 0.9 <= q < 3 else GRN if q >= 4.2 else INK, True)
        c.text(28, 580, 'Lost packets are repeated.', 34, INK, True)
        # right: one call, two arrive, one is lost for good
        a = (810, 286)
        for i, (y, lost) in enumerate(((170, False), (330, True), (490, False))):
            b = (1062, y)
            z = clamp(q / 1.8)
            if lost and z > 0.55:
                p = lerp(a, b, 0.55)
                c.line([(p[0] - 14, p[1] - 14), (p[0] + 14, p[1] + 14)], ACT, 8)
                c.line([(p[0] - 14, p[1] + 14), (p[0] + 14, p[1] - 14)], ACT, 8)
            elif z < 1:
                c.circ(*lerp(a, b, z), 15, fill=SENSE, stroke=WHITE, w=3)
            if q > 2.2:
                x, yy = 1206, y - 8
                if lost:
                    c.text(1060, y + 74, 'does not know', 28, ACT, True, 'c')
                else:
                    c.line([(x - 16, yy), (x - 5, yy + 12), (x + 16, yy - 14)], GRN, 8)
        c.text(658, 580, 'Lost is lost.', 34, INK, True)
        fr.append(c.arr())
    j = int(2.5 * 12)
    write_gif(fr[j:] + fr[:j], GIF + 'C1_part2_topic5_call_to_all.gif', 12, 64, dither='none', hold_first=8)

# FIGURE C1_part2_topic7_server.gif
#        C1, part 2, "After every change, a server runs all tests" | topic C1.7
#        only this one: python3 C1/C1_part2_animations_new.py server
if do('server'):
    H, N, fr = 560, 130, []
    st = ['build', 'small tests', 'old recording', 'simulation']
    runs = [('a new line in the safety stop', 1, 'min() gave “nan”: the robot would not stop'), ('the same line, repaired', 9, 'all green: ready for a careful test on the robot')]
    for k in range(N):
        i = 0 if k < N * 0.44 else 1
        u = (k - (0 if i == 0 else N * 0.44)) / (N * (0.44 if i == 0 else 0.56))
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        for r in range(i + 1):
            y = 60 + r * 215
            nm, bad, txt = runs[r]
            q = 1 if r < i else clamp(u * 1.35)
            c.text(24, y, f'change {r + 1}:  {nm}', 34, INK, True)
            for j, s in enumerate(st):
                x, a, b = 24 + j * 304, j / 4, (j + 1) / 4
                run, ok = a <= q < b, q >= b
                col = PALE if j > bad else ACT if j == bad and ok else GRN if ok else AMB if run else PALE
                c.rrect(x, y + 28, 270, 82, 12, fill=col)
                c.text(x + 135, y + 80, s, 32, GRY if col == PALE else INK if col == AMB else WHITE, True, 'c')
                c.line([(x + 274, y + 69), (x + 300, y + 69)], GRY, 4) if j < 3 else None
            if q >= min(1, (bad + 1) / 4):
                c.text(24, y + 152, ('stopped:  ' if bad < 9 else '') + txt, 32, ACT if bad < 9 else GRN, True)
        c.text(24, 528, 'A person can forget a test. The server runs all of them, every time.', 32, GRY)
        fr.append(c.arr())
    write_gif([fr[-1]] * 12 + fr, GIF + 'C1_part2_topic7_server.gif', 12, 48, dither='none')
