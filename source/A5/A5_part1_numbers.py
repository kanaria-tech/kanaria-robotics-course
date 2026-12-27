"""Every number of the deck A5_1, recomputed. Also writes the data of the charts (A5_part1_chart_data.json).

    .venv/bin/python A5/A5_part1_numbers.py            # all blocks
    .venv/bin/python A5/A5_part1_numbers.py tip bolt   # only these blocks
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import json, math
import numpy as np

G = 9.81
pi = math.pi
JP = ROOT + '/A5/A5_part1_chart_data.json'
J = json.load(open(JP))
which = sys.argv[1:]
do = lambda n: not which or n in which
r = lambda x, n=2: [round(float(v), n) for v in x]


def head(t):
    print('\n== ' + t)


# ---------------------------------------------------------------- the transport robot (the robot of the exercise)
B = 0.15  # m, from the middle to the front axle


def com(load=5.0, h=0.8):
    m = 12 + load
    return m, (10 * 0.10 + 2 * 0.06 + load * h) / m


def limit(load=5.0, h=0.8, shift=0.0, slope=0.0, b=B):
    m, H = com(load, h)
    b = b - load * shift / m
    t = math.radians(slope)
    return G * (math.cos(t) * b / H - math.sin(t))


if do('weight'):
    head('A5.1 weight, lever, centre of mass')
    for m in (1, 5, 12, 17):
        print(m, 'kg ->', round(m * G, 1), 'N')
    print('5 kg at 0.5 m', round(5 * G * 0.5, 1), 'Nm; at 0.25', round(5 * G * 0.25, 1), ' 2 kg at 1 m', round(2 * G, 1))
    print('seesaw: 5 kg at 0.2 m balances 1 kg at', 5 * 0.2 / 1, 'm; 2 kg at', 5 * 0.2 / 2)
    x = 0.15 + 12 * 0.15 / 5
    print('load of 5 kg moves forward, back scale zero at', x, 'm from the middle')
    for x in (0, 0.15, 0.30, 0.45, 0.51):
        d = 5 * x / 17
        print('  load at', x, 'com', round(d, 3), 'front', round(17 * (0.5 + d / 0.3), 2), 'back', round(17 * (0.5 - d / 0.3), 2), 'kg')
    print('empty com', com(0)[1], ' h 0.2..1.2:', [(h, round(com(5, h)[1], 3)) for h in (0.2, 0.3, 0.8, 1.2)])
    print('three boxes 30,50,70:', (1.12 + 5 * 0.3 + 5 * 0.5 + 5 * 0.7) / 27)
    r_ = np.arange(0.20, 1.001, 0.02)
    # payload of an imaginary arm: joint 90 Nm, own arm torque 40 Nm at full reach -> see chart
    J['com'] = dict(h=r(np.arange(0.2, 1.21, 0.05)), z=r([100 * com(5, h)[1] for h in np.arange(0.2, 1.21, 0.05)], 1))

if do('pay'):
    head('A5.1 payload chart (arm: 10 kg at 0.5 m; wrist 0.1 m behind the hand)')
    print({a: J['pay']['m'][J['pay']['r'].index(a)] for a in (0.3, 0.5, 0.7, 1.0)})
    # find the rule behind the old numbers: m = (T/g - A) / r - own
    R = np.array(J['pay']['r'])
    M = np.array(J['pay']['m'])
    k, c = np.polyfit(1 / R, M, 1)
    print('fit m = %.3f / r %+.3f   -> torque %.1f Nm, dead mass %.2f kg' % (k, c, k * G, -c), 'residual', np.abs(M - k / R - c).max())

if do('poly'):
    head('A5.1 support polygons')
    for n in (3, 4, 5):
        print(n, 'wheels: distance to the edge', round(math.cos(pi / n), 3), 'R')

if do('tip'):
    head('A5.1 tipping of the transport robot')
    for h in (0.3, 0.8, 1.2):
        m, H = com(5, h)
        print('load at', h, 'com', round(H, 3), 'limit', round(limit(5, h), 2))
    m, H = com()
    print('m', m, 'H', round(H, 4), 'b/h', round(B / H, 3), 'slope angle to tip', round(math.degrees(math.atan(B / H)), 1))
    hs = np.arange(0.2, 1.401, 0.05)
    J['lim'] = dict(h=r(hs), a5=r([limit(5, h) for h in hs]), a10=r([limit(10, h) for h in hs]))
    for w in (0.15, 0.20, 0.25):
        print('  half length', w, 'limit', round(limit(b=w), 1))
    print('SHIFT -0.12 / +0.12:', round(limit(shift=-0.12), 2), round(limit(shift=0.12), 2))
    print('with 0.2 s of reaction:', round(1.5 * 0.2 + 1.5**2 / 6, 2), 'm')
    print('stopping distance v^2/2a: 1.5 m/s at 3, 4.9:', round(1.5**2 / 6, 3), round(1.5**2 / 9.8, 3), ' 2 m/s at 3:', round(4 / 6, 2))
    ada = math.degrees(math.atan(1 / 12))
    print('ramp 1:12 =', round(ada, 2), 'deg, limit downhill', round(limit(slope=ada), 2), ' 10 deg', round(limit(slope=10), 2))
    print('rise of the com to fall', round((math.hypot(B, H) - H) * 100, 2), 'cm')
    for v in (1.0, 1.5, 2.0, 2.5):
        print('  speed with this energy: v^2/2g =', v, round(v * v / 2 / G * 100, 1), 'cm')
    for rr in (0.5, 1.0, 2.0, 0.25):
        # half width of the robot sideways 0.15 m too
        print('curve radius', rr, 'm: tips at', round(math.sqrt(G * B / H * rr), 2), 'm/s')

if do('g1'):
    head('A5.G1 normal forces, load transfer, falling')
    m, H = com()
    L = 0.30
    for a in (0, 3, 4.89, 6):
        nr = (m * G * B - m * a * H) / L
        print('a', a, 'front', round(m * G - nr, 1), 'back', round(nr, 1), 'transfer', round(m * a * H / L, 1))
    t = math.radians(10)
    for a in (0, 3.14):
        nr = (m * G * math.cos(t) * B - m * G * math.sin(t) * H - m * a * H) / L
        print('10 deg downhill a', a, 'back', round(nr, 1), 'front', round(m * G * math.cos(t) - nr, 1))
    box = lambda M, a, b: M * (a * a + b * b) / 12
    parts = [(10, 0.10, box(10, 0.40, 0.09)), (2, 0.06, 2 * 0.15**2 + 0.5 * 2 * 0.06**2), (5, 0.8, box(5, 0.18, 0.16))]
    I = sum(i + M * (z - H) ** 2 for M, z, i in parts)
    Io = I + m * (B * B + H * H)
    print('I about com', round(I, 3), 'about the front contact', round(Io, 3))

    def fall(v, a, R=0.0, dt=1e-4):
        """largest tilt in degrees, 90 = it falls. R = 0: it turns about a fixed point, like a box on its edge.
        R = 0.06: round, braked wheels, the robot rolls forwards on them while it tilts"""
        f = w = 0.0
        mx = 0
        for _ in range(int(4 / dt)):
            aa = a if v > 0 else 0
            v = max(0, v - aa * dt)
            x = -B * math.cos(f) + (H - R) * math.sin(f)  # centre of mass, measured from the axle
            y = B * math.sin(f) + (H - R) * math.cos(f)
            al = (m * G * x + m * (R + y) * (aa + x * w * w) - m * x * y * w * w) / (I + m * (x * x + (R + y) ** 2))
            w += al * dt
            f += w * dt
            if f <= 0:
                f = 0
                w = max(w, 0) if al > 0 else 0
                if v == 0:
                    break
            mx = max(mx, f)
            if f > pi / 2:
                return 90.0
        return math.degrees(mx)

    def at_stop(v, a, dt=1e-5):
        # tilt in degrees, turning speed in rad/s, energy left above the highest point in J, at the moment when the robot has stopped
        f = w = 0.0
        while v > 0:
            v -= a * dt
            x = -B * math.cos(f) + H * math.sin(f)
            y = B * math.sin(f) + H * math.cos(f)
            w += (m * a * y + m * G * x) / Io * dt
            f += w * dt
        y = B * math.sin(f) + H * math.cos(f)
        return round(math.degrees(f), 1), round(w, 2), round(0.5 * Io * w * w - m * G * (math.hypot(B, H) - y), 2)

    print('largest tilt, own simulation:', {(v, a): round(fall(v, a), 1) for v, a in ((1.5, 4.5), (1.5, 5.5), (1.5, 10), (2.5, 10), (2.0, 10))})

    def border(a, R=0.0):
        """the lowest speed from which the robot falls when it brakes with a"""
        lo, hi = 0.2, 8
        for _ in range(20):
            q = (lo + hi) / 2
            lo, hi = (lo, q) if fall(q, a, R) >= 89 else (q, hi)
        return hi

    for a in (5.5, 7, 10, 20):
        print('  braking', a, 'falls from', round(border(a), 2), 'm/s; round wheels', round(border(a, 0.06), 2), 'm/s')
    for R in (0, 0.06):
        print('  wheel radius', R, 'balance point', round(math.degrees(math.atan2(B, H - R)), 1), 'degrees, rise of the centre of mass', round((math.hypot(B, H - R) - (H - R)) * 100, 2), 'cm')
    vc = math.sqrt(2 * G * Io * (math.hypot(B, H) - H) / (m * H * H))
    print('sudden stop (wheels hit a kerb): falls from', round(vc, 2), 'm/s; point mass', round(math.sqrt(2 * G * (math.hypot(B, H) - H) * (B * B + H * H)) / H, 2))
    # chart: only the runs in which the robot comes back. Each curve ends where it begins to fall (balance point, 26.5 degrees)
    ends = {k: border(a) for k, a in (('a10', 10), ('a7', 7))}
    vs = sorted([*np.arange(0.4, 2.21, 0.05)] + [e - q for e in ends.values() for q in (0.02, 0.01, 0.004, 0.001, 0.0001)] + [2.5])
    J['fall'] = dict(v=r(vs, 4), **{k: r([fall(v, a) for v in vs if v < ends[k]], 1) for k, a in (('a10', 10), ('a7', 7))}, ends={k: round(e, 3) for k, e in ends.items()})
    print('chart: the curves end at', J['fall']['ends'], 'with a tilt of', J['fall']['a10'][-1], J['fall']['a7'][-1])
    print('energy margin', round(m * G * (math.hypot(B, H) - H), 2), 'J; force-angle', round(math.degrees(math.atan(B / H)), 1))
    print('ZMP shift at 3 m/s2', round(H * 3 / G * 100, 1), 'cm of', B * 100)
    print('1.8 m/s, 10 m/s2: tilt and turning speed when the robot has stopped:', at_stop(1.8, 10), ' 2.0 m/s with mu 0.9:', round(fall(2.0, 0.9 * G), 1))
    # only one axle brakes, flat floor: a = mu g b / (L + mu h) at the back, mu g b / (L - mu h) in front
    for mu in (0.3, 0.9):
        print('  only the back wheels brake, mu', mu, ':', round(mu * G * B / (L + mu * H), 2), 'm/s2; all wheels:', round(mu * G, 2))

if do('grip'):
    head('A5.5 friction, slide or tip')
    for mu in (0.9, 0.7, 0.5, 0.3, 0.1):
        print('mu', mu, 'angle', round(math.degrees(math.atan(mu)), 1), 'braking limit', round(mu * G, 1), 'pull of 17 kg', round(mu * 17 * G))
    print('board 1 m long, lifted 40 cm: tan', round(0.4 / math.sqrt(1 - 0.16), 2), 'angle', round(math.degrees(math.asin(0.4)), 1))
    print('board angle -> mu', {a: round(math.tan(math.radians(a)), 2) for a in (17, 22, 27, 31, 35)})
    m, H = com()
    print('b/h', round(B / H, 3), 'load at 0.3:', round(B / com(5, 0.3)[1], 2), 'at 1.2:', round(B / com(5, 1.2)[1], 2))

if do('step'):
    head('A5.5 step')
    f = lambda q: math.sqrt(1 - (1 - q) ** 2) / (1 - q)
    for q in (0.1, 0.2, 0.25, 0.293, 0.3, 10 / 33, 0.5):
        print('h/r', round(q, 3), 'push / load', round(f(q), 2), 'angle', round(math.degrees(math.atan(f(q))), 1))
    print('wheel 60 mm radius, step 10 mm', round(f(1 / 6), 2), ' 20 mm', round(f(1 / 3), 2), ' 30 mm', round(f(0.5), 2), 'steps for push=load', round(60 * (1 - 1 / math.sqrt(2)), 1), 'mm')
    print('lever of the load at a step of 10 mm, wheel 30, 60, 120 mm:', [round(math.sqrt(2 * v * 10 - 100)) for v in (30, 60, 120)], 'mm; push / load', [round(math.sqrt(2 * v * 10 - 100) / (v - 10), 2) for v in (30, 60, 120)])
    print('17 kg on 4 wheels: load per wheel', round(17 * G / 4, 1), 'N; step 10 mm needs', round(17 * G / 4 * f(1 / 6), 1), 'N')
    for mu in (0.5, 0.7, 0.9, 1.0):
        print('driven wheel mu', mu, 'climbs h/r <=', round(1 - 1 / math.sqrt(1 + mu * mu), 3))
    print('TurtleBot3, step 10 mm, wheel 33 mm: one driven wheel alone needs mu =', round(math.sqrt(33**2 - 23**2) / 23, 3))
    q = np.arange(0, 0.701, 0.02)
    J['step'] = dict(q=r(q), f=r([f(v) for v in q]))
    print('tilt on 3 wheels: gap of 4 mm under wheel; spring 0.5 cm for a quarter of the weight ->', round(17 * G / 4 / 0.005 / 1000, 1), 'N/mm')

if do('slip'):
    head('A5.5 slip')
    mf = lambda s, B_, C, D, E: D * math.sin(C * math.atan(B_ * s - E * (B_ * s - math.atan(B_ * s))))
    K = dict(dry=(10, 1.9, 0.9, 0.97), wet=(12, 2.3, 0.6, 1.0), ice=(4, 2.0, 0.1, 1.0))
    s = np.arange(0, 1.001, 0.02)
    J['slip'] = dict(s=r(s * 100, 0))
    for k, v in K.items():
        y = [mf(a, *v) for a in s]
        J['slip'][k] = r(y, 3)
        ff = np.arange(0, 1, 0.001)
        yy = np.array([mf(a, *v) for a in ff])
        print(k, 'peak', round(yy.max(), 3), 'at slip', ff[yy.argmax()], 'locked', round(y[-1], 2), 'slope at 0', round(yy[1] / 0.001, 1))
    print('slip example: wheel 1.0 m/s, robot 0.9 m/s ->', (1 - 0.9) / 1.0)
    print('ellipse: 60 percent of the grip for braking leaves sideways', round(math.sqrt(1 - 0.36), 2), ' 90 ->', round(math.sqrt(1 - 0.81), 2))

if do('press'):
    head('A5.5 ground pressure')
    P = dict(heel=(60, 1), wheels=(60, 16), dog=(32.7, 30), person=(75, 350), track=(60, 1200))
    J['press'] = {k: round(m * G / (A * 1e-4) / 1000, 1) for k, (m, A) in P.items()}
    print(J['press'])
    print('17 kg robot on 4 patches of 2 cm2', round(17 * G / 8e-4 / 1000), 'kPa')
    n, kc, kf = 0.793, 102e3, 5301e3
    for nm, b, p in (('4 small wheels', 0.02, 368e3), ('4 wide wheels, each 3 x 5 cm', 0.03, 60 * G / 60e-4), ('tracks', 0.10, 4.9e3)):
        print('  sinkage in sand', nm, 'p', round(p / 1000, 1), 'kPa', round((p / (kc / b + kf)) ** (1 / n) * 1000, 1), 'mm')
    zs = np.arange(0, 41, 2)
    J['sink'] = dict(z=r(zs), b2=r([(kc / 0.02 + kf) * (z / 1000) ** n / 1000 for z in zs], 1), b10=r([(kc / 0.10 + kf) * (z / 1000) ** n / 1000 for z in zs], 1))

# ---------------------------------------------------------------- the arm: 50 cm of square aluminium tube, 2 kg in the hand
E_AL = 69e3  # MPa
I_T = (30**4 - 26**4) / 12
F = 2 * G
if do('bend'):
    head('A5.2 bending')
    print('I', round(I_T, 0), 'mm4; F', round(F, 1), 'N')
    for L in (500, 1000):
        print('L', L, 'sag', round(F * L**3 / (3 * E_AL * I_T), 2), 'mm, stress', round(F * L * 15 / I_T, 1), 'MPa, of yield 276:', round(F * L * 15 / I_T / 276 * 100, 1), '%')
    print('breaks (yields) at', round(276 * I_T / 15 / 500 / G), 'kg in the hand')
    A = 30 * 30 - 26 * 26
    sq = math.sqrt(A)
    Ib = sq**4 / 12
    rd = 4 * A / pi
    print('area', A, 'solid square side', round(sq, 2), 'I ratio tube/solid', round(I_T / Ib, 1), 'mass of 0.5 m', round(A * 500 * 2.7e-6, 3), 'kg')
    # four sections with the area of the tube, 224 mm2 each
    for k, v in {'solid square 15x15': A * A / 12, 'flat bar lying 44.8x5': 44.8 * 5**3 / 12, 'flat bar standing': 5 * 44.8**3 / 12, 'tube 30x30x2': I_T}.items():
        print('  ', k, round(v), 'ratio to the solid square', round(v / (A * A / 12), 2))
    # sheet 200 mm wide, 2 mm thick, 500 mm between two supports, 2 kg in the middle. Folded: the same sheet, 18 mm of each edge point down
    b, t, h = 200 - 2 * 18, 2, 20
    A1, A2 = b * t, t * (h - t)
    y = (A1 * t / 2 + 2 * A2 * (t + (h - t) / 2)) / (A1 + 2 * A2)
    I1 = 200 * t**3 / 12
    I2 = b * t**3 / 12 + A1 * (y - t / 2) ** 2 + 2 * (t * (h - t) ** 3 / 12 + A2 * (t + (h - t) / 2 - y) ** 2)
    print('sheet', round(I1, 1), 'folded', round(I2, 0), 'ratio', round(I2 / I1, 1), 'area', 200 * t, A1 + 2 * A2, 'mm2, sag with 20 N', round(20 * 500**3 / (48 * E_AL * I1), 2), round(20 * 500**3 / (48 * E_AL * I2), 3), 'mm')
    print('play 0.5 deg at 1 m', round(1000 * math.radians(0.5), 1), 'mm; at 0.5 m', round(500 * math.radians(0.5), 1))
    print('stress: 1 kg on 1 mm2', round(G, 1), 'MPa; S235: kg on 1 mm2', round(235 / G, 1), '; 4 mm rod', round(pi * 4, 1), 'mm2 carries', round(235 * pi * 4 / G), 'kg')
    print('elastic stretch of a 1 m S235 rod at yield', round(235 / 210e3 * 1000, 2), 'mm; Al 6061', round(276 / 68.9e3 * 1000, 2), 'mm')

if do('mat'):
    head('A5.2 / A5.G5 materials')
    M = {'steel': (210, 7.85), 'aluminium': (69, 2.70), 'titanium': (114, 4.43), 'PLA': (3.5, 1.24), 'carbon along': (126, 1.6), 'carbon across': (11, 1.6), 'wood along': (11, 0.5)}
    for k, (E, d) in M.items():
        print('  %-14s E %5.1f rho %.2f  E/rho %.1f  sqrt %.2f  cbrt %.2f' % (k, E, d, E / d, E**0.5 / d, E ** (1 / 3) / d))
    E1, E2, G12, v12 = 126.0, 11.0, 6.6, 0.28

    def Ex(t):
        c, s = math.cos(t), math.sin(t)
        return 1 / (c**4 / E1 + s**4 / E2 + (1 / G12 - 2 * v12 / E1) * c * c * s * s)

    th = np.arange(0, 91, 3)
    J['ply'] = dict(t=th.tolist(), E=r([Ex(math.radians(a)) for a in th], 1))
    print('ply', {a: round(Ex(math.radians(a)), 1) for a in (0, 5, 10, 15, 30, 45, 90)})
    v21 = v12 * E2 / E1
    q = 1 - v12 * v21
    Q11, Q22, Q12, Q66 = E1 / q, E2 / q, v12 * E2 / q, G12
    U1 = (3 * Q11 + 3 * Q22 + 2 * Q12 + 4 * Q66) / 8
    U4 = (Q11 + Q22 + 6 * Q12 - 4 * Q66) / 8
    print('quasi-isotropic plate E', round((U1**2 - U4**2) / U1, 1), 'GPa')

if do('cost'):
    head('A5.2 cost per part')
    K = {k: v for k, v in J['cost'].items()}
    print({k: (v[:3], v[-2:]) for k, v in K.items() if isinstance(v, list)})

if do('vib'):
    head('A5.7 rhythm')
    for d in (0.01, 0.1, 0.41, 1.0, 4.0, 3.28):
        print('sag', d, 'mm -> f', round(math.sqrt(G / (d / 1000)) / 2 / pi, 1), 'Hz')
    print('15.76 =', round(math.sqrt(G * 1000) / 2 / pi, 2))
    tr = lambda q, z: math.sqrt((1 + (2 * z * q) ** 2) / ((1 - q * q) ** 2 + (2 * z * q) ** 2))
    q = np.arange(0, 3.001, 0.02)
    J['amp'] = dict(q=r(q), a=r([tr(v, 0.05) for v in q]), b=r([tr(v, 0.25) for v in q]))
    for z in (0.05, 0.25):
        y = [tr(v, z) for v in np.arange(0, 3, 0.001)]
        print('damping', z, 'peak', round(max(y), 2), 'at', round(float(np.arange(0, 3, 0.001)[int(np.argmax(y))]), 3), 'at 2:', round(tr(2, z), 2), 'at 3:', round(tr(3, z), 2), 'at sqrt2', round(tr(2**0.5, z), 3))
    # the three masts of the resonance animation
    for q_ in (0.55, 1.0, 1.55, 0.65):
        print('  ratio', q_, round(tr(q_, 0.05), 2))
    print('mode ratios of a cantilever', r([(4.6941 / 1.8751) ** 2, (7.8548 / 1.8751) ** 2]))
    f = 25.0
    print('control: a third', round(f / 3, 1), 'half', f / 2)
    print('motor 1500 rpm =', 1500 / 60, 'Hz; floor tiles 10 cm at 0.6 m/s', 0.6 / 0.1, 'per second')
    print('isolation: rubber feet sag 4 mm', round(15.76 / 2, 1), 'Hz; motor 25 Hz ratio', round(25 / 7.88, 2), 'passes', round(tr(25 / 7.88, 0.05), 3))

if do('fat'):
    head('A5.7 fatigue')
    print('steps: 2 per second, 8 h a day, one year', 2 * 3600 * 8 * 365 / 1e6, 'million; 10 million after', round(1e7 / (2 * 3600 * 8)), 'days')
    b_al = math.log10(0.9 * 310 / 96.5) / math.log10(5e8 / 1e3)
    b_st = math.log10(0.9 * 360 / 180) / 3
    al = lambda N: 96.5 * (5e8 / N) ** b_al  # the line of Basquin, from 90% of the tensile strength at 1,000 loads
    st = lambda N: min(235, max(180, 180 * (1e6 / N) ** b_st))  # the same for steel, but never above the yield strength of S235
    print('steel: the line leaves the yield strength 235 MPa at', f'{1e6 * (180 / 235) ** (1 / b_st):.1e}', 'loads; aluminium at 1,000 loads', round(al(1e3)), 'MPa')
    l = np.arange(3, 9.01, 0.25)
    J['sn'] = dict(l=r(l), al=r([al(10**v) for v in l], 1), st=r([st(10**v) for v in l], 1))
    print('slopes', round(b_al, 4), round(b_st, 4), 'Al at 1e6, 1e7, 1e8:', [round(al(10**v)) for v in (5, 6, 7, 8)])
    N_al = lambda s: 5e8 * (96.5 / s) ** (1 / b_al)
    for s in (100, 120, 150, 180, 200):
        print('  Al amplitude', s, 'MPa ->', f'{N_al(s):.2e}', 'swings')
    print('10 percent less stress -> life x', round(0.9 ** (-1 / b_al), 1), 'exponent', round(1 / b_al, 2))
    D = 1e6 / N_al(120) + 2e5 / N_al(150) + 1e4 / N_al(180)
    print('Miner:', r([1e6 / N_al(120), 2e5 / N_al(150), 1e4 / N_al(180)], 3), 'sum', round(D, 3), 'years', round(1 / D, 1))
    print('Goodman: amplitude 60 mean 80, Se 96.5 Su 310:', round(1 / (60 / 96.5 + 80 / 310), 2))
    # crack: Paris with exponent 4 -> 1/a falls linearly
    a0, ac = 0.5, 20.0
    nend = 1 - a0 / ac
    n = np.linspace(0, nend, 60)
    J['crack'] = dict(n=r(n / nend * 100, 1), a=r(a0 / (1 - n), 2))
    for q in (0.25, 0.5, 0.75, 0.9, 0.95, 1.0):
        print('  crack after', q, 'of the life', round(a0 / (1 - q * nend), 2), 'mm')
    print('cable: wire 0.08 mm on 20 mm radius strain', round(0.08 / 40 * 100, 2), '%, wire 0.25 mm', round(0.25 / 40 * 100, 2), '%')

if do('hole'):
    head('A5.7 / A5.G6 stress concentration')
    for a, rho in ((1, 1), (1, 0.25), (5, 1), (5, 0.1)):
        print('ellipse half length', a, 'tip radius', rho, 'factor', round(1 + 2 * math.sqrt(a / rho), 1))
    M_, T_ = 9.81 * 0.5 * 2 * 3, 12.0
    d = 10.0
    s = 32 * M_ * 1000 / (pi * d**3)
    t = 16 * T_ * 1000 / (pi * d**3)
    vm = math.sqrt(s * s + 3 * t * t)
    print('shaft 10 mm: M', round(M_, 1), 'Nm T', T_, 'Nm -> sigma', round(s), 'tau', round(t), 'von Mises', round(vm), 'n for 355', round(355 / vm, 2), 'n for 235', round(235 / vm, 2))
    print('  12 mm:', round(vm / 1.2**3), round(355 / (vm / 1.2**3), 2), ' notch 1.8 ->', round(1.8 * vm))

if do('bolt'):
    head('A5.7 / A5.G10 screws and bearings')
    J['bolt'] = []
    for d, p in ((3, 0.5), (4, 0.7), (5, 0.8), (6, 1.0), (8, 1.25)):
        A = pi / 4 * (d - 0.9382 * p) ** 2
        F_ = 0.6 * 640 * A
        T = 0.2 * d / 1000 * F_
        J['bolt'].append([f'M{d}', round(A, 1), round(F_), round(T, 1)])
        print(f'  M{d}: area {A:.2f} mm2, tension {F_:.0f} N = {F_/G:.0f} kg, torque {T:.2f} Nm')
    print('  M4: stretch of a 20 mm steel screw', round(0.6 * 640 / 210e3 * 20 * 1000, 1), 'um; loses 5 um ->', round(5 / (0.6 * 640 / 210e3 * 20 * 1000) * 100), '%; 40 mm:', round(5 / (0.6 * 640 / 210e3 * 40 * 1000) * 100), '%')
    A = pi / 4 * (4 - 0.9382 * 0.7) ** 2
    F_ = 0.6 * 640 * A
    kb = 210e3 * A / 20
    # clamped aluminium: hollow cylinder, outer 1.5 * head diameter 7 mm, hole 4.5
    Ac = pi / 4 * (10.0**2 - 4.5**2)
    kc = 69e3 * Ac / 20
    ph = kb / (kb + kc)
    print('  M4 joint: kb', round(kb / 1000), 'kc', round(kc / 1000), 'kN/mm, share of the outside load', round(ph, 2), 'opens at', round(F_ / (1 - ph)), 'N')
    print('  sideways without slip, mu 0.2, one screw', round(0.2 * F_), 'N =', round(0.2 * F_ / G), 'kg')
    print('  angle of an M4 thread', round(math.degrees(math.atan(0.7 / (pi * 3.545))), 2), 'deg; friction angle at 0.15', round(math.degrees(math.atan(0.15)), 1), 'deg, with the sloping sides of the thread (30 deg)', round(math.degrees(math.atan(0.15 / math.cos(pi / 6))), 1), 'deg')
    # settling by 5 um: screw and plates both relax
    for Ls in (20, 40):  # clamped length: both springs become softer
        k_ = 1 / (1 / kb + 1 / kc) * 20 / Ls
        print('  settling 5 um, clamped length', Ls, 'mm: loses', round(5e-3 * k_), 'N =', round(5e-3 * k_ / F_ * 100, 1), '%')
    print('  with 2 kN outside pull: plates pressed with', round(F_ - (1 - ph) * 2000), 'N, sideways', round(0.2 * (F_ - (1 - ph) * 2000)), 'N')
    p_, d2, dh = 0.7, 3.545, 5.75
    print('  torque shares M4 mu .15: pitch', *[round(v / (p_ / 2 / pi + 0.15 * d2 / 2 / math.cos(pi / 6) + 0.15 * dh / 2), 2) for v in (p_ / 2 / pi, 0.15 * d2 / 2 / math.cos(pi / 6), 0.15 * dh / 2)],
          ' K', round((p_ / 2 / pi + 0.15 * d2 / 2 / math.cos(pi / 6) + 0.15 * dh / 2) / 4, 3))
    C = 3250.0  # N, data sheet of SKF for the size 608
    for P_ in (100, 200, 400):
        L = (C / P_) ** 3
        print('  bearing 608, load', P_, 'N: L10', round(L), 'million turns =', round(L * 1e6 / 25 / 3600), 'h at 25 turns per second')
    n, dB, D, fr = 7, 4.0, 15.0, 25.0
    print('  fault frequencies: outer', round(n / 2 * fr * (1 - dB / D), 1), 'inner', round(n / 2 * fr * (1 + dB / D), 1), 'ball turns', round(D / 2 / dB * fr * (1 - (dB / D) ** 2), 1), 'damaged ball knocks', round(D / dB * fr * (1 - (dB / D) ** 2), 1), 'cage', round(fr / 2 * (1 - dB / D), 2))

if do('scatter'):
    head('A5.G6 and A5.G4: scatter of load and strength, a joint that bends')
    for sl in (30, 60):
        z = (276 - 118) / math.hypot(14, sl)
        pf = 0.5 * math.erfc(z / math.sqrt(2))
        print('  load 118 +-', sl, 'strength 276 +- 14: z', round(z, 2), 'one part in', round(1 / pf))
    # 2 kg (20 N) at 0.5 m, and the tube itself with 0.30 kg at 0.25 m
    q_ = 224 * 2.7e-6 * 10  # N per mm
    t1, t2, t3 = 20 * 500**3 / (3 * E_AL * I_T), q_ * 500**4 / (8 * E_AL * I_T), (20 * 0.5 + q_ * 500 * 0.25) / 12000 * 500
    print('  arm: tube', round(t1, 3), 'own weight', round(t2, 3), 'gearbox 12000 Nm/rad', round(t3, 3), 'sum', round(t1 + t2 + t3, 2), 'mm at the hand')

if do('signal'):
    head('A5.7 signals of a good and a worn bearing')
    rng = np.random.default_rng(5)
    fs = 4000
    t = np.arange(0, 4, 1 / fs)
    fo = 3.5 * 25 * (1 - 4 / 15)
    base = 0.45 * np.sin(2 * pi * 25 * t) + 0.25 * np.sin(2 * pi * 300 * t + 0.4)
    h = base + 0.12 * rng.normal(size=t.size)
    im = np.zeros_like(t)
    for q in np.arange(0, 4, 1 / fo):
        k = t >= q
        im[k] += np.exp(-(t[k] - q) * 170) * np.sin(2 * pi * 210 * (t[k] - q)) * 1.1 * (1 + 0.15 * rng.normal())
    w = base + im + 0.12 * rng.normal(size=t.size)

    def sp(x):
        X = np.abs(np.fft.rfft(x * np.hanning(x.size))) / x.size * 4
        f = np.fft.rfftfreq(x.size, 1 / fs)
        g = np.arange(0, 401, 1.0)
        return g, np.array([X[(f >= a - 0.5) & (f < a + 0.5)].max() for a in g])

    g, a = sp(h)
    g, b = sp(w)
    n = 480
    J['vib'] = dict(t=[round(float(q) * 1000, 2) for q in t[:n]], h=r(h[:n], 3), w=r(w[:n], 3), f=g.tolist(), sh=r(a, 4), sw=r(b, 4))
    print('impacts per second', round(fo, 1), 'peaks', [(int(f), round(float(v), 2)) for f, v in zip(g, b) if v > 0.06 and v == b[max(0, int(f) - 5) : int(f) + 6].max()])
    print('rms', round(h.std(), 2), round(w.std(), 2), 'peak', round(np.abs(h).max(), 2), round(np.abs(w).max(), 2))
    kur = lambda x: float(np.mean((x - x.mean()) ** 4) / x.var() ** 2)
    print('kurtosis', round(kur(h), 2), round(kur(w), 2))
    # envelope: band 130..290 Hz minus nothing, rectified, low pass
    X = np.fft.rfft(w)
    f = np.fft.rfftfreq(w.size, 1 / fs)
    X[(f < 130) | (f > 285)] = 0
    bp = np.fft.irfft(X, w.size)
    Z = np.fft.fft(bp)
    Z[w.size // 2 + 1 :] = 0
    Z[1 : w.size // 2] *= 2
    env = np.abs(np.fft.ifft(Z))
    g, e = sp(env - env.mean())
    J['env'] = dict(t=J['vib']['t'], bp=r(bp[:n], 3), env=r(env[:n], 3), f=g.tolist(), s=r(e, 4))
    print('envelope peaks', [(int(f), round(float(v), 2)) for f, v in zip(g, e) if v > 0.05 and v == e[max(0, int(f) - 5) : int(f) + 6].max()][:6])

json.dump(J, open(JP, 'w'))
