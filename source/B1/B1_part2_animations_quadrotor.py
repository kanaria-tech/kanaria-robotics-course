import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from B1_part1_drawing_robots_from_above import *
import json
from B1_part2_quadrotor_simulation import fly

do = do_(sys.argv[1:]) if __name__ == '__main__' else (lambda n: False)
CH = ROOT + '/B1/B1_part2_chart_data.json'
try:
    J = json.load(open(CH))
except Exception:
    J = {}


def quad_side(c, o, a, k=1.0, sp=(1, 1), ph=0, body=INK, prop=SENSE, arrows=None, col=ACT):
    """drone from the side; o centre px, a tilt (rad, positive = nose down to the right)"""
    with At(c, o, -a, k):
        c.rrect(-96, -7, 192, 13, 6, fill=body)
        c.rrect(-30, -22, 60, 40, 12, fill=body)
        c.circ(18, 2, 7, fill=AMB)
        c.line([(-26, 18), (-40, 40)], body, 6)
        c.line([(26, 18), (40, 40)], body, 6)
        for s, x in ((sp[0], -92), (sp[1], 92)):
            c.rrect(x - 7, -24, 14, 20, 4, fill=GRY)
            w = 54
            q = abs(math.cos(ph * (1.7 if x < 0 else 2.1) + x))
            c.rrect(x - w, -31, 2 * w, 7, 3.5, fill=prop, a=0.28)
            c.rrect(x - w * q, -31, 2 * w * q, 7, 3.5, fill=prop)
            if arrows:
                c.arrow(x, -38, x, -38 - arrows * s, col, 8, 24)


PP = [(-125, -125), (125, -125), (-125, 125), (125, 125)]
CCW = (True, False, False, True)  # as in the exercise: 1 and 4 turn counter-clockwise, seen from above


def top_view(c, o, yaw, k, an, hot, u, react=None):
    """drone from above, front is up. an: angles of the propellers, hot: which ones are faster, react: size of the reaction arrows"""
    with At(c, o, yaw, k):
        [c.line([(0, 0), p], INK, 16) for p in PP]
        c.rrect(-46, -62, 92, 124, 20, fill=INK)
        c.circ(0, -40, 10, fill=AMB)
        for i, p in enumerate(PP):
            on = hot[i] and u > 0.1
            c.circ(*p, 84, fill=ACT if hot[i] else SENSE, a=0.10 + 0.22 * u if hot[i] else 0.20 - 0.10 * u)
            c.circ(*p, 84, stroke=ACT if on else SENSE, w=4)
            for b_ in (0, pi):
                c.line([p, (p[0] + 76 * c_(an[i] + b_), p[1] + 76 * s_(an[i] + b_))], INK, 11, 0.75)
            d = -1 if CCW[i] else 1  # on the screen a growing angle is clockwise
            a0, a1 = (-0.95, -2.2) if CCW[i] else (-2.2, -0.95)
            arc(c, p, 100, -a0, -a1, GRY, 4, 0.9)
            e = (p[0] + 100 * c_(a1), p[1] + 100 * s_(a1))
            e0 = (p[0] + 100 * c_(a1 - 0.12 * d), p[1] + 100 * s_(a1 - 0.12 * d))
            c.arrow(*e0, *e, GRY, 4, 18)
            c.circ(*p, 20, fill=WHITE)
            c.text(p[0], p[1] + 10, str(i + 1), 30, INK, True, 'c')


def bars(c, x, y0, h1, f, hot, u, col=ACT):
    for i in range(4):
        q = x + 45 + i * 116
        h = h1 * f[i]
        c.rrect(q - 34, y0 - h, 72, h, 7, fill=col if hot[i] and u > 0.05 else SENSE)
        c.text(q + 2, y0 + 42, str(i + 1), 32, INK, True, 'c')
    c.line([(x, y0 - h1), (x + 470, y0 - h1)], GRY, 4, 1, [4, 12])
    c.line([(x, y0 + 1), (x + 470, y0 + 1)], GRY, 3)


