"""Every number of the deck A5_2, recomputed. Also writes the data of the charts (A5_part2_chart_data.json).

    .venv/bin/python A5/A5_part2_numbers.py              # all blocks
    .venv/bin/python A5/A5_part2_numbers.py cell heat    # only these blocks

The mistakes in robot files are measured by A5_part2_robot_file_tests.py, the trips of the courier by
A5_part2_battery_simulation.py (without Webots) and by the exercise itself (with Webots).
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import json, math
import numpy as np
from scipy.interpolate import PchipInterpolator

G = 9.81
pi = math.pi
JP = ROOT + '/A5/A5_part2_chart_data.json'
J = json.load(open(JP))
which = sys.argv[1:]
do = lambda n: not which or n in which
r = lambda x, n=2: [None if v is None else round(float(v), n) for v in x]


def head(t):
    print('\n== ' + t)


# ---------------------------------------------------------------- the courier (same formulas as tools.py of the exercise)
def force(v, load=0, slope=0.0):
    return (40 + load) * G * (0.03 + slope) + 4 * v * v


def power(v, load=0, slope=0.0, base=40.0):
    return base + max(0.0, force(v, load, slope) * v / 0.6)


# ---------------------------------------------------------------- a typical NMC cell of 4.5 Ah (own curve, not from a data sheet)
OCV = PchipInterpolator([0, 0.03, 0.08, 0.15, 0.3, 0.5, 0.7, 0.85, 1.0], [2.6, 3.05, 3.3, 3.42, 3.58, 3.72, 3.92, 4.06, 4.2])
LFP = PchipInterpolator([0, 0.03, 0.08, 0.15, 0.3, 0.5, 0.7, 0.9, 0.97, 1.0], [2.5, 2.95, 3.13, 3.21, 3.27, 3.295, 3.315, 3.335, 3.36, 3.45])
Q, R0 = 4.5, 0.015

if do('words'):
    head('A5.3 V, Ah, Wh, W')
    print('cell', 4.5 * 3.6, 'Wh; pack 10S2P', 20 * 16.2, 'Wh,', 36 * 9, ' TurtleBot3', round(11.1 * 1.8, 2), 'Wh ->', round(11.1 * 1.8 / 2.5, 1), 'W')
    print('Spot 564 Wh in 1.5 h =', 564 / 1.5, 'W; battery 5.2 kg =', round(564 / 5.2, 1), 'Wh/kg; TB3 energy per hour 8 Wh')
    print('compare: 2 h: TB3', 2 * 8, 'Wh, Spot', 2 * 376, 'Wh')
    print('courier 36 Wh at 66 W =', round(36 / 66 * 60, 1), 'min; standing 40 W', 36 / 40 * 60, '; +60 W', round(36 / 126 * 60, 1))
    print('324 Wh lift', round(324 * 3600 / G / 1000 / 100, 2), 't by 100 m')
    for n, a, b in (('NMC', 150, 220), ('LFP', 90, 120)):
        print(n, '500 Wh weigh', round(500 / b, 1), 'to', round(500 / a, 1), 'kg of cells')
    print('500 Wh as Spot pack', round(500 / (564 / 5.2), 1), 'kg')

if do('cell'):
    head('A5.3 C-rate, voltage under load')
    print('36 Wh courier at 66 W: C =', round(66 / 36, 2), ' at 237 W:', round(237 / 36, 1), ' 9 Ah pack: 1C = 9 A, 5C = 45 A')
    R = 10 * R0 / 2
    print('pack resistance', R, 'ohm; at 9 A', 9 * R, 'V; at 60 A', 60 * R, 'V; heat', 60 * 60 * R, 'W; at 9 A', 81 * R, 'W')
    s = np.linspace(0, 1, 101)
    full = 10 * OCV(1 - s)
    d = dict(q=r(100 * s, 0))
    for I in (5, 60):
        v = full - I * R
        d[str(I)] = r([x if x > 27 else None for x in v])
        f = np.linspace(0, 1, 100001)
        k = np.argmax(10 * OCV(1 - f) - I * R < 30)
        print(' ', I, 'A: 30 V reached after', round(100 * f[k], 2), '% used; at 50 %', round(v[50], 1))
    J['sag'] = d

if do('dip'):
    head('A5.3 the computer restarts when the robot starts (own simulation)')
    # battery 3S, total resistance of cells, plug and cable; two DC motors that start together; computer 20 W
    Rb, Rm, kt, Iw = 0.13, 1.1, 0.055, 0.00030
    out = {}
    dt = 1e-5
    t = np.arange(-0.05, 0.35, dt)
    for name, V0 in (('full', 12.6), ('low', 10.8)):
        w = 0.0
        V = []
        Ia = []
        for x in t:
            # V = V0 - Rb (2 Im + 20 W / V) with Im = (V - kt w) / Rm: a quadratic equation for V
            a = 1 + (2 * Rb / Rm if x >= 0 else 0)
            b = V0 + (2 * Rb * kt * w / Rm if x >= 0 else 0)
            v = (b + math.sqrt(b * b - 4 * a * Rb * 20)) / (2 * a)
            Im = (v - kt * w) / Rm if x >= 0 else 0.0
            w += dt * (kt * Im - 0.02) / Iw if x >= 0 else 0
            V.append(v)
            Ia.append(2 * Im)
        V = np.array(V)
        below = (V < 9.0).sum() * dt * 1000
        print(name, 'rest', round(V[0], 2), 'lowest', round(V.min(), 2), 'V; current', round(max(Ia), 1), 'A; below 9 V for', round(below), 'ms; end', round(V[-1], 2))
        out[name] = r(V[::200])
    out['t'] = r(t[::200] * 1000, 1)
    J['dip'] = out

if do('packs'):
    head('A5.3 series, parallel, 48 V')
    print('10S2P: 36 V, 9 Ah, 324 Wh, full', 42.0, 'V, empty', 25.0, '; 10S1P 162 Wh; 1S10P', 3.6 * 10 * 4.5)
    print('3S full', 12.6, ' 6S', 25.2, ' 13S nominal', round(13 * 3.6, 1), 'full', round(13 * 4.2, 1), ' 14S', round(14 * 4.2, 1))
    for V in (12, 24, 48):
        I = 480 / V
        print(V, 'V: 480 W =', I, 'A; cable 20 mOhm loses', I * I * 0.02, 'W, drop', I * 0.02, 'V')
    print('weakest cell: 82 % of 9 Ah =', 0.82 * 9)

if do('speed'):
    head('A5.3 cost of a kilometre, best speed')
    for v in (0.5, 1, 1.5, 2):
        print(v, 'm/s flat', round(power(v)), 'W', round(power(v) / 3.6 / v, 1), 'Wh/km; uphill', round(power(v, 0, 0.08)), round(power(v, 0, 0.08) / 3.6 / v, 1))
    vb = (40 * 0.6 / 8) ** (1 / 3)
    print('best', round(vb, 2), round(power(vb) / 3.6 / vb, 1), ' with 100 W', round((100 * 0.6 / 8) ** (1 / 3), 2))
    v = np.arange(0.3, 2.51, 0.05)
    J['speed'] = dict(
        v=r(v), all=r([power(x) / 3.6 / x for x in v], 1), comp=r([40 / 3.6 / x for x in v], 1), mot=r([(power(x) - 40) / 3.6 / x for x in v], 1)
    )
    print('of 1 km at 1 m/s: computer', round(40 / 3.6, 1), 'motors', round((power(1) - 40) / 3.6, 1), '; at 0.5', round(40 / 1.8, 1), round((power(0.5) - 40) / 1.8, 1))
    for a in (0, 10, 25, 60):
        print('  +%d W: %.0f min driving at 1 m/s' % (a, 36 / (power(1) + a) * 60))
    print('label: 36 x 0.9 =', 36 * 0.9, ' x 0.8 =', round(36 * 0.72, 1), ' x 0.75 =', round(36 * 0.54, 1), 'Wh =', round(36 * 0.54 / 66 * 60), 'min')

if do('home'):
    head('A5.3 the way home, piece by piece (1 m/s)')
    for D in (400, 700):
        f, u = max(0, D - 400) * power(1) / 3600, min(D, 400) * power(1, 0, 0.08) / 3600
        print(D, 'm: flat %.1f + up %.1f = %.1f, with reserve 3: %.1f Wh' % (f, u, f + u, f + u + 3))
    print('400 m down', round(400 * 40 / 3600, 1), 'Wh')

if do('cold'):
    head('A5.3 cold (battery model of the exercise)')
    import A5_part2_battery_simulation as S

    d = {}
    for name, cold, P in (('warm', False, 66.2), ('cold', True, 66.2), ('coldhill', True, 118.7)):
        b = S.T.Battery(36.0, cold)
        q, v, ran = [], [], 1
        while ran == 1:  # s; less than 1 when the battery switches off
            ran = b.take(P, 1)
            q.append(b.used)
            v.append(b.volt * 6)
        print(name, P, 'W: stops after', round(b.used, 1), 'Wh; gauge', round(36 - b.used, 1))
        d[name] = [r(q), r(v)]
    x = np.arange(0, 36.1, 0.5)
    J['cold'] = dict(x=r(x, 1))
    for n in d:
        J['cold'][n] = [round(float(np.interp(a, *d[n])), 2) if a <= d[n][0][-1] else None for a in x]

if do('trip'):
    head('exercise: gauge over distance (battery model of the exercise, without Webots)')
    import A5_part2_battery_simulation as S

    x = np.arange(0, 1201, 10)
    d = dict(x=r(x, 0))
    for name, rule in (('half', S.half), ('rule', S.smart(1, 0, 3))):
        tr = []
        print(name, S.words(S.drive(rule, trace=tr)))
        turn = max(a for a, b, h in tr)  # the farthest point belongs to both ways
        for way in (False, True):
            q = sorted((a, b) for a, b, h in tr if h == way or a == turn)
            X_, Y_ = zip(*q)
            d[name + ('_home' if way else '_out')] = [round(float(np.interp(a, X_, Y_)), 2) if X_[0] - 5 <= a <= X_[-1] + 5 else None for a in x]
    J['trip'] = d

if do('charge'):
    head('A5.3 charging as working time (Spot: 90 min run; 80 % in 50 min, 100 % in 2 h, data sheet)')
    print('full', round(90 / (90 + 120) * 100), '%; to 80 %:', round(72 / (72 + 50) * 100), '%; swap 3 min', round(90 / 93 * 100), '%')
    print('8 h: ', [round(8 * x, 1) for x in (90 / 210, 72 / 122, 90 / 93)], 'h of work')

if do('gap'):
    head('A5.4 gap between a turning square top and a wall')
    a = np.arange(0, 91, 1)
    half = 150
    reach = half * (np.cos(np.radians(a % 90)) + np.sin(np.radians(a % 90)))
    J['gap'] = dict(a=r(a, 0), near=r(225 - reach, 1), far=r(245 - reach, 1))
    print('corner', round(half * 2**0.5, 1), 'mm; wall at 225:', 225 - half, '->', round(225 - half * 2**0.5, 1), '; wall at 245', 245 - half, '->', round(245 - half * 2**0.5, 1))
    print('angle where the near gap is below 25 mm: from', a[np.argmax(225 - reach < 25)], 'to', 90 - a[np.argmax(225 - reach < 25)])

if do('pad'):
    head('A5.4 padding')
    for k in (75e3, 10e3):
        print(k, 'N/m: F', round(math.sqrt(4 * k)), 'N; t', round(1e3 * pi * math.sqrt(4 / k)), 'ms; way', round(1e3 * math.sqrt(4 / k), 1), 'mm')
    print('half speed', round(0.5 * math.sqrt(4 * 75e3)), ' quarter mass', round(math.sqrt(75e3)), ' quarter stiffness', round(math.sqrt(4 * 75e3 / 4)))
    for n, A in (('palm 8 x 10 cm', 80), ('edge 1 mm x 5 cm', 0.5)):
        print('  200 N on', n, '=', round(200 / A, 1), 'N/cm2')

if do('heat'):
    head('A5.4 heat')
    H = json.load(open(ROOT + '/A5/A5_part2_heat_simulation.json'))
    for k, s in (('a', 'sa'), ('b', 'sb')):
        print(k, 'final', round(H[s], 1), 'after 60 min', H[k][-1], ' K/W', round((H[s] - 25) / 10, 2))
    J['heat'] = dict(t=H['t'], a=H['a'], b=H['b'])
    print('3 K/W, 10 W, 25 °C ->', 25 + 30, '; 35 °C outside ->', 65, '; 20 W ->', 25 + 60)
    print('sun on a top of 0.5 x 0.4 m:', 1000 * 0.2, 'W; dark 0.9:', 180, ' white 0.25:', 50)
    # computer that slows down
    for outside, fan in ((25, 0), (40, 0), (40, 1)):
        Rt, C = (3.5 if not fan else 2.2), 150.0
        T, sp, dt = float(outside), 1.0, 2.0
        TT, SS = [], []
        t = np.arange(0, 3601, dt)
        done = 0
        for x in t:
            P = 3 + 12 * sp
            T += dt * (P - (T - outside) / Rt) / C
            sp = min(1.0, max(0.3, 1 - 0.14 * (T - 80)))  # 100% at 80 °C, falls evenly to 30% at 85 °C
            TT.append(T)
            SS.append(sp)
            done += sp * dt
        SS = np.array(SS)
        k = int(np.argmax(SS < 0.99)) if (SS < 0.99).any() else -1
        print('outside', outside, 'fan', fan, 'T end', round(T, 1), 'speed end', round(100 * SS[-300:].mean()), '%; slows after', round(t[k] / 60, 1) if k > 0 else None, 'min')
        J['thr%d%d' % (outside, fan)] = dict(T=r(TT[::60], 1), s=r(100 * SS[::60], 0))
    J['thr_t'] = r(t[::60] / 60, 0)

if do('breath'):
    head('A5.4 a closed box breathes; A5.G19')
    es = lambda T: 6.1094 * math.exp(17.625 * T / (243.04 + T))  # hPa, Alduchov and Eskridge 1996
    dew = lambda T, h: (lambda g: 243.04 * g / (17.625 - g))(math.log(h) + 17.625 * T / (243.04 + T))
    rho = lambda e, T: 100 * e / (461.5 * (T + 273.15)) * 1000  # g/m3
    p = 1013
    print('sealed box 60 -> 15 °C:', round(p * 288.15 / 333.15), 'hPa, missing', round(p * (1 - 288.15 / 333.15)), 'hPa; on a lid of 200 cm2', round(100 * p * (1 - 288.15 / 333.15) * 0.02), 'N')
    print('10 litres with a hole: breathes in', round(10 * (1 - 288.15 / 333.15), 2), 'litres of the cool air outside; in ten minutes', round(1 - 288.15 / 333.15, 3), 'litres per minute')
    for T, h in ((25, 0.6), (30, 0.7), (20, 0.5)):
        print(T, '°C', h, 'dew point', round(dew(T, h), 1), ' water', round(rho(h * es(T), T), 1), 'g/m3')
    for Tn in (10, 5, 0):
        e = es(Tn)
        print('  box closed at 25 °C, 60 %, cooled to', Tn, ': water in air', round(rho(0.6 * es(25), 25), 1), '->', round(rho(e, Tn), 1), 'g/m3; from 10 l', round((rho(0.6 * es(25), 25) - rho(e, Tn)) * 10, 0), 'mg')
    t = np.linspace(0, 25, 25001)
    w0 = rho(0.6 * es(25), 25)
    on = t[np.argmax([rho(es(x), x) >= w0 for x in t])]
    print('  closed box, 25 °C and 60 %: the water per cubic metre stays', round(w0, 2), 'g; drops below', round(on, 2), '°C (dew point at constant pressure', round(dew(25, 0.6), 2), ')')
    J['box'] = dict(T=[0, *range(2, 17, 2), round(float(on), 1), 25], w=r([rho(es(x), x) for x in (0, *range(2, 17, 2))] + [w0, w0], 2))
    T = np.arange(0, 41, 1)
    J['dew'] = dict(T=r(T, 0), sat=r([rho(es(x), x) for x in T], 1), h60=r([0.6 * rho(es(x), x) for x in T], 1))

if do('iner'):
    head('A5.6 inertia')
    I = 1 * 0.1**2 / 6
    print('cube 1 kg 10 cm', round(I, 5), '; "1 1 1" is', round(1 / I), 'times too much; box size for 1 kg', round(math.sqrt(6), 2), 'm')
    print('test torque 0.0025 Nm, 3 s: right', round(math.degrees(0.5 * 0.0025 / I * 9)), 'deg; with 1.0', round(math.degrees(0.5 * 0.0025 * 9), 2), 'deg')

if do('G11'):
    head('A5.G11 circuit of a cell')
    print('largest power of the cell', round(3.6**2 / 4 / R0), 'W at', 3.6 / 2 / R0, 'A; at 45 A:', 45 * (3.6 - 45 * R0), 'W, heat', round(45 * 45 * R0, 1), 'W')
    R1, C1 = 0.010, 3000.0
    I, tau, on = 13.5, R1 * C1, 150.0  # the load is on from 0 to 150 s
    slow = lambda x: 0.0 if x <= 0 else I * R1 * (1 - math.exp(-min(x, on) / tau)) * math.exp(-max(0.0, x - on) / tau)  # V over R1
    # the moments of switching are in the list twice: just before and just after the jump
    L = [(x, 0) for x in np.arange(-30, 1, 2.0)] + [(x, I) for x in np.arange(0, on + 1, 2.0)] + [(x, 0) for x in np.arange(on, 301, 2.0)]
    t, V = [x for x, i in L], [3.72 - i * R0 - slow(x) for x, i in L]
    J['step'] = dict(t=r(t, 0), v=r(V, 3))
    print('just after switching on', round(3.72 - I * R0, 4), 'V; before switching off', round(3.72 - I * R0 - slow(on), 4), 'V, after', round(3.72 - slow(on), 4), 'V')
    print('13.5 A: at once', round(I * R0 * 1000), 'mV, slowly', round(I * R1 * 1000), 'mV, tau', R1 * C1, 's; end', round(min(V), 3))
    print('measure on the robot: 24.6 V at 2 A, 23.1 V at 14 A ->', round((24.6 - 23.1) / 12 * 1000), 'mOhm')

if do('G12'):
    head('A5.G12 how full')
    print('slope NMC 40..60 %:', round(float(OCV(0.6) - OCV(0.4)) / 20 * 1000, 1), 'mV per 1 %; LFP', round(float(LFP(0.6) - LFP(0.4)) / 20 * 1000, 2), 'mV per 1 %')
    print('error of 5 mV: NMC', round(5 / (float(OCV(0.6) - OCV(0.4)) / 20 * 1000), 1), '%, LFP', round(5 / (float(LFP(0.6) - LFP(0.4)) / 20 * 1000), 1), '%')
    s = np.linspace(0, 1, 51)
    J['ocv'] = dict(s=r(100 * s, 0), nmc=r(OCV(s), 3), lfp=r(LFP(s), 3))
    # counting against a Kalman filter: wrong start, current sensor 0.1 A wrong
    rng = np.random.default_rng(1)
    dt, n = 10.0, 900
    true, cnt, z, v1, P = 0.90, 0.70, np.array([0.70, 0.0]), 0.0, np.diag([0.04, 1e-4])
    R1, C1 = 0.010, 3000.0
    A = np.diag([1, 1 - dt / (R1 * C1)])
    T_, X_, C_, K_ = [0.0], [100 * true], [100 * cnt], [100 * z[0]]
    for k in range(n):
        i = 1.5 + 1.0 * math.sin(k / 25) + (1.0 if (k // 60) % 3 == 0 else 0)
        i *= 0.75
        true -= i * dt / 3600 / Q
        v1 += dt * (i / C1 - v1 / (R1 * C1))
        y = float(OCV(true)) - i * R0 - v1 + rng.normal(0, 0.005)
        im = i + 0.10
        cnt -= im * dt / 3600 / Q
        z = A @ z + np.array([-im * dt / 3600 / Q, im * dt / C1])
        P = A @ P @ A.T + np.diag([2e-8, 1e-8])
        Hh = np.array([float(OCV.derivative()(np.clip(z[0], 0.01, 1))), -1.0])
        S = Hh @ P @ Hh + 0.01**2
        Kk = P @ Hh / S
        z = z + Kk * (y - (float(OCV(np.clip(z[0], 0, 1))) - im * R0 - z[1]))
        P = (np.eye(2) - np.outer(Kk, Hh)) @ P
        if (k + 1) % 20 == 0:
            T_.append((k + 1) * dt / 60), X_.append(100 * true), C_.append(100 * cnt), K_.append(100 * z[0])
    e = np.abs(np.array(K_) - X_)
    print('after', round(n * dt / 60), 'min: true', round(X_[-1], 1), 'counted', round(C_[-1], 1), 'filter', round(K_[-1], 1), '; filter within 2 % after', T_[int(np.argmax(e < 2))], 'min; error counting', round(X_[-1] - C_[-1], 1), '; largest filter error in the 2nd half', round(e[len(e) // 2 :].max(), 1))
    J['kal'] = dict(t=r(T_, 1), true=r(X_, 1), cnt=r(C_, 1), kal=r(K_, 1))
    print('current sensor 0.1 A wrong for 8 h:', round(0.8 / 9 * 100, 1), '% of a 9 Ah pack')

if do('G13'):
    head('A5.G13 charging')
    R1 = 0.030  # total resistance while charging, slow effects included
    t, s, I, L = 0.0, 0.0, 4.5, []
    dt = 10.0
    while True:
        i = min(4.5, (4.2 - float(OCV(min(1, s)))) / R1)
        if s > 0.5 and i < 0.225:
            break
        L.append((t / 60, 100 * s, i, float(OCV(min(1, s))) + i * R1))
        s += i * dt / 3600 / Q
        t += dt
    L = np.array(L)
    k = int(np.argmax(L[:, 2] < 4.49))
    print('constant current until', round(L[k, 0]), 'min,', round(L[k, 1]), '%; 80 % after', round(L[np.argmax(L[:, 1] >= 80), 0]), 'min; end', round(L[-1, 0]), 'min', round(L[-1, 1]), '%')
    J['cccv'] = dict(t=r(L[::18, 0], 0), s=r(L[::18, 1], 1), i=r(L[::18, 2], 2), v=r(L[::18, 3], 3))
    # best point to stop: Spot, two points of the data sheet, shape assumed: straight to 80 %, then exponential
    tc = lambda s: 50 * s / 0.8 if s <= 0.8 else 50 + 70 * (math.log(0.21 / (1.01 - s)) / math.log(21))
    for over in (0, 5, 20):
        S = np.linspace(0.1, 1, 181)
        W = [90 * x / (90 * x + tc(x) + over) for x in S]
        print('  way to the charger', over, 'min: best stop at', round(100 * S[int(np.argmax(W))]), '% share', round(100 * max(W), 1), '; full', round(100 * W[-1], 1))
    S = np.linspace(0.1, 1, 46)
    J['stop'] = dict(s=r(100 * S, 0), w5=r([100 * 90 * x / (90 * x + tc(x) + 5) for x in S], 1), w20=r([100 * 90 * x / (90 * x + tc(x) + 20) for x in S], 1))
    print('life, full charges counted by the charge that passed: 500 x 324 Wh =', round(500 * 324 / 1000), 'kWh; 3000 x 324 Wh =', round(3000 * 324 / 1000), 'kWh')

if do('G14'):
    head('A5.G14 thermal runaway')
    E_ = 16.2 * 3.6
    print('energy in a cell', round(E_, 1), 'kJ; heats 70 g (1.0 kJ/kgK) by', round(E_ / 0.070), 'K; pack', round(324 * 3.6), 'kJ')

if do('G15'):
    head('A5.G15 cables, fuses, capacitor')
    print('short circuit of the pack: 42 V /', '(0.075 + 0.010) =', round(42 / 0.085), 'A, power', round(42 * 42 / 0.085 / 1000, 1), 'kW')
    rho0 = 0.0175
    for A in (1.5, 2.5, 6):
        R = 2 * rho0 * 1.0 / A
        print(A, 'mm2, 1 m there and back:', round(1000 * R, 1), 'mOhm; at 20 A', round(20 * R, 2), 'V', round(400 * R, 1), 'W')
        for I in (494, 560):
            T, t = 25.0, 0.0
            while T < 160:
                T += 1e-4 * rho0 * 1e-6 * (1 + 0.0039 * (T - 20)) * (I / (A * 1e-6)) ** 2 / 3.45e6
                t += 1e-4
            print('   ', I, 'A heats the copper from 25 to 160 °C in', round(t, 3), 's; I²t', round(I * I * t), 'A²s')
    print('cables touch at the plug: 42 V / 0.075 ohm =', round(42 / 0.075), 'A')
    print('hold 25 W for 0.1 s: 11 -> 9 V', round(2 * 25 * 0.1 / (121 - 81) * 1000), 'mF; 36 -> 20 V', round(2 * 25 * 0.1 / (1296 - 400) * 1000, 1), 'mF')
    print('10 mF at 42 V through 100 ohm: first', 0.42, 'A, tau', 1.0, 's, after 5 s missing', round(42 * math.exp(-5), 2), 'V; through 50 mOhm:', 42 / 0.05, 'A')

if do('G16'):
    head('A5.G16 best speed, reserve')
    vb = (40 * 0.6 / 8) ** (1 / 3)
    for v in (0.5, 1, vb):
        print('cost of transport at', round(v, 2), round(power(v) / (40 * G * v), 3))
    print('base load x 8 -> speed x 2:', round((320 * 0.6 / 8) ** (1 / 3), 2))
    rng = np.random.default_rng(5)
    n = 100000
    need = lambda D, kr, dr, cap: 0
    D = 700.0
    kr, dr, eta, cap = (rng.normal(1, s, n) for s in (0.12, 0.10, 0.05, 0.04))
    P = lambda sl: 40 + np.maximum(0, (40 * G * (0.03 * kr + sl) + 4 * dr)) / (0.6 * eta)
    real = (300 * P(0) + 400 * P(0.08)) / 3600
    plan = (300 * power(1) + 400 * power(1, 0, 0.08)) / 3600
    short = real - plan + (1 - cap) * 36  # what the reserve has to cover
    q = np.percentile(short, [50, 90, 95, 99, 99.9])
    print('plan', round(plan, 1), 'Wh; reserve for 90, 95, 99, 99.9 %:', r(q[1:], 1), '; spread', round(short.std(), 2))
    x = np.arange(0, 7.1, 0.25)
    J['res'] = dict(x=r(x), p=r([100 * (short > a).mean() for a in x], 2))
    print('stranded with 1, 2, 3, 4, 5 Wh:', [round(100 * float((short > a).mean()), 1) for a in (1, 2, 3, 4, 5)], '%')

if do('G17'):
    head('A5.G17 hit and clamp')
    mu = lambda a, b: a * b / (a + b)
    for mh in (4.0, 75.0):
        m = mu(40, mh)
        print('40 kg against', mh, 'kg: reduced', round(m, 2), 'kg; F at 1 m/s, 20 N/mm', round(math.sqrt(m * 20e3)), 'N; energy', round(0.5 * m, 1), 'J')
    print('courier 40 kg at a wall with soft foam 10,000 N/m:', round(math.sqrt(40 * 1e4)), 'N, pressed in by', round(1000 * math.sqrt(40 / 1e4)), 'mm')
    print('against a wall', round(math.sqrt(40 * 20e3)), 'N;', 'energy', 20, 'J; way for 150 N', round(20 / 150, 3), 'm')
    print('motors at the wall: 12 Nm at wheels of 0.1 m =', 12 / 0.1, 'N')
    v = np.arange(0, 1.51, 0.05)
    J['clamp'] = dict(v=r(v), free=r(v * math.sqrt(mu(40, 4) * 20e3), 0), wall=r(v * math.sqrt(40 * 20e3), 0))

if do('G18'):
    head('A5.G18 thermal network')
    A = 2 * (0.2 * 0.128 + 0.2 * 0.1 + 0.128 * 0.1)
    Rw, Ri, Ro = 0.003 / (0.2 * A), 1 / (8 * A), 1 / (12 * A)
    print('box area', round(A, 3), 'm2; wall 3 mm plastic', round(Rw, 2), '; inside', round(Ri, 2), '; outside', round(Ro, 2), '; sum', round(Rw + Ri + Ro, 2), 'K/W -> 10 W', round(10 * (Rw + Ri + Ro)), 'K')
    print('in the sun, 20 W more into the outer wall:', round(10 * (Rw + Ri) + 30 * Ro, 1), 'K')
    print('metal wall 2 mm', round(0.002 / (200 * A) * 1000, 3), 'mK/W')
    print('radiation at 27 °C, eps 0.9: h =', round(4 * 0.9 * 5.67e-8 * 300**3, 1), 'W/m2K; eps 0.1', round(4 * 0.1 * 5.67e-8 * 300**3, 1))
    print('fan: 10 W with 5 K more:', round(10 / (1.2 * 1005 * 5) * 1000, 2), 'l/s =', round(10 / (1.2 * 1005 * 5) * 3600, 1), 'm3/h')
    print('time constant 1.5 kg x 900 J/kgK x 1.5 K/W =', round(1.5 * 900 * 1.5 / 60), 'min')

if do('G20'):
    head('A5.G20 rpy')
    def Rrpy(ro, p, y):
        cx, sx, cy, sy, cz, sz = (f(a) for a in (ro, p, y) for f in (math.cos, math.sin))
        X = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
        Y = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
        Z = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
        return X, Y, Z
    X, Y, Z = Rrpy(0, math.radians(20), math.radians(90))
    o = np.array([0.30, 0, 0.50])
    p = np.array([1.0, 0, 0])
    print('camera at 0.30 0 0.50, rpy 0 20° 90°: a point 1 m ahead is at', r(o + Z @ Y @ X @ p, 3), '; other order', r(o + X @ Y @ Z @ p, 3))
    print('20° =', round(math.radians(20), 4), ' 90° =', round(math.pi / 2, 4), '; 90 read as rad =', round(math.degrees(90) % 360, 1), '°')

json.dump(J, open(JP, 'w'))
