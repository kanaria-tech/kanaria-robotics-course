"""Every number of lecture A4, part 2, calculated once more. Prints them by topic and writes the data of the charts.

    .venv/bin/python A4/A4_part2_numbers.py        needs about 10 seconds
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
import json, math
import numpy as np

pi, g0 = math.pi, 9.81
OUT = {}


def head(t):
    print('\n== ' + t)


def p(name, *v):
    print('  ' + name.ljust(66), *[f'{x:.4g}' if isinstance(x, (float, np.floating)) else x for x in v])


rnd = lambda a, n=2: [round(float(x), n) for x in a]
# ---------------------------------------------------------------- opening
head('Opening: force = stiffness x error')
for nm, k in (('stiff arm', 300.0), ('spring in the joint', 3.0), ('soft finger', 0.3)):
    p(f'{nm}: {k} N/mm, 1 mm too far (N, weight of kg)', k * 1.0, k / g0)

# ---------------------------------------------------------------- A4.5
head('A4.5 The hit')
J, R, KM, V, ETA, RES = 5e-5, 0.1, 0.05, 24.0, 0.8, 1.2  # rotor of the delivery robot, lever, motor of part 1
felt = lambda G: J * G * G / R**2
p('rotor felt behind 100 and 6 (kg)', felt(100), felt(6), 'ratio', (100 / 6) ** 2)
p('largest force of the motor at the foot, gear 100 and 6 (N)', 1.0 * 100 * ETA / R, 1.0 * 6 * ETA / R)
KC, V0, ML = 4e5, 1.0, 0.5


def hit(G, ks, T=0.075, dt=1e-6, brake=True, zeta=0.08, v0=V0, cc=None):
    """a foot of 0.5 kg with the rotor behind it (stiff: ks None, or behind a spring ks) meets a floor of 400 N/mm"""
    M, Fb = felt(G), (1.0 * G * ETA / R if brake else 0.0)
    cc = cc or 2 * zeta * math.sqrt(KC * (ML + (M if ks is None else 0)))  # damping of floor and sole: 8% of the critical one
    xl = xm = 0.0
    vl = vm = v0
    F, FS = np.zeros(int(T / dt)), np.zeros(int(T / dt))
    for i in range(len(F)):
        f = max(0.0, KC * xl + cc * vl) if xl > 0 else 0.0
        br = Fb if i * dt > 0.003 and vm > 0 else 0.0
        if ks is None:
            vl += (-f - br) / (M + ML) * dt
            xl += vl * dt
            xm, vm = xl, vl
        else:
            fs = ks * (xm - xl) + 60 * (vm - vl)
            vl += (-f + fs) / ML * dt
            xl += vl * dt
            vm = max(vm + (-fs - br) / M * dt, 0)
            xm += vm * dt
            FS[i] = fs
        F[i] = f
    return F, FS


res = [hit(100, None), hit(6, None), hit(100, 5e3)]
for nm, (F, FS), m in zip(('gear 100', 'gear 6', 'gear 100 + spring'), res, (felt(100) + ML, felt(6) + ML, ML)):
    p(f'{nm}: peak (N), at (ms), first hit without damping v*sqrt(k*m), largest spring force', F.max(), F.argmax() * 1e-3, V0 * math.sqrt(KC * m), FS.max())
OUT['hit'] = dict(t=[round(0.5 * j, 2) for j in range(121)], **{k: rnd(r[0][np.arange(121) * 500], 1) for k, r in zip('abc', res)})
OUT['peaks'] = [round(float(r[0].max())) for r in res]
p('damping of floor and sole, 8 % of critical (N s/m)', *[0.16 * math.sqrt(KC * m) for m in (felt(100) + ML, felt(6) + ML, ML)])
for c_fix in (72.0, 200.0, 719.0):
    p(f'the same damping {c_fix} N s/m for all three: peaks (N)', *[hit(g, k, cc=c_fix)[0].max() for g, k in ((100, None), (6, None), (100, 5e3))])
p('time until the peak, 1/4 of a swing: gear 100, gear 6, foot alone (ms)', *[pi / 2 * math.sqrt(m / KC) * 1000 for m in (felt(100) + ML, felt(6) + ML, ML)])
p('half the speed, gear 100: peak (N)', hit(100, None, v0=0.5)[0].max())
sp = {}
for ks in (2e3, 5e3, 2e4, 1e5):
    a, b = hit(100, ks)
    sp[int(ks)] = [round(float(a.max())), round(float(b.max()))]
p('spring stiffness N/m: [peak at floor, largest spring force]', sp)
mb = 20.0
lam = lambda G: ML + felt(G) * mb / (felt(G) + mb)
for G in (6, 20, 50, 100):
    p(f'body 20 kg, gear {G}: mass that hits (kg), locked joint, impact mitigation factor', lam(G), ML + mb, 1 - lam(G) / (ML + mb))
gg = list(range(1, 151, 3))
OUT['imf'] = dict(g=gg, xi=rnd([1 - lam(G) / (ML + mb) for G in gg], 3))
p('MIT Cheetah: rotor 3.0279e-4 kg m2 x 5.8^2 (kg m2)', 3.0279e-4 * 5.8**2)

head('A4.5 Wide motors')
# thin ring of mass m, radius r, length l, thickness t, shear stress s: m = 2 pi r l t rho, T = 2 pi r^2 l s -> T/m = r s/(t rho)
for r, l in ((0.02, 0.08), (0.04, 0.04), (0.08, 0.02)):
    p(f'ring radius {r * 1000:.0f} mm, length {l * 1000:.0f} mm: mass and torque compared with the first', r * l / (0.02 * 0.08), r * r * l / (0.02**2 * 0.08))
p('MIT Cheetah: 27 Nm/kg against 9 Nm/kg', 27 / 9)
p('Solo: K I N = 0.025 x 12 A x 9 (Nm), per kilogram of module (Nm/kg)', 0.025 * 12 * 9, 0.025 * 12 * 9 / 0.15)
p('Solo: Nm per ampere at the joint; 4 A (Nm); 2 A', 0.025 * 9, 0.225 * 4, 0.225 * 2)
p('servo XL430 of part 1: 1.4 Nm, 57 g (Nm/kg)', 1.4 / 0.057)

head('A4.5 Feeling through friction')
t = np.linspace(0, 4, 161)
tau = 10 * np.sin(2 * pi * t / 4) * (1 - 0.25 * np.cos(2 * pi * t / 2))


def play(x, f):
    y, o = 0.0, []
    for v in x:
        y = min(max(y, v - f), v + f)
        o.append(y)
    return np.array(o)


g6, g100 = play(tau, 0.3), play(tau, 4.0)
OUT['feel'] = dict(t=rnd(t, 3), real=rnd(tau), g6=rnd(g6), g100=rnd(g100))
p('real push: largest (Nm); seen: small gear, large gear', tau.max(), g6.max(), g100.max())
i = next(i for i, v in enumerate(g100) if v > 0)
p('large gear: first reaction when the push is (Nm)', tau[i])
p('real push back at zero (t = 2 s): the large gear still shows (Nm)', g100[80])

head('A4.5 Spring joint')
p('40 Nm/rad x 24 deg (rad, Nm)', math.radians(24), 40 * math.radians(24))
p('one step of an encoder with 4096 steps (deg, Nm at 40 Nm/rad)', 360 / 4096, 40 * 2 * pi / 4096)
p('the same step with a stiff joint of 10,000 Nm/rad (Nm)', 1e4 * 2 * pi / 4096)
WS, Z, WN = 22.0, 0.12, 45.0


def step(order, T=1.6, dt=1e-4, ws=WS, z=Z, every=100):
    xm = vm = xl = vl = 0.0
    X, Y = [], []
    for i in range(int(T / dt)):
        vm += (WN * WN * (order(i * dt) - xm) - 2 * WN * vm) * dt
        xm += vm * dt
        vl += (ws * ws * (xm - xl) + 2 * z * ws * (vm - vl)) * dt
        xl += vl * dt
        if i % every == 0:
            X.append(xm)
            Y.append(xl)
    return np.array(X), np.array(Y)


last = lambda Y: (max(i for i, v in enumerate(Y) if abs(v - 30) > 1.0) + 1) * 1e-4  # first moment after which the error stays below 1 degree
X, Y = step(lambda t: 30.0)
Kz = math.exp(-Z * pi / math.sqrt(1 - Z * Z))
a1, th = 1 / (1 + Kz), pi / (WS * math.sqrt(1 - Z * Z))
_, Ys = step(lambda t: 30.0 * (a1 + (1 - a1) * (t >= th)))
_, Yw = step(lambda t: 30.0 * (a1 + (1 - a1) * (t >= th)), ws=WS * 0.75)
OUT['step'] = dict(t=[round(i * 0.01, 2) for i in range(len(X))], stiff=rnd(X), sea=rnd(Y), shaped=rnd(Ys), wrong=rnd(Yw))
p('swings per second', WS / 2 / pi)
Xf, Yf = step(lambda t: 30.0, every=1)
_, Ysf = step(lambda t: 30.0 * (a1 + (1 - a1) * (t >= th)), every=1)
p('stiff: largest, stays within 1 deg after (s)', X.max(), last(Xf))
p('spring: largest, stays within 1 deg after (s)', Y.max(), last(Yf))
p('two-step order: first share, second after (s), largest, stays within 1 deg after (s)', a1, th, Ys.max(), last(Ysf))
p('two-step order, spring frequency 25 % lower than believed: largest', Yw.max())
p('arm that gives this frequency with 40 Nm/rad (kg m2)', 40 / WS**2)
Jr = J * 100**2
p('rotor of part 1 behind gear 100 (kg m2)', Jr)
fr = np.round(np.logspace(-1, 1.5, 60), 4)
TL = 1.0 * 100 * ETA
OUT['bw'] = dict(f=rnd(fr, 4))
for k in (40.0, 400.0):
    w0 = math.sqrt(k / Jr)
    p(f'spring {k:.0f} Nm/rad: own frequency of rotor and spring (Hz)', w0 / 2 / pi)
    for f in (1, 3, 5, 10):
        p(f'   {f} Hz, link held: largest torque from 80 Nm of the gear motor (Nm)', TL / max(1.0, (2 * pi * f / w0) ** 2 - 1))
    OUT['bw'][f'k{k:.0f}'] = rnd([TL / max(1.0, (2 * pi * f / w0) ** 2 - 1) for f in fr], 2)

# ---------------------------------------------------------------- A4.6
head('A4.6 Oil and air')
A40, A20 = pi * 0.02**2, pi * 0.01**2
p('piston 40 mm (cm2), 200 bar (N, tonnes)', A40 * 1e4, 2e7 * A40, 2e7 * A40 / g0 / 1000)
p('1 bar on 1 cm2 (N); 200 bar on 1 cm2 (N)', 1e5 * 1e-4, 2e7 * 1e-4)
p('piston 20 mm (cm2), 6 bar (N, kg)', A20 * 1e4, 6e5 * A20, 6e5 * A20 / g0)
W0 = 6e5 * A20
for n in (1.0, 1.2, 1.4):
    x = [0.1 * (1 - ((W0 + d + 1e5 * A20) / (7e5 * A20)) ** (-1 / n)) * 1000 for d in (60, 120)]
    p(f'air, 10 cm, exponent {n}: sinks with +60 N and +120 N (mm)', *x)
kair, koil = 1.4 * 7e5 * A20 / 0.1, 2.0e9 * A20 / 0.1
p('stiffness of 10 cm air (quick) and oil 2 GPa (N/mm), ratio', kair / 1000, koil / 1000, koil / kair)
p('oil sinks with 60 N, 120 N (mm)', 60 / koil * 1000, 120 / koil * 1000)
p('valve: pump 200 bar, joint needs 50 bar: useful share', 50 / 200)
iso = 1e5 * math.log(7)
p('air: ideal work to compress 1 m3 of room air to 6 bar over pressure (kJ), work in the cylinder (kJ), share', iso / 1000, 6e5 / 7 / 1000, 6e5 / 7 / iso)

head('A4.6 Braided muscle')
c2 = 9 / 11
a, b = 3 * c2 / (1 - c2), 1 / (1 - c2)
F = lambda e, P: pi * 0.01**2 * P * 1e5 * (a * (1 - e) ** 2 - b)
p('braid angle at rest (deg), force at rest 6 bar (N), cylinder with the same diameter (N), ratio', math.degrees(math.acos(math.sqrt(c2))), F(0, 6), W0, F(0, 6) / W0)
p('zero force at shortening (%), braid angle there (deg)', 100 * (1 - math.sqrt(b / a)), math.degrees(math.acos(math.sqrt(1 / 3))))
p('force at 10, 20, 25 % (N)', F(0.1, 6), F(0.2, 6), F(0.25, 6))
OUT['mus'] = dict(e=list(range(0, 41, 1)), **{str(P): [round(max(0.0, F(i / 100, P))) for i in range(41)] for P in (2, 4, 6)})
# two muscles, length 200 mm, on a pulley of 30 mm: both at 15 % in the middle
Lm, rp = 0.2, 0.03
for P1, P2 in ((3, 3), (6, 6), (4, 2), (6, 4)):
    lo, hi = -0.9, 0.9
    T = lambda q: rp * (F(0.15 + rp * q / Lm, P1) - F(0.15 - rp * q / Lm, P2))
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if T(m) > 0 else (lo, m)
    p(f'two muscles {P1} and {P2} bar: angle (deg), stiffness (Nm/rad)', math.degrees(lo), -(T(lo + 1e-3) - T(lo - 1e-3)) / 2e-3)
p('soft finger: back 31 mm longer than the front, 20 mm thick: bend (deg)', math.degrees(31.4 / 20))

# ---------------------------------------------------------------- A4.7
head('A4.7 Grip')
THINGS = [('Paper cup', 0.20, 0.40, 5.0), ('Egg', 0.06, 0.40, 25.0), ('Wooden block', 0.80, 0.50, 300.0), ('Glass bottle', 0.50, 0.35, 60.0), ('Steel block', 3.00, 0.30, 2000.0)]
need = lambda m, mu, acc=2.0: m * (g0 + acc) / (2 * mu)
OUT['win'] = [[n, round(need(m, mu), 6), br] for n, m, mu, br in THINGS]  # not rounded: the pictures round it up, so that the force is enough
for n, m, mu, br in THINGS:
    p(f'{n}: weight (N), needs at 0, 2, 8 m/s2 (N), breaks above', m * g0, need(m, mu, 0), need(m, mu), need(m, mu, 8), br)
p('steel: force / weight', need(3, 0.3) / (3 * g0))
p('cup and steel with safety 1.5 and 2.0 (N)', 1.5 * need(0.2, 0.4), 1.5 * need(3, 0.3), 2 * need(0.2, 0.4))
p('safety 2.4, mu 0.3: grip force / weight, held still and with 2 m/s2', 2.4 / (2 * 0.3), 2.4 * (g0 + 2) / (2 * 0.3) / g0)
p('safety factor that fits all five things when the friction is 20% smaller: from, to', 1 / 0.8, min(br / need(m, mu) for _, m, mu, br in THINGS))
p('suction 40 mm, 60 kPa (N, kg); 50 kPa', 6e4 * A40, 6e4 * A40 / g0, 5e4 * A40, 5e4 * A40 / g0)
p('suction with a safety factor of 2 and 4 (kg)', 6e4 * A40 / g0 / 2, 6e4 * A40 / g0 / 4)
p('hand: 0.61 % of 70 kg (kg); Shadow Hand 4.3 kg / that', 0.0061 * 70, 4.3 / (0.0061 * 70))

head('A4.G17 Friction and suction with a safety factor')
for S_ in (1.0, 1.5, 2.4):
    p(f'safety {S_}: cup, steel (N)', S_ * need(0.2, 0.4), S_ * need(3, 0.3))
p('suction, box of 3 kg, S = 2, a = 2 m/s2, mu = 0.5: straight up, to the side (N)', 2 * 3 * (g0 + 2), 2 * 3 * (g0 + 2 / 0.5))
p('to the side with a = 1 m/s2 (N)', 2 * 3 * (g0 + 1 / 0.5))

head('A4.7 Slip reflex: a block between two fingers, hand with acceleration a to 2 m/s')


def reflex(m, mu, gain, acc=2.0, delay=0.0, start=1.0, dt=0.004, rate=1, T=1.8, noise=0.0, seed=0):
    """height of the hand 175 mm, as in the exercise; the slip speed is read with a delay. Returns the histories of slip (m) and force.
    The slip speed is the one at the end of each call. The exercise divides the slip since the last call by the time between two calls. In
    Webots both are the same, because it moves each body with the speed that it has at the end of a time step.
    After 25 mm the thing is lost, and the calculation ends with the force that pressed in this step. As in the exercise, the rule is not
    asked again.
    At the start the block stands on a table: it cannot fall, and it waits there until the friction carries its weight"""
    rng = np.random.default_rng(seed)
    n = int(T / dt)
    F_, v, z, slip = start, 0.0, 0.0, 0.0  # v, z: speed and height of the block
    hist, S, Fh = [0.0] * (int(round(delay / dt)) + 1), [], []
    sub = 20
    zh = vh = 0.0
    H = 0.175
    for i in range(n):
        for _ in range(sub):
            h = dt / sub
            brake = vh * vh / (2 * acc) >= H - zh
            ah = (-acc if brake else acc) if vh > 0 or zh < 1e-6 else 0.0
            vh = max(0.0, vh + ah * h)
            zh += vh * h
            rel = vh - v  # the block is slower than the hand: it slips down
            lim = 2 * mu * F_ / m
            want = g0 + (ah if vh > 0 else 0)
            if abs(rel) < 1e-5 and want <= lim:
                v = vh
            else:
                al = -g0 + math.copysign(lim, rel if abs(rel) > 1e-9 else 1)
                v2 = v + al * h
                v = vh if (vh - v2) * rel < 0 and want <= lim else v2
            z += v * h
            if z <= 0.0 and v < 0.0:  # it stands on the table
                z = v = 0.0
            slip += (vh - v) * h
        if slip >= 0.025:  # lost: the force stays as it is
            S.append(slip)
            Fh.append(F_)
            break
        s = max(0.0, vh - v) + noise * abs(rng.normal())
        hist.append(s)
        s_ = hist[-1 - int(round(delay / dt))]
        s_ = s_ if s_ > 0.002 else 0.0  # only slip that is faster than 2 mm/s counts, as in the exercise
        F_ = min(400.0, max(F_, start) + gain * s_ * dt)
        S.append(slip)
        Fh.append(F_)
    return S, Fh


for gain in (1000, 3000, 10000):
    row = []
    for n, m, mu, br in THINGS:
        S, Fh = reflex(m, mu, gain)
        row.append(f'{n.split()[0]} {1000 * S[-1]:.1f} mm {Fh[-1]:.0f} N')
    p(f'gain {gain}: slip, force', ' | '.join(row))
p('steel: slip that the rule needs, (59.05 - 1)/gain (mm)', *[58.05 / g * 1000 for g in (1000, 3000, 10000)])
OUT['reflex'] = {}
# a delay is a whole number of calls of 4 ms: 5 calls = 20 ms, 12 calls = 48 ms, 25 calls = 100 ms
for gain, dl in ((3000, 0), (10000, 0), (10000, 0.02), (10000, 0.048)):
    S, Fh = reflex(3.0, 0.3, gain, delay=dl)
    p(f'steel, gain {gain}, delay {1000 * dl:.0f} ms: slip (mm), force (N), steps', 1000 * S[-1], Fh[-1], len(S))
    S2, F2 = reflex(0.2, 0.4, gain, delay=dl)
    p(f'cup,   gain {gain}, delay {1000 * dl:.0f} ms: slip (mm), force (N)', 1000 * S2[-1], F2[-1])
    OUT['reflex'][f'{gain}_{round(1000 * dl)}'] = [rnd(np.array(S[:100]) * 1000), rnd(Fh[:100])]

gains = (1000, 2000, 3000, 5000, 10000, 20000, 30000)
OUT['delay'] = {}
for dl in (0.0, 0.02, 0.048, 0.1):
    row = []
    for gain in gains:
        ok = 0
        for n, m, mu, br in THINGS:
            S, Fh = reflex(m, mu, gain, delay=dl)
            ok += S[-1] < 0.025 and max(Fh) <= br  # the rule of the exercise: broken as soon as the force is larger than the limit
        row.append(ok)
    OUT['delay'][round(1000 * dl)] = row
    p(f'delay {1000 * dl:.0f} ms: objects that survive for the gains {gains}', row)
for dl in (0.02, 0.048):
    for acc in (0.25, 0.5, 1.0):
        p(f'   delay {1000 * dl:.0f} ms, acceleration {acc}: survive', [sum(reflex(m, mu, g, acc=acc, delay=dl, T=3.0)[0][-1] < 0.025 and max(reflex(m, mu, g, acc=acc, delay=dl, T=3.0)[1]) <= br for _, m, mu, br in THINGS) for g in gains])

head('A4.7 Finger with one motor: two links, tendon force 40 N')
T_, L1, d1, d2, r1 = 40.0, 0.050, 0.025, 0.020, 0.010
xs = np.linspace(0.1, 1.0, 37)
rows = []
for q in xs:
    f2 = T_ * r1 * q / d2
    f1 = (T_ * r1 - f2 * (d2 + L1 * math.cos(math.radians(60)))) / d1
    rows.append((f1, f2))
OUT['pulley'] = dict(q=rnd(xs, 3), f1=rnd([r[0] for r in rows]), f2=rnd([r[1] for r in rows]))
for q in (0.3, 0.5):
    f2 = T_ * r1 * q / d2
    p(f'second pulley {q} x the first: force of link 1, link 2 (N)', (T_ * r1 - f2 * (d2 + L1 * 0.5)) / d1, f2)
p('link 1 loses contact at ratio', d2 / (d2 + L1 * 0.5))
f2 = lambda q: T_ * r1 * q / d2
p('equal forces at ratio', next(q for q in np.linspace(0.05, 1, 9501) if (T_ * r1 - f2(q) * (d2 + L1 * 0.5)) / d1 <= f2(q)))

# ---------------------------------------------------------------- A4.8
head('A4.8 Counting')
gr = lambda n, j: 3 * (n - 1) - 2 * j
p('3, 4, 5 bars', gr(3, 3), gr(4, 4), gr(5, 5))
p('door, lamp, roof, crank, drawing robot', gr(2, 1), gr(4, 3), gr(7, 9), gr(4, 4), gr(5, 5))
p('scissor lift with 3 pairs: 6 bars + platform + ground = 8 bodies, 3 middle + 4 joining + 2 pins at the fixed ends = 9 pins, 2 pins in slots', 3 * 7 - 2 * 9 - 1 * 2)
p('six legs: 6*13 - (5+4+3)*6', 6 * 13 - 12 * 6)
p('arm with six joints', 6 * 6 - 5 * 6)
p('quiz: 6 bodies, 7 pins', gr(6, 7))


def rank_par(shift):
    """three upright bars of 1 m on a beam; the ground pin of the middle bar is moved sideways by shift (m), and this bar is made long
    enough to reach the beam. Returns the rank of the constraints and the length of the middle bar"""
    ground = [np.array([0, 0.0]), np.array([2, 0.0]), np.array([1 + shift, 0.0])]
    top = [np.array([0, 1.0]), np.array([2, 1.0]), np.array([1, 1.0])]
    # unknown speeds: beam (vx, vy, w), three bars (w each). Every upper pin: the beam and the end of the bar have the same speed
    rowsM = []
    for k, (q, base) in enumerate(zip(top, ground)):
        rx, ry = q - top[0]
        bx, by = q - base
        r = np.zeros((2, 6))
        r[0, 0], r[0, 2], r[0, 3 + k] = 1, -ry, by
        r[1, 1], r[1, 2], r[1, 3 + k] = 1, rx, -bx
        rowsM.append(r)
    return np.linalg.matrix_rank(np.vstack(rowsM), tol=1e-6), np.hypot(*(top[2] - ground[2]))


p('parallelogram with a third bar: formula M', gr(5, 6), 'conditions', 6, 'unknowns', 6, 'rank, length of the bar: fits exactly', *rank_par(0.0), 'pin 10 cm beside', *rank_par(0.1))

head('A4.8 Four bars 78, 236, 196, 252')
a_, b_, c_, d_ = 78.0, 236.0, 196.0, 252.0
p('shortest + longest, other two', a_ + d_, b_ + c_)


def fourbar(th):
    """angle of the rocker (deg) and transmission angle (deg)"""
    A = np.array([a_ * math.cos(th), a_ * math.sin(th)])
    D = np.array([d_, 0.0])
    v = D - A
    q = np.hypot(*v)
    x = (b_ * b_ - c_ * c_ + q * q) / (2 * q)
    h = math.sqrt(b_ * b_ - x * x)
    u = v / q
    C = A + u * x + h * np.array([-u[1], u[0]])
    w = C - D
    mu = math.degrees(math.acos((b_ * b_ + c_ * c_ - q * q) / (2 * b_ * c_)))
    return math.degrees(math.atan2(w[1], w[0])), min(mu, 180 - mu), A, C


tt = np.linspace(0, 360, 145)
ro = np.array([fourbar(math.radians(x))[0] for x in tt])
tr = np.array([fourbar(math.radians(x))[1] for x in tt])
OUT['four'] = dict(t=rnd(tt, 1), rocker=rnd(ro), trans=rnd(tr))
p('rocker from, to, swing (deg); smallest transmission angle', ro.min(), ro.max(), ro.max() - ro.min(), tr.min())
# dead points: crank and middle bar on one line, so the triangle has the sides d, c and b + a or b - a
dead = [(u, k, math.degrees(math.acos((d_ * d_ + u * u - c_ * c_) / (2 * d_ * u))) + k) for u, k in ((b_ + a_, 0), (b_ - a_, 180))]
OUT['dead'] = [round(x[2], 3) for x in dead]
p('crank angles at the two dead points, rocker there (deg)', *[v for x in dead for v in (x[2], fourbar(math.radians(x[2] - 1e-6))[0])])
# loop closure by Newton for one position
th = math.radians(60)
x = np.array([0.5, 2.0])
its = []
for _ in range(6):
    f = np.array([a_ * math.cos(th) + b_ * math.cos(x[0]) - d_ - c_ * math.cos(x[1]), a_ * math.sin(th) + b_ * math.sin(x[0]) - c_ * math.sin(x[1])])
    its.append(float(np.hypot(*f)))
    Jm = np.array([[-b_ * math.sin(x[0]), c_ * math.sin(x[1])], [b_ * math.cos(x[0]), -c_ * math.cos(x[1])]])
    x = x - np.linalg.solve(Jm, f)
p('Newton, crank 60 deg: coupler, rocker (deg)', *np.degrees(x), 'gap after each step', rnd(its, 4), 'direct', fourbar(th)[0])

head('A4.8 The leg found by the search')
LEG = (1.0, 3.054, 1.309, 2.926, -0.331, 3.373, 4.329, 1.0)
rng = np.random.default_rng(1)
TH = np.linspace(0, 2 * pi, 120, endpoint=False)


def path(q, th=TH):
    a, b, c, d, ang, px, py, sg = q
    A = np.stack([a * np.cos(th), a * np.sin(th)], 1)
    v = d * np.array([math.cos(ang), math.sin(ang)]) - A
    D = np.hypot(*v.T)
    x = (b * b - c * c + D * D) / (2 * D)
    h2 = b * b - x * x
    if h2.min() < 0.02:
        return None
    u = v / D[:, None]
    C = A + u * x[:, None] + sg * np.sqrt(h2)[:, None] * np.stack([-u[:, 1], u[:, 0]], 1)
    w = (C - A) / b
    return A + w * px + np.stack([-w[:, 1], w[:, 0]], 1) * py, A, d * np.array([math.cos(ang), math.sin(ang)]), C


def score(q):  # the same rule as in A4_part2_leg_linkage_search.py
    r = path(q)
    if r is None:
        return -9, 0
    E = r[0]
    x, y = E.T
    st, lo, lift = np.ptp(x), y.max(), np.ptp(y)
    if st < 1.6 or lift < 0.2 * st or lift > st or lo < 2.6 or max(r[1][:, 1].max(), r[2][1], r[3][:, 1].max()) > lo - 1.0:
        return -9, 0
    on = y > lo - 0.035 * st
    if np.sum(on != np.roll(on, 1)) != 2:
        return -9, 0
    vx = np.gradient(x)[on]
    if (np.sign(vx) != np.sign(vx.mean())).mean() > 0.12:
        return -5, 0
    return min(on.mean(), 0.54) * 1.6 - 0.35 * np.std(vx) / abs(vx.mean()) - 0.02 * max(0, sum(map(abs, q[1:4])) - 9), on.mean()


PP, curve, best, bsh, npass = [], [], -9, 0, 0
for i in range(60000):
    q = [1.0, rng.uniform(1.5, 4), rng.uniform(1.5, 4), rng.uniform(1.5, 4), rng.uniform(-pi, pi), rng.uniform(-4, 5), rng.uniform(-5, 5), rng.choice([-1, 1])]
    s, sh = score(q)
    npass += s > -5  # passed all conditions; -9 and -5 are the marks of a leg that failed
    if s > 0:
        PP.append((s, q))
    if s > best:
        best, bsh = s, sh
    if i % 1000 == 999:
        curve.append((i + 1, best, bsh))
p('random sets, passed all conditions, of these with a mark above 0', 60000, npass, len(PP), 'one in', 60000 / npass)
OUT['npass'] = [int(npass), len(PP)]
PP.sort(key=lambda r: -r[0])
PP = PP[:40]
LEGS = [(60000, rnd(PP[0][1], 3), round(100 * float(score(PP[0][1])[1])))]
p('best random set: score, share on the ground', PP[0][0], score(PP[0][1])[1])
for it in range(20000):
    i = rng.integers(40)
    s, q = PP[i]
    r = list(q)
    for j in range(1, 7):
        r[j] += rng.normal() * (0.12 * 0.9998**it + 0.003)
    t_, _ = score(r)
    if t_ > s:
        PP[i] = (t_, r)
    if it % 1000 == 999:
        z = max(PP, key=lambda r: r[0])
        curve.append((60000 + it + 1, z[0], score(z[1])[1]))
        if it + 1 in (2000, 20000):
            LEGS.append((60000 + it + 1, rnd(z[1], 3), round(100 * float(curve[-1][2]))))
PP.sort(key=lambda r: -r[0])
p('best after 20,000 small changes: score, share', PP[0][0], score(PP[0][1])[1], rnd(PP[0][1], 3))
OUT['legs'] = LEGS
p('three stages of the search (tries, leg, share %)', *LEGS)
OUT['search'] = dict(n=[c[0] for c in curve], s=rnd([c[1] for c in curve], 3), share=rnd([100 * c[2] for c in curve], 1))
E = path(LEG, np.linspace(0, 2 * pi, 7200, endpoint=False))[0]
st, lo = np.ptp(E[:, 0]), E[:, 1].max()
on = E[:, 1] > lo - 0.035 * st
p('stride (cranks), lift, share on the ground within 3.5 % of the stride', st, np.ptp(E[:, 1]), on.mean())
two = np.maximum(E[:, 1], np.roll(E[:, 1], 3600))
p('two legs half a turn apart: how far the machine sinks at most, in % of the stride', 100 * (lo - two.min()) / st, 'share of time with a foot down', (on | np.roll(on, 3600)).mean())
vx = np.gradient(E[:, 0])[on]
p('speed of the foot on the ground: spread / mean (%)', 100 * np.std(vx) / abs(vx.mean()))

head('A4.8 Six legs')
rb, rt = 0.30, 0.17
ab = [x + o for x in (0, 2 * pi / 3, 4 * pi / 3) for o in (-0.22, 0.22)]
at = [x + o for x in (0, 2 * pi / 3, 4 * pi / 3) for o in (-0.80, 0.80)]
PB = np.array([[rb * math.cos(x), rb * math.sin(x), 0] for x in ab])
PT = np.array([[rt * math.cos(x), rt * math.sin(x), 0] for x in at])


def RPY(r, q, y):
    cr, sr, cp, sp_, cy, sy = math.cos(r), math.sin(r), math.cos(q), math.sin(q), math.cos(y), math.sin(y)
    return np.array([[cy * cp, cy * sp_ * sr - sy * cr, cy * sp_ * cr + sy * sr], [sy * cp, sy * sp_ * sr + cy * cr, sy * sp_ * cr - cy * sr], [-sp_, cp * sr, cp * cr]])


def legs(x):
    v = np.array(x[:3]) + PT @ RPY(*x[3:]).T - PB
    return np.linalg.norm(v, axis=1), v


def jac(x):
    Lq, v = legs(x)
    u = v / Lq[:, None]
    r = PT @ RPY(*x[3:]).T
    return np.hstack([u, np.cross(r, u)])


goal = np.array([0.03, -0.02, 0.36, 0.10, -0.05, 0.15])
Lg, _ = legs(goal)
p('six lengths for one pose (mm)', rnd(Lg * 1000, 1))
x, errs = np.array([0, 0, 0.335, 0, 0, 0.0]), []
for _ in range(7):
    Lq, _ = legs(x)
    errs.append(float(np.abs(Lg - Lq).max() * 1000))
    Jn = np.array([(legs(x + e)[0] - legs(x - e)[0]) / 2e-6 for e in np.eye(6) * 1e-6]).T
    x = x + np.linalg.solve(Jn, Lg - Lq)
p('Newton back to the pose: largest error of a length (mm)', ' '.join(f'{e:.2g}' for e in errs), 'pose error', float(np.abs(x - goal).max()))
yw = list(range(0, 91, 3))
W_ = np.diag([1, 1, 1, 1 / 0.17, 1 / 0.17, 1 / 0.17])
cond = [float(np.linalg.svd(jac([0, 0, 0.335, 0, 0, math.radians(y)]) @ W_, compute_uv=False)[-1]) for y in yw]
OUT['stew'] = dict(yaw=yw, smin=rnd(cond, 4))
p('smallest singular value of the leg directions, plate turned by 0, 30, 60, 90 deg', *[cond[yw.index(k)] for k in (0, 30, 60, 90)])
p('hexagonal plate: turn with the smallest value (deg)', yw[int(np.argmin(cond))])

head('A4.8 Five bars: forces near the singular position')
# motors at (+-0.05, 0), upper bars 0.10 m, lower bars 0.15 m, pen below on the middle line; load 10 N downwards
ma, l1, l2 = 0.05, 0.10, 0.15
rows = []
for y in np.linspace(0.06, 0.2299, 140):
    Pp = np.array([0.0, -y])
    M1 = np.array([-ma, 0.0])
    v = Pp - M1
    q = np.hypot(*v)
    al = math.acos((l1 * l1 + q * q - l2 * l2) / (2 * l1 * q)) if abs((l1 * l1 + q * q - l2 * l2) / (2 * l1 * q)) <= 1 else None
    if al is None:
        continue
    base = math.atan2(v[1], v[0])
    E1 = M1 + l1 * np.array([math.cos(base - al), math.sin(base - al)])  # elbow outside
    u = (Pp - E1) / l2  # along the lower bar towards the pen
    s_ = -u[1]  # vertical share
    ang = math.degrees(math.atan2(-u[1], u[0]))
    F1 = 10 / (2 * s_) if s_ > 1e-3 else float('inf')
    # pressing force in the lower bar for a load of 10 N; torque of the motor
    rE = E1 - M1
    tq = abs(rE[0] * u[1] - rE[1] * u[0]) * F1
    rows.append((y, ang, F1, tq))
for k in (0, len(rows) // 3, 2 * len(rows) // 3, -1):
    p('pen at y (m), lower bar against horizontal (deg), force in the bar (N), motor (Nm)', *rows[k])
angs = list(range(2, 91, 2))
OUT['toggle'] = dict(a=angs, f=rnd([10 / (2 * math.sin(math.radians(x))) for x in angs], 1))
p('two bars carry 10 N, bars at 60, 30, 10, 5, 2 deg against the horizontal: force in each (N)', *[5 / math.sin(math.radians(x)) for x in (60, 30, 10, 5, 2)])

json.dump(OUT, open(os.path.join(ROOT, 'A4', 'A4_part2_numbers.json'), 'w'))
print('\nwrote A4_part2_numbers.json')
