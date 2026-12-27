import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from C1_shared_drawing_helpers import *

do = do_(sys.argv[1:])
sm = lambda u: clamp(u) ** 2 * (3 - 2 * clamp(u))


def wheel(c, x, y, r, a, col=INK):
    c.circ(x, y, r, fill=col)
    c.circ(x, y, r * 0.62, fill=(0.30, 0.38, 0.45))
    [c.line([(x, y), (x + r * 0.6 * c_(a + q * pi / 2.5), y + r * 0.6 * s_(a + q * pi / 2.5))], LT, 5) for q in range(5)]
    c.circ(x, y, r * 0.16, fill=AMB)


# same controller, three kinds of hardware

# FIGURE C1_part2_slide05_topic4_swap.gif
#        C1, part 2, slide 5 "The controller does not know the motor" | topic C1.4 ros2_control | book: Figure 15.1 (page 224)
#        only this one: python3 C1/C1_part2_animations_2d.py swap
if do('swap'):
    W, H = 1240, 640
    fr = []
    N = 168
    hw = [
        ('simulated wheels', 'physics engine', THINK),
        ('real wheels', 'two motors on a CAN bus', ACT),
        ('mock wheels', 'for tests: repeats the command', GRY),
    ]
    for k in range(N):
        t = k / N * 3
        i = int(t) % 3
        u = t % 1
        c = Cv(W, H)
        c.rrect(1, 1, 1238, 638, 18, fill=LT)
        nd(c, 40, 60, 520, 96, 'diff_drive_controller', SENSE, 'never changed', 34)
        c.text(40, 38, '', 30)
        for j, (lab, x) in enumerate((('left wheel, velocity', 150), ('right wheel, velocity', 400))):
            c.rrect(x - 26 + 20, 156, 52, 46, 6, fill=INK)
        c.text(620, 100, '“turn with 4 rad/s”', 34, SENSE, True)
        c.text(620, 142, 'knows only names: left wheel, right wheel', 30, GRY)
        off = 0 if 0.14 < u < 0.86 else (1 - sm(u / 0.14) if u <= 0.14 else sm((u - 0.86) / 0.14))
        y = 212 + off * 88
        nm, sb, col = hw[i]
        al = 1 - off
        for x in (170, 420):
            c.rrect(x - 17, y - 28, 34, 34, 5, fill=AMB, a=al)
        nd(c, 40, y, 520, 96, nm, col, sb, 34, a=al)
        c.text(620, y + 44, 'command interface: velocity', 30, INK, True, a=al)
        c.text(620, y + 82, 'state interface: position, velocity', 30, INK, True, a=al)
        go = 0.14 < u < 0.86
        w0 = 4.0 * (k / N * 12)
        for x in (170, 420):
            wheel(c, x, 480, 78, w0 if go else 0, INK if i != 2 else (0.45, 0.5, 0.55))
        c.text(620, 470, 'running' if go else 'exchange the plug', 38, GRN if go else ACT, True)
        c.text(620, 516, ('in the simulator', 'on the robot', 'in the test')[i] if go else 'one line in the robot description', 30, GRY)
        c.text(24, 612, 'The controller above the plug does not notice the difference.', 32, INK, True)
        fr.append(c.arr())
    j = int(N * 0.45)
    write_gif(fr[j:] + fr[:j], GIF + 'C1_part2_slide05_topic4_swap.gif', 15, 64, dither='none', hold_first=6)