# FIGURE B1_part2_topic4_orders.gif | slide "Four propellers: up, forwards, sideways" | B1.4
#        only this one: python3 B1/B1_part2_animations_quadrotor.py orders
if do('orders'):
    W, H = 1240, 640
    L = [
        ('up', 'all four faster', (1, 1, 1, 1), 'z'),
        ('forwards', '3 and 4 faster: the nose goes down', (-1, -1, 1, 1), 'p'),
        ('to the right', '1 and 3 faster: it leans to the right', (1, -1, 1, -1), 'r'),
    ]
    fr = []
    n = 38
    an = np.zeros(4)
    for t, sub, m, kd in L:
        for k in range(n):
            u = ease(min(1, k / 9)) * (1 - ease(max(0, (k - 31) / 7)))
            f = np.array([1 + 0.30 * u * q for q in m])
            an += f * 0.55 * np.array([-1, 1, 1, -1])
            hot = [q > 0 for q in m]
            c = Cv(W, H)
            c.rrect(1, 1, 700, H - 2, 18, fill=LT)
            c.text(24, 48, t, 37, INK, True)
            c.text(24, 86, sub, 30, GRY)
            clipbox(c, 3, 96, 696, H - 99)
            grid(c, 3, 96, 696, H - 99, 70)
            o = (350 + (50 * u if kd == 'r' else 0), 384 - (42 * u if kd == 'p' else 0))
            top_view(c, o, 0, 0.90 + 0.10 * u * (kd == 'z'), an, hot, u)
            c.c.restore()
            c.text(676, 48, 'front is up', 28, GRY, False, 'r')
            c.rrect(721, 1, 518, H - 2, 18, fill=LT)
            c.text(745, 48, 'Push of each propeller', 35, INK, True)
            c.text(745, 86, 'dotted line: hovering', 29, GRY)
            bars(c, 745, 560, 205, f, hot, u)
            fr.append(c.arr())
    fr = fr[n + 18 :] + fr[: n + 18]
    write_gif(fr, GIF + 'B1_part2_topic4_orders.gif', 16, 64, dither='none')

# FIGURE B1_part2_topic4_yaw.gif | slide "Turning on the spot: the air pushes back" | B1.4
#        only this one: python3 B1/B1_part2_animations_quadrotor.py yaw
if do('yaw'):
    W, H = 1240, 640
    fr = []
    n = 48
    an = np.zeros(4)
    m = np.array([-1, 1, 1, -1])
    yaw, rate = 0.0, 0.0
    for s in (0, 1):
        for k in range(n):
            u = ease(min(1, k / 9)) * (1 - ease(max(0, (k - 40) / 7))) if s else 0
            f = 1 + 0.30 * u * m
            an += f * 0.55 * np.array([-1, 1, 1, -1])
            rate += (0.024 * u - (rate if not s else 0) * 0.3) if s else 0
            yaw = 0.62 * ease(max(0, (k - 5) / 42)) if s else 0
            hot = [bool(s and q > 0) for q in m]
            c = Cv(W, H)
            c.rrect(1, 1, 700, H - 2, 18, fill=LT)
            c.text(24, 48, 'turning left' if s else 'hovering', 37, INK, True)
            c.text(24, 86, '2 and 3 faster, 1 and 4 slower' if s else 'all four equally fast', 30, GRY)
            clipbox(c, 3, 96, 696, H - 99)
            grid(c, 3, 96, 696, H - 99, 70)
            top_view(c, (350, 384), yaw, 0.90, an, hot, u)
            if s and k > 6:
                arc(c, (350, 384), 250, pi / 2 + 0.05, pi / 2 + 0.05 + yaw, THINK, 9)
            c.c.restore()
            c.rrect(721, 1, 518, H - 2, 18, fill=LT)
            c.text(745, 48, 'How the air turns the body', 35, INK, True)
            c.text(745, 86, 'against each propeller', 29, GRY)
            for i in range(4):
                y = 170 + i * 88
                left = not CCW[i]
                L_ = 150 * f[i]
                x = 985
                col = ACT if hot[i] and u > 0.05 else SENSE
                c.text(745, y + 11, str(i + 1), 34, INK, True)
                c.arrow(x, y, x + (-L_ if left else L_), y, col, 13, 32)
            c.line([(985, 130), (985, 470)], GRY, 3)
            c.text(830, 506, 'left', 30, GRY, False, 'c')
            c.text(1135, 506, 'right', 30, GRY, False, 'c')
            c.text(745, 582, 'sum:', 34, INK, True)
            c.text(835, 582, 'zero' if u < 0.05 else 'to the left', 38, GRN if u < 0.05 else ACT, True)
            fr.append(c.arr())
    fr = fr[n + 34 :] + fr[: n + 34]
    write_gif(fr, GIF + 'B1_part2_topic4_yaw.gif', 16, 64, dither='none')

