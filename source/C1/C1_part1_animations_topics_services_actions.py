import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from C1_shared_drawing_helpers import *

do = do_(sys.argv[1:])


def cart(c, x, y, s=1.0, col=ACT):
    c.rrect(x - 46 * s, y - 30 * s, 92 * s, 30 * s, 7 * s, fill=col)
    c.circ(x - 26 * s, y, 12 * s, fill=INK)
    c.circ(x + 26 * s, y, 12 * s, fill=INK)
    c.rrect(x + 6 * s, y - 46 * s, 26 * s, 16 * s, 4 * s, fill=SENSE)


# one big program or many small ones

# FIGURE C1_part1_slide03_opening_mono.gif
#        C1, part 1, slide 3 "One program or many?" | Opening | book: Figure 14.1 (page 208)
#        only this one: python3 C1/C1_part1_animations_topics_services_actions.py mono
if do('mono'):
    W, H = 1240, 640
    N = 150
    fr = []
    parts = ['laser', 'camera', 'plan', 'drive', 'log']
    for k in range(N):
        t = k / N
        dead = 0.30 < t < 0.62
        c = Cv(W, H)
        for s in (0, 1):
            x = s * 630
            panel(c, x, 610, H, ('One big program', 'Five small programs')[s], ('one crash, everything stops', 'one crash, the others go on')[s])
            alldead = s == 0 and dead
            if s == 0:
                c.rrect(x + 30, 130, 550, 150, 16, fill=(0.90, 0.75, 0.70) if dead else (0.86, 0.90, 0.93), stroke=ACT if dead else GRY, lw=4)
            for i, p in enumerate(parts):
                bx = x + 42 + i * 108
                d = dead and (s == 0 or i == 1)
                w = 98
                on = ((k // 5 + i * 2) % 5) < 2 and not d
                nd(c, bx, 170, w, 74, p, ACT if d else (SENSE if on else (0.30, 0.62, 0.65)), sz=25, r=10)
                if s == 1 and i == 1 and dead:
                    c.text(bx + w / 2, 276, 'restarts', 25, ACT, True, 'c')
            # robot driving: distance
            if s == 0:
                u = t if t < 0.30 else 0.30 if t < 0.62 else t - 0.32
            else:
                u = t
            c.line([(x + 30, 520), (x + 580, 520)], LINE, 6)
            X = x + 80 + u * 440
            cart(c, X, 508, 1.0, ACT if not alldead else GRY)
            c.text(
                x + 30,
                590,
                'stands in the corridor' if alldead else 'drives, for a moment without eyes' if (s == 1 and dead) else 'drives',
                32,
                ACT if alldead else INK,
                True,
            )
            c.text(x + 580, 590, f'{u*30:.0f} m', 32, GRY, True, 'r')
        fr.append(c.arr())
    j = int(N * 0.5)
    write_gif(fr[j:] + fr[:j], GIF + 'C1_part1_slide03_opening_mono.gif', 14, 48, dither='none', hold_first=10)
# topic: a notice board

# FIGURE C1_part1_slide08_topic1_topic.gif
#        C1, part 1, slide 8 "A topic is a notice board" | topic C1.1 Nodes, topics, services, actions
#        only this one: python3 C1/C1_part1_animations_topics_services_actions.py topic
if do('topic'):
    W, H = 1240, 640
    N = 144
    fr = []
    P = (40, 250)
    per = 12
    subs = [('safety_stop', 90, 0), ('mapper', 270, 0), ('recorder', 450, 0.42)]
    for k in range(N):
        t = k / N
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        c.text(24, 48, 'The laser driver publishes. It does not know who is listening.', 34, INK, True)
        nd(c, 40, 285, 230, 92, 'laser_driver', SENSE, '10 per second', 30)
        c.rrect(470, 270, 210, 122, 16, fill=WHITE, stroke=THINK, lw=5)
        c.text(575, 320, '/scan', 36, THINK, True, 'c')
        c.text(575, 360, 'topic', 28, GRY, False, 'c')
        c.line([(276, 331), (464, 331)], GRY, 4)
        for nm, y, t0 in subs:
            on = t >= t0
            col = SENSE if on else (0.80, 0.84, 0.88)
            if on:
                c.line([(686, 331), (938, y + 82)], GRY, 4)
            nd(c, 944, y + 36, 256, 92, nm, THINK if on else (0.80, 0.84, 0.88), 'subscriber' if on else 'not started yet', 30, WHITE if on else GRY)
        for j in range(-3, N // per + 1):
            a = (k - j * per) / per
            if 0 <= a < 1.0:
                msg(c, lerp((276, 331), (464, 331), a), 13, ACT)
            for nm, y, t0 in subs:
                b = (k - (j + 1) * per) / per
                if 0 <= b < 1 and (j + 1) * per / N >= t0:
                    msg(c, lerp((686, 331), (938, y + 82), b), 13, ACT)
        c.text(
            24,
            600,
            'A new listener joins: nothing has to be changed.' if 0.42 <= t < 0.8 else 'One message, many readers.',
            34,
            ACT if 0.42 <= t < 0.8 else GRY,
            True,
        )
        fr.append(c.arr())
    j = int(N * 0.6)
    write_gif(fr[j:] + fr[:j], GIF + 'C1_part1_slide08_topic1_topic.gif', 16, 48, dither='none')
# service

# FIGURE C1_part1_slide13_topic1_srv.gif
#        C1, part 1, slide 13 "A service: one question, one answer" | topic C1.1 Nodes, topics, services, actions
#        only this one: python3 C1/C1_part1_animations_topics_services_actions.py srv
if do('srv'):
    W, H = 1240, 560
    N = 120
    fr = []
    for k in range(N):
        t = k / N
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        c.text(24, 48, 'One question, one answer', 34, INK, True)
        wait = 0.18 < t < 0.78
        nd(c, 50, 200, 280, 120, 'navigator', THINK, 'client', 32)
        nd(c, 900, 200, 290, 120, 'map_server', SENSE, 'server', 32)
        c.line([(336, 232), (894, 232)], LINE, 8)
        c.line([(336, 290), (894, 290)], LINE, 8)
        if 0.08 < t < 0.32:
            z = (t - 0.08) / 0.24
            p = lerp((336, 232), (894, 232), z)
            c.rrect(p[0] - 95, p[1] - 64, 190, 48, 12, fill=ACT)
            c.text(p[0], p[1] - 31, 'which floor?', 28, WHITE, True, 'c')
        if 0.55 < t < 0.80:
            z = (t - 0.55) / 0.25
            p = lerp((894, 290), (336, 290), z)
            c.rrect(p[0] - 85, p[1] + 16, 170, 48, 12, fill=SENSE)
            c.text(p[0], p[1] + 49, 'floor 3', 28, WHITE, True, 'c')
        if 0.32 <= t <= 0.55:
            c.text(1045, 370, 'searching …', 30, SENSE, True, 'c')
        c.text(190, 370, 'waits' if 0.08 < t < 0.80 else 'knows: floor 3' if t >= 0.8 else '', 30, ACT if 0.08 < t < 0.8 else GRN, True, 'c')
        c.text(24, 520, 'Good for short questions. No cancel, and no report in between.', 32, GRY, True)
        fr.append(c.arr())
    write_gif([fr[-1]] * 14 + fr, GIF + 'C1_part1_slide13_topic1_srv.gif', 16, 48, dither='none')
# action

# FIGURE C1_part1_slide14_topic1_act.gif
#        C1, part 1, slide 14 "An action: a long job that reports" | topic C1.1 Nodes, topics, services, actions
#        only this one: python3 C1/C1_part1_animations_topics_services_actions.py act
if do('act'):
    W, H = 1240, 640
    N = 170
    fr = []
    for k in range(N):
        t = k / N
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        nd(c, 40, 60, 270, 104, 'post office', THINK, 'action client', 31)
        nd(c, 930, 60, 270, 104, 'navigator', SENSE, 'action server', 31)
        for y, l in ((78, 'goal'), (112, 'feedback'), (146, 'result')):
            c.line([(318, y), (922, y)], LINE, 5)
        go = clamp((t - 0.12) / 0.56)
        dist = 12 * (1 - go)
        if 0.04 < t < 0.13:
            z = (t - 0.04) / 0.09
            p = lerp((318, 78), (922, 78), z)
            c.rrect(p[0] - 88, 54, 176, 46, 12, fill=ACT)
            c.text(p[0], 86, 'to room 12!', 28, WHITE, True, 'c')
        for j in range(6):
            z = (t - 0.17 - j * 0.088) / 0.075
            if 0 < z < 1:
                p = lerp((922, 112), (318, 112), z)
                c.rrect(p[0] - 62, 90, 124, 44, 12, fill=AMB)
                c.text(p[0], 121, f'{12*(1-clamp((.17+j*.088-.12)/.56)):.0f} m left', 26, INK, True, 'c')
        if 0.72 < t < 0.84:
            z = (t - 0.72) / 0.12
            p = lerp((922, 146), (318, 146), z)
            c.rrect(p[0] - 80, 124, 160, 46, 12, fill=GRN)
            c.text(p[0], 156, 'arrived!', 28, WHITE, True, 'c')
        for y, l, col in (
            (226, 'goal: what is wanted', ACT),
            (262, 'feedback: how it is going, many times', (0.72, 0.47, 0.05)),
            (298, 'result: how it ended, once', GRN),
        ):
            c.text(320, y, l, 30, col, True)
        c.line([(60, 520), (1180, 520)], LINE, 8)
        X = 120 + go * 880
        cart(c, X, 506, 1.5)
        c.rrect(1100, 400, 70, 116, 6, fill=(0.62, 0.42, 0.25))
        c.text(1135, 386, 'room 12', 28, GRY, True, 'c')
        c.text(60, 600, 'The client can change its mind at any time and cancel.', 32, GRY, True)
        c.text(1180, 600, f'{dist:.0f} m left' if go < 1 else 'delivered', 34, GRN if go >= 1 else INK, True, 'r')
        fr.append(c.arr())
    write_gif([fr[-1]] * 16 + fr, GIF + 'C1_part1_slide14_topic1_act.gif', 16, 64, dither='none')
# executor: measured time line (C1/C1_ros2_programs/execu.py)

# FIGURE C1_part1_slide16_topic1_exec.gif
#        C1, part 1, slide 16 "One worker does all the callbacks" | topic C1.1 Nodes, topics, services, actions | book: Figure 14.3 (page 211)
#        only this one: python3 C1/C1_part1_animations_topics_services_actions.py exec
if do('exec'):
    A = [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1251, 1300, 1400, 1500, 1600, 1700, 1800, 1900, 2251, 2300, 2400, 2500, 2600, 2700, 2800, 2900]
    B = [
        0,
        99,
        200,
        299,
        399,
        501,
        599,
        699,
        799,
        899,
        999,
        1099,
        1200,
        1301,
        1399,
        1500,
        1600,
        1699,
        1799,
        1899,
        1999,
        2099,
        2199,
        2299,
        2399,
        2501,
        2601,
        2699,
        2799,
        2899,
    ]
    W, H = 1240, 640
    N = 150
    fr = []
    X = lambda ms: 170 + ms * 0.355
    for k in range(N):
        now = k / N * 3000
        c = Cv(W, H)
        for r, (T, t1, t2) in enumerate(
            (
                (A, 'One worker for everything', 'the safety check has to wait for the camera'),
                (B, 'Two workers', 'the camera is slow, the safety check does not care'),
            )
        ):
            y0 = r * 325
            c.rrect(1, y0 + 1, 1238, 312, 18, fill=LT)
            c.text(24, y0 + 44, t1, 34, INK, True)
            c.text(24, y0 + 80, t2, 29, GRY)
            ys, yv = y0 + (140 if r else 190), y0 + (212 if r else 190)
            c.text(24, ys + 10, 'safety' if r else '', 29, SENSE, True)
            c.text(24, yv + 10, 'camera' if r else 'worker', 29, THINK if r else INK, True)
            for y in {ys, yv}:
                c.line([(X(0) - 6, y), (X(2960), y)], LINE, 4)
            for v in (900, 1900, 2900):
                if v < now:
                    a, b = X(v + 2), X(min(now, v + 350))
                    c.rrect(a, yv - 26, max(4, b - a), 52, 8, fill=THINK)
            for t in T:
                if t < now:
                    c.rrect(X(t) - 5, ys - 26, 10, 52, 4, fill=SENSE)
            gap = None
            if r == 0:
                for v in (900, 1900):
                    if now > v + 351:
                        c.text(X(v + 176), y0 + 148, '351 ms', 30, ACT, True, 'c')
            c.line([(X(now), y0 + 110), (X(now), y0 + 275)], ACT, 3, 0.7)
            c.text(
                24,
                y0 + 296,
                'longest gap 351 ms' if (r == 0 and now > 1251) else 'longest gap 102 ms' if (r == 1 and now > 1100) else '',
                32,
                ACT if r == 0 else GRN,
                True,
            )
            c.text(1216, y0 + 296, f'{now/1000:.1f} s', 29, GRY, False, 'r')
        fr.append(c.arr())
    write_gif([fr[-1]] * 26 + fr, GIF + 'C1_part1_slide16_topic1_exec.gif', 15, 48, dither='none')