# FIGURE C1_part2_slide17_topic5_frag.gif
#        C1, part 2, slide 17 "A picture travels in 627 pieces" | topic C1.5 DDS, Zenoh, several machines | book: Figure 15.4 (page 228)
#        only this one: python3 C1/C1_part2_animations_2d.py frag
if do('frag'):
    W, H = 1240, 640
    n = 627
    nx = 32
    fr = []
    r = np.random.default_rng(4)
    lost = [[], sorted(r.integers(0, n, 1).tolist())]
    yy, xx = np.mgrid[0:20, 0:32]

    def pic(j):
        x, y = j % nx, j // nx
        v = 0.55 + 0.25 * math.sin(x * 0.25) + 0.0 * y
        d = math.hypot(x - 19, y - 11)
        return (
            (0.95, 0.66, 0.23) if d < 4.2 else ((0.55, 0.63, 0.70) if y > 14 else (0.80, 0.87, 0.92)) if not (4 < x < 10 and 6 < y < 17) else (0.36, 0.32, 0.72)
        )

    N = 130
    sc = 16.6
    for k in range(N):
        c = Cv(W, H)
        u = clamp(k / (N - 26))
        m = int(n * u)
        for s, (ti, su) in enumerate(
            (('All 627 pieces arrive', 'the picture is complete'), ('One piece is lost', 'with best effort, the picture is thrown away'))
        ):
            x = 630 * s
            end = u >= 1
            panel(c, x, 610, H, ti, su)
            X0, Y0 = x + 38, 120
            for j in range(m):
                if j in lost[s]:
                    continue
                a = 1 if not (end and s) else 0.16
                c.c.rectangle(X0 + (j % nx) * sc, Y0 + (j // nx) * sc * 1.12, sc - 1.6, sc * 1.12 - 1.6)
                c.col(pic(j), a)
                c.c.fill()
            for j in lost[s]:
                if m > j:
                    c.rrect(X0 + (j % nx) * sc - 3, Y0 + (j // nx) * sc * 1.12 - 3, sc + 4, sc * 1.12 + 4, 3, stroke=ACT, lw=5)
            t_ = 'waiting ...' if not end else ('delivered' if not s else 'nothing is delivered')
            c.text(x + 24, 570, t_, 38, GRY if not end else (GRN if not s else ACT), True)
            c.text(x + 586, 570, f'{m-(1 if s and m>lost[1][0] else 0)} of 627', 34, INK, True, 'r')
            c.text(x + 24, 610, '', 28)
        fr.append(c.arr())
    write_gif([fr[-1]] * 12 + fr, GIF + 'C1_part2_slide17_topic5_frag.gif', 13, 64, dither='none')
# micro-ROS agent

# FIGURE C1_part2_slide22_topic6_agent.gif
#        C1, part 2, slide 22 "Two computers, one robot" | topic C1.6 micro-ROS on microcontrollers | book: Figure 15.6 (page 229)
#        only this one: python3 C1/C1_part2_animations_2d.py agent
if do('agent'):
    W, H = 1240, 560
    fr = []
    N = 120
    for k in range(N):
        t = k / N
        c = Cv(W, H)
        c.rrect(1, 1, 1238, 558, 18, fill=LT)
        c.text(24, 56, 'How the chip takes part', 36, INK, True)
        c.rrect(24, 90, 360, 330, 16, fill=WHITE, stroke=ACT, lw=4)
        c.text(204, 132, 'microcontroller', 34, ACT, True, 'c')
        c.text(204, 166, 'a few hundred kilobytes', 28, GRY, False, 'c')
        nd(c, 54, 200, 300, 80, 'wheel_node', ACT, sz=32)
        c.text(204, 336, '1,000 times per second:', 28, INK, False, 'c')
        c.text(204, 374, 'measure, control, watch', 30, INK, True, 'c')
        c.rrect(600, 90, 616, 330, 16, fill=WHITE, stroke=SENSE, lw=4)
        c.text(908, 132, 'computer with Linux and ROS 2', 34, SENSE, True, 'c')
        nd(c, 630, 200, 210, 80, 'agent', INK, 'translator', 32)
        nd(c, 985, 160, 200, 72, 'navigator', THINK, sz=30)
        nd(c, 985, 262, 200, 72, 'mapper', THINK, sz=30)
        c.line([(840, 240), (985, 196)], GRY, 4)
        c.line([(840, 240), (985, 298)], GRY, 4)
        c.text(908, 390, 'sees /odom like any other topic', 30, INK, False, 'c')
        c.line([(354, 240), (630, 240)], LINE, 14)
        c.text(492, 196, 'USB or Wi-Fi', 28, GRY, True, 'c')
        for j in range(4):
            z = (t * 2 + j / 4) % 1
            p = lerp((360, 232), (624, 232), z)
            msg(c, p, 11, ACT)
        for j in range(4):
            z = (t * 2 + j / 4 + 0.1) % 1
            msg(c, lerp((845, 238), (980, 196), z), 9, ACT)
            msg(c, lerp((845, 242), (980, 298), z), 9, ACT)
        for j in range(2):
            z = (t * 2 + j / 2 + 0.3) % 1
            msg(c, lerp((624, 252), (360, 252), z), 11, THINK)
        c.circ(38, 484, 11, fill=ACT)
        c.text(62, 494, '/odom upwards', 30, INK, True)
        c.circ(338, 484, 11, fill=THINK)
        c.text(362, 494, '/cmd_vel downwards', 30, INK, True)
        c.text(24, 538, 'The small one speaks a shorter language. The agent translates it into full ROS 2.', 30, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part2_slide22_topic6_agent.gif', 15, 48, dither='none')
# cable is pulled: with and without a watchdog on the microcontroller

# FIGURE C1_part2_slide26_topic6_watch.gif
#        C1, part 2, slide 26 "When the cable falls out" | topic C1.6 micro-ROS on microcontrollers | book: Figure 15.7 (page 230)
#        only this one: python3 C1/C1_part2_animations_2d.py watch
if do('watch'):
    W, H = 1240, 600
    dt = 0.02
    T = 6.0
    Tc = 2.5
    v0 = 0.8
    fr = []
    wall = 4.2
    res = []
    for wd in (None, 0.3):
        x = v = 0
        o = []
        hit = None
        for i in range(int(T / dt)):
            t = i * dt
            cmd = v0 if (t < Tc or wd is None or t - Tc < wd) else 0
            a = np.clip((cmd - v) / 0.1, -2.5, 2.5)
            v += a * dt
            x += v * dt
            if x > wall:
                x = wall
                v = 0
                hit = hit or t
            o.append((t, x, v))
        res.append((o, hit))
        print('watch', wd, 'end', round(x, 2), 'after cable', round(x - o[int(Tc / dt) - 1][1], 2), 'hit', hit)
    n = 120
    for k in range(n):
        i = min(int(T / dt) - 1, int(k / (n - 16) * T / dt))
        c = Cv(W, H)
        for s, (o, hit) in enumerate(res):
            y = 305 * s
            t, x, v = o[i]
            c.rrect(1, y + 1, 1238, 290, 18, fill=LT)
            c.text(24, y + 46, ('Without a watchdog', 'With a watchdog: 0.3 s without a command means stop')[s], 34, (ACT, GRN)[s], True)
            X = lambda q: 110 + q * 235
            g = y + 212
            c.line([(30, g + 12), (1210, g + 12)], LINE, 6)
            c.rrect(X(wall) + 48, g - 110, 34, 122, 4, fill=(0.62, 0.42, 0.25))
            px = X(x)
            c.rrect(px - 46, g - 30, 92, 30, 7, fill=ACT)
            wheel(c, px - 26, g, 13, x * 20)
            wheel(c, px + 26, g, 13, x * 20)
            c.rrect(px + 6, g - 46, 26, 16, 4, fill=SENSE)
            if t < Tc:
                c.line([(px - 20, g - 30), (px - 34, g - 74), (px - 80, g - 84)], INK, 5)
                c.text(px - 90, g - 76, 'USB', 28, INK, True, 'r')
            else:
                c.text(X(o[int(Tc / dt)][1]), g - 92, 'cable pulled', 30, INK, True, 'c')
                c.line([(X(o[int(Tc / dt)][1]), g - 80), (X(o[int(Tc / dt)][1]), g + 12)], INK, 3, 0.7, [8, 8])
            end = (hit and t >= hit) or (s and v < 0.005 and t > Tc + 0.3)
            st = 'crash' if hit and t >= hit else 'stands still' if end else 'last command: 0.8 m/s' if t > Tc else 'drives with 0.8 m/s'
            c.text(24, y + 270, st, 34, ACT if hit and t >= hit else GRN if end else INK, True)
            c.text(1216, y + 270, f'{t:.1f} s', 32, GRY, True, 'r')
        fr.append(c.arr())
    write_gif([fr[-1]] * 12 + fr, GIF + 'C1_part2_slide26_topic6_watch.gif', 14, 64, dither='none')

# FIGURE C1_part2_slide29_topic7_cont.gif
#        C1, part 2, slide 29 "“It works on my computer”" | topic C1.7 Containers, tests, integration
#        only this one: python3 C1/C1_part2_animations_2d.py cont
if do('cont'):
    W, H = 1240, 640
    L = [('Ubuntu 26.04', GRY), ('ROS 2 Lyrical', SENSE), ('your packages', THINK), ('your program', ACT)]
    fr = []
    N = 150
    D = [('laptop', 150), ('robot', 520), ('test server', 890)]
    for k in range(N):
        t = k / N
        c = Cv(W, H)
        c.rrect(1, 1, 1238, 638, 18, fill=LT)
        c.text(24, 48, 'One recipe, built once ...', 34, INK, True)
        b = clamp(t / 0.38) * 4
        for j, (n, col) in enumerate(L):
            u = sm(b - j)
            if b > j:
                c.rrect(420, 258 - j * 50 - (1 - u) * 70 + 0, 400, 46, 8, fill=col, a=u)
                c.text(620, 291 - j * 50 - (1 - u) * 70, n, 30, WHITE, True, 'c', a=u)
        if b >= 4:
            c.rrect(408, 94, 424, 222, 14, stroke=INK, lw=5)
        go = sm((t - 0.44) / 0.22)
        c.text(24, 372, '... and carried to every computer', 34, INK if t > 0.44 else (0.75, 0.79, 0.82), True)
        for n, x in D:
            c.rrect(x - 26, 570, 252, 26, 8, fill=INK)
            c.text(x + 100, 628, n, 30, INK, True, 'c')
            if t > 0.44:
                X, Y, s = 420 + (x - 420) * go, 108 + (468 - 108) * go, 0.5 * go + 1 * (1 - go)
                for j, (m, col) in enumerate(L):
                    c.rrect(X, Y + (3 - j) * 50 * s, 400 * s, 46 * s, 6 * s + 1, fill=col)
        if t > 0.72:
            [c.text(x + 238, 530, 'ok', 36, GRN, True) for n, x in D]
        fr.append(c.arr())
    write_gif([fr[-1]] * 12 + fr, GIF + 'C1_part2_slide29_topic7_cont.gif', 14, 64, dither='none')