# FIGURE B1_part2_slide17_topic4_tilt.gif
#        B1, part 2, slide 17 "To go there, lean" | topic B1.4 Drones | book: Figure 11.7 (page 165)
#        only this one: python3 B1/B1_part2_animations_quadrotor.py tilt
if do('tilt'):
    # a smooth path (least jerk) over 3.2 m in 2.6 s, a pause of half a second, and back. (In the pause the drone drifts back by about 10 cm.) The loops know it in advance, as in B1.G16
    def way(t, t0, a, b, D=2.6):
        u = min(1, max(0, (t - t0) / D))
        return a + (b - a) * (10 * u**3 - 15 * u**4 + 6 * u**5), (b - a) * (30 * u**2 - 60 * u**3 + 30 * u**4) / D, (b - a) * (60 * u - 180 * u**2 + 120 * u**3) / D**2

    def goal(t):
        q = way(t, 3.0, -1.6, 1.6) if t < 6.1 else way(t, 6.1, 1.6, -1.6)
        return (q[0], 0, 1.0), (q[1], 0, 0), (q[2], 0, 0)

    lg, cr = fly(T=10.4, ref=goal)
    t = lg[:, 0]
    W, H = 1240, 640
    sc = 170.0
    fr = []
    i0 = int(2.7 / 0.004)
    # start at the first goal: skip the climb
    x = lg[:, 4]
    z = lg[:, 6]
    pit = lg[:, 10]
    v = np.gradient(x, t)
    print('max tilt', np.degrees(abs(pit)).max(), 'max v', abs(v[i0:]).max(), 'x from', x[i0:].min(), 'to', x[i0:].max(), 'at the end', x[-1])
    for n, i in enumerate(range(i0, len(t), 14)):
        c = Cv(W, H)
        c.rrect(1, 1, 1238, 420, 18, fill=LT)
        clipbox(c, 3, 3, 1234, 416)
        grid(c, 3, 3, 1234, 416, 85, 20, 20)
        X = lambda px, pz: (620 + px * sc * 1.72, 430 - pz * sc * 1.05 - 10)
        g = 1.6 if 3.0 <= t[i] < 6.1 else -1.6
        c.circ(*X(g, 1.0), 13, stroke=GRN, w=6)
        c.circ(*X(-g, 1.0), 7, fill=LINE)
        p = X(x[i], z[i])
        a = pit[i]
        F = lg[i, 12] / 9.81
        L_ = 120 * F
        up = (s_(a), -c_(a))
        q = (p[0] + up[0] * 36, p[1] + up[1] * 36)
        e = (q[0] + up[0] * L_, q[1] + up[1] * L_)
        c.line([e, (q[0], e[1])], THINK, 3, 0.0)
        quad_side(c, p, a, 1.05, ph=n)
        c.arrow(*q, *e, ACT, 9, 28)
        if abs(e[0] - q[0]) > 20:
            c.arrow(q[0], e[1] - 0, e[0], e[1], THINK, 7, 20)
        c.line([q, (q[0], e[1])], GRY, 3, 1, [4, 9])
        c.c.restore()
        c.text(24, 46, 'To move sideways, a drone must tilt', 35, INK, True)
        c.text(1216, 46, f'tilt {mi(f"{math.degrees(a):+.0f}")}°', 36, ACT, True, 'r')
        st = 'speeds up' if a * v[i] > 0.02 else 'brakes: it leans back' if a * v[i] < -0.02 else ''
        c.text(1216, 88, st, 30, GRY, False, 'r')
        for j, (nm, ser, col, s_y) in enumerate((('speed', v, SENSE, 20.0), ('tilt', np.degrees(pit), ACT, 2.2))):
            x0 = j * 625
            c.rrect(x0 + 1, 435, 612, 204, 18, fill=LT)
            c.text(x0 + 24, 474, nm, 30, col, True)
            y0 = 545
            c.line([(x0 + 24, y0), (x0 + 590, y0)], GRY, 2)
            Y = lambda q_: y0 - max(-85, min(85, q_ * s_y * (1.6 if j == 0 else 1.4)))
            idx = np.arange(i0, len(t), 14)
            XX = lambda ii: x0 + 24 + (ii - i0) / (len(t) - i0) * 566
            c.line([(XX(q_), Y(ser[q_])) for q_ in idx], (0.78, 0.82, 0.86), 5)
            c.line([(XX(q_), Y(ser[q_])) for q_ in idx if q_ <= i], col, 7) if n > 1 else None
            c.circ(XX(i), Y(ser[i]), 10, fill=col, stroke=WHITE, w=3)
        fr.append(c.arr())
    fr = fr[13:] + fr[:13]
    write_gif(fr, GIF + 'B1_part2_slide17_topic4_tilt.gif', 18, 64, dither='none')

# FIGURE B1_part2_slide22_topic4_fail.gif
#        B1, part 2, slide 22 "What if one propeller stops?" | topic B1.4 Drones
#        only this one: python3 B1/B1_part2_animations_quadrotor.py fail
if do('fail'):
    W, H = 1240, 600
    sc = 190.0
    fr = []
    tf = 2.0
    L = [('All four turn', None, GRN), ('Propeller 1 stops', (0, tf), ACT)]
    O = []
    tilt = lambda r, p: math.acos(math.cos(r) * math.cos(p))  # angle between the axis of the drone and the vertical line
    for nm, f, col in L:
        lg, cr = fly(T=3.4, goals=lambda t: (0, 0, 1.7), start=((0, 0, 1.7), (0, 0, 0)), fail=f)  # it hovers from the beginning
        O.append(lg)
        print(nm, cr, lg[-1, 0], lg[-1, 4:7])
    ts = np.arange(1.55, 3.4, 0.022)
    g = O[1]
    tend = g[-1, 0]
    tail = []
    # after the simulation stops (tilt over 75 deg) keep falling freely with the last rotation
    for n, t in enumerate(ts):
        c = Cv(W, H)
        for i, ((nm, f, col), lg) in enumerate(zip(L, O)):
            x0 = i * 630
            panel(c, x0, 610, H, nm, '', col)
            clipbox(c, x0 + 3, 60, 604, H - 63)
            [c.line([(x0, 540 - j * sc * 0.5), (x0 + 610, 540 - j * sc * 0.5)], LINE, 2) for j in range(1, 5)]
            c.line([(x0, 543), (x0 + 610, 543)], GRY, 5)
            j = np.searchsorted(lg[:, 0], t)
            if j < len(lg):
                x, y, z, r, p = lg[j, 4], lg[j, 5], lg[j, 6], lg[j, 9], lg[j, 10]
            else:
                q = lg[-1]
                q0 = lg[-6]
                dt = q[0] - q0[0]
                vv = (q[4:7] - q0[4:7]) / dt
                wt = (tilt(q[9], q[10]) - tilt(q0[9], q0[10])) / dt
                hit = (vv[2] + math.sqrt(vv[2] ** 2 + 19.6 * (q[6] - 0.12))) / 9.8  # time until it touches the ground; there it stays
                d = min(t - q[0], hit)
                x = q[4] + vv[0] * d
                z = max(0.12, q[6] + vv[2] * d - 4.9 * d * d)
                a1 = tilt(q[9], q[10]) + wt * d * (z > 0.13)
            a = (r if abs(r) > abs(p) else p) if f is None else tilt(r, p) if j < len(lg) else a1
            if f and z <= 0.13:
                a = math.copysign(pi * 0.93, a)
            ox = x0 + 305 + x * sc
            o = (ox, 540 - z * sc - 18)
            dead = bool(f) and t > tf
            quad_side(c, o, a, 0.92, ph=n, body=INK, prop=SENSE)
            if dead:
                with At(c, o, -a, 0.92):
                    c.rrect(92 - 56, -33, 112, 11, 4, fill=LT)
                    c.rrect(92 - 54, -31, 108, 7, 3.5, fill=ACT)
            c.c.restore()
            c.text(x0 + 586, 46, f'{t-tf:.2f} s'.replace('-', '−') if f else '', 34, GRY, True, 'r')
            tx = (
                'hovers'
                if f is None
                else ('lift and turning forces balance' if not dead else f'tilt {min(180,abs(math.degrees(a))):.0f}°' if z > 0.13 else 'on the ground')
            )
            c.text(x0 + 24, 584, tx, 31, INK if not dead else ACT, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part2_slide22_topic4_fail.gif', 14, 64, dither='none', hold_last=16)
if do('ch'):
    J['inner'] = {}
    for r in (250, 25, 10):
        lg, cr = fly(INNER_RATE=r, T=6 if r != 10 else 8, goals=lambda t: (0, 0, 1.0) if t < 2 else (1.0, 0, 1.0))
        k = lg[(lg[:, 0] >= 1.5) & (lg[:, 0] <= 4.5)][::10]
        J['inner'][str(r)] = dict(
            t=[round(float(q), 3) for q in k[:, 0] - 2], a=[round(math.degrees(q), 2) for q in k[:, 10]], x=[round(float(q), 3) for q in k[:, 4]]
        )
        print(r, cr, lg[-1, 0], max(J['inner'][str(r)]['a']))
    # hover: ideal power, four propellers of 10 inch; mass 1 kg
    rho = 1.225
    A = 4 * pi * (0.254 / 2) ** 2
    P = lambda m, A=A: math.sqrt((m * 9.81) ** 3 / (2 * rho * A))
    print('10 inch', P(1.0))
    m0 = 0.8
    eta = 0.5
    e = 200 * 3600
    bm = np.arange(0.05, 3.01, 0.05)
    J['bat'] = dict(m=[round(float(q), 2) for q in bm], t=[round(q * e / (P(m0 + q) / eta) / 60, 2) for q in bm])
    i = int(np.argmax(J['bat']['t']))
    print('best battery', bm[i], J['bat']['t'][i], [(q, J['bat']['t'][int(round(q / 0.05)) - 1]) for q in (0.2, 0.4, 0.8, 1.6, 2.4)])
    J['disc'] = []
    for d in (5, 10, 15, 20, 28):
        AA = 4 * pi * (d * 0.0254 / 2) ** 2
        J['disc'].append([d, round(P(1.0, AA), 1)])
    # one big rotor with the same outer size
    print(J['disc'])
    json.dump(J, open(CH, 'w'))
