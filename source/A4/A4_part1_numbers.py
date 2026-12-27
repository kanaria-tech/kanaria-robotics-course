"""Every number of lecture A4, part 1, calculated once more. Prints them by topic and writes the data of the new charts.

    .venv/bin/python A4/A4_part1_numbers.py
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
import json, math
import numpy as np

pi, g0 = math.pi, 9.81
OUT = {}
rpm = lambda w: w * 60 / (2 * pi)


def head(t):
    print('\n== ' + t)


def p(name, *v):
    print('  ' + name.ljust(62), *[f'{x:.4g}' if isinstance(x, (float, np.floating)) else x for x in v])


# ---------------------------------------------------------------- the motor of the running example (invented, typical)
R, K, V, J, L = 1.2, 0.05, 24.0, 5e-5, 1.2e-3
RTH, CTH, TAMB, TMAX = 5.2, 5.0, 25.0, 125.0
M, RW, ETA, ALPHA = 40.0, 0.1, 0.8, math.radians(12)

head('Opening: force and torque')
p('door, 10 N at 0.8 m (Nm)', 10 * 0.8)
p('same torque at 0.4 m and 0.2 m needs (N)', 8 / 0.4, 8 / 0.2)
p('100 g weigh (N)', 0.1 * g0)

head('A4.1 motor')
p('stall current (A), torque (Nm), heat (W)', V / R, K * V / R, (V / R) ** 2 * R)
p('speed without load (rad/s, rpm)', V / K, rpm(V / K))
p('largest mechanical power (W) at rpm', K * V / R * V / K / 4, rpm(V / K) / 2)
Icont = math.sqrt((TMAX - TAMB) / (R * RTH))
p('continuous current (A), torque at 4 A (Nm)', Icont, K * 4)
for I in (2, 4, 6, 10, 20):
    e = I * I * R * RTH
    t = -RTH * CTH * math.log(1 - (TMAX - TAMB) / e) if e > TMAX - TAMB else float('inf')
    p(f'{I} A: torque Nm, heat W, final deg C, seconds to 125', K * I, I * I * R, TAMB + e, t)
p('time constant (s)', RTH * CTH)
p('stepper 360/200 (deg)', 360 / 200)
p('servo XL430: motor rpm, motor torque (mNm, no losses)', 57 * 258.5, 1.4 / 258.5 * 1000)

head('A4.2 driver')
p('half-open tap: 12 V x 10 A (W); switch 10^2 x 0.005, half of the time (W)', 12 * 10.0, 100 * 0.005 / 2)
for f in (1e3, 5e3, 20e3, 50e3):
    p(f'ripple U/(4 L f) at {f:.0f} per s (A)', V / (4 * L * f))
p('L/R (ms)', L / R * 1000)
p('duty 0.25 and 0.75 (V)', 0.25 * V, 0.75 * V)

head('A4.3 gears')
for G in (5, 10, 20, 30, 40, 60, 100):
    p(f'gear {G}: no-load speed (m/s), stall force (N), rotor felt at the rim (kg)', V / K / G * RW, K * V / R * G * ETA / RW, G * G * J / RW**2)
Fr = M * g0 * math.sin(ALPHA)
for G in (10, 30, 60, 100):
    F = Fr / 2
    I = F * RW / (G * ETA * K)
    v = (V - R * I) / (K * G) * RW
    p(f'gear {G}: crosses the ramp line at (m/s), current there (A)', v, I)
p('planetary 18/54: ratio', 1 + 54 / 18)
p('strain wave 60/62, 200/202', 60 / 2, 200 / 2)
p('cycloidal 12 pins, 11 waves', 11 / 1)
p('0.1 deg at 1 m (mm); 1 arcmin (deg), at 1 m (mm)', math.radians(0.1) * 1000, 1 / 60, math.radians(1 / 60) * 1000)
p('0.8 deg (two-stage planetary gear) at 1 m (mm); at the rim of our wheel (mm)', math.radians(0.8) * 1000, math.radians(0.8) * 100)

head('A4.4 choosing')
tw = Fr * RW / 2
ww = 1.0 / RW
p('sin 12 deg, force (N), torque per wheel (Nm), wheel speed (rad/s, rpm)', math.sin(ALPHA), Fr, tw, ww, rpm(ww))
gmin = tw / (0.2 * ETA)
p('lower limit of the ratio', gmin)
c = R * tw / (ETA * K)  # V = K G w + c/G  ->  K w G^2 - V G + c = 0
gmax = (V + math.sqrt(V * V - 4 * K * ww * c)) / (2 * K * ww)
p('upper limit of the ratio; without the current term', gmax, V / K / ww)
p('the same limits for 2 m/s: lower, upper', gmin, (V + math.sqrt(V * V - 4 * K * 2 * ww * c)) / (4 * K * ww))
tab = []
for G in (20, 26, 30, 35, 40, 42):
    I = tw / (G * ETA * K)
    U = K * G * ww + R * I
    tab.append((G, I, U, 4 / I - 1, V / U - 1))
    p(f'gear {G}: current (A), voltage (V), endless ramp (deg C); reserves in %: current, voltage 24 V, 21 V', I, U, TAMB + I * I * R * RTH, 100 * (4 / I - 1), 100 * (V / U - 1), 100 * (21 / U - 1))
G, I30 = 30, tw / (30 * ETA * K)
Pel = (K * 300 + R * I30) * I30
p('gear 30: electrical (W), copper (W), shaft (W), gear loss (W), wheel (W)', Pel, I30**2 * R, tw / G / ETA * 300, tw * 10 * (1 / ETA - 1), tw * ww)
p('gear 30: total efficiency; battery current of one motor (A)', tw * ww / Pel, Pel / V)
p('gear 30: speed of the motor rad/s, rpm', 300, rpm(300))
crr = 0.015
Froll = crr * M * g0
p('rolling resistance 1.5 % (N); torque per wheel with it; current gear 30; reserve', Froll, (Fr + Froll) * RW / 2, (Fr + Froll) * RW / 2 / (30 * ETA * K), 0.2 * 30 * ETA / ((Fr + Froll) * RW / 2) - 1)
for name, volts, torque in (('24 V, with rolling resistance', V, (Fr + Froll) * RW / 2), ('21 V', 21.0, tw), ('21 V, with rolling resistance', 21.0, (Fr + Froll) * RW / 2)):
    c2 = R * torque / (ETA * K)
    p('window of the ratio, ' + name, torque / (0.2 * ETA), (volts + math.sqrt(volts**2 - 4 * K * ww * c2)) / (2 * K * ww))
p('acceleration 1 m/s^2 (N)', M * 1.0)
prof = [(5, 8.0), (10, 3.4), (45, 0.6)]
S = sum(t * i * i for t, i in prof)
T = sum(t for t, _ in prof)
p('main example of the day: RMS (A), mean (A)', math.sqrt(S / T), sum(t * i for t, i in prof) / T)


def temp_cycle(prof, model=1, n=400, dt=0.05):
    x = TAMB
    lo, hi = 1e9, 0
    for k in range(n):
        for t, i in prof:
            for _ in range(int(round(t / dt))):
                x += (i * i * R - (x - TAMB) / RTH) / CTH * dt
                if k > n // 2:
                    lo, hi = min(lo, x), max(hi, x)
    return lo, hi


p('its winding temperature, repeated for ever (deg C)', *temp_cycle(prof, n=30))

# The effective current gives the AVERAGE temperature. The hottest moment lies above it, and no share of the time constant makes the rule safe
rms_of = lambda q: math.sqrt(sum(t * i * i for t, i in q) / sum(t for t, _ in q))
average = lambda q: TAMB + rms_of(q) ** 2 * R * RTH
bound = lambda q: average(q) + sum(t * i * i for t, i in q) * R / CTH  # average + heat of one cycle / C: the winding is never hotter
for q in ([(2, 10.0), (11, 0.0)], [(2, 0.0), (0.5, 10.0), (2.6, 0.0)], [(2.5, 5.0), (1.4, 0.0)], prof):
    p(f'cycle {q}: RMS (A), average, hottest, quick upper limit (deg C)', rms_of(q), average(q), temp_cycle(q, n=60, dt=0.005)[1], bound(q))
rnd = np.random.default_rng(1)
for _ in range(300):  # a test of the quick upper limit with cycles made by chance: exact solution, step by step
    q = [(float(rnd.uniform(0.1, 40)), float(rnd.choice([0.0, rnd.uniform(0, 20)]))) for _ in range(int(rnd.integers(1, 7)))]
    x, hi_ = TAMB, 0.0
    for k in range(200):
        for t, i in q:
            e = TAMB + i * i * R * RTH
            x = e + (x - e) * math.exp(-t / (RTH * CTH))
            hi_ = max(hi_, x) if k > 150 else 0.0
    assert hi_ <= bound(q) + 1e-6
for n, T_, Ts_, w0, G_, e in (('A', 0.05, 0.5, 1000, 100, 0.7), ('B', 0.2, 1.0, 480, 30, 0.8), ('C', 0.6, 3.0, 250, 10, 0.9)):
    need = tw / (G_ * e)  # Nm of the motor on the ramp
    p(f'catalogue {n}: Nm at the wheel for ever, stall Nm at the wheel, speed of the wheel without load and on the ramp at 24 V (rad/s)', T_ * G_ * e, Ts_ * G_ * e, w0 / G_, w0 * (1 - need / Ts_) / G_)
    p('   the same with 21 V (rad/s)', w0 * 21 / 24 * (1 - need / (Ts_ * 21 / 24)) / G_)

head('Check yourself')
p('stall 24/1.2 (A), heat (W); 0.25 x 24 (V); 1 + 60/12; 10 kg at 0.5 m (Nm), ratio', 24 / 1.2, 400 * 1.2, 6.0, 1 + 60 / 12, 10 * g0 * 0.5, 10 * g0 * 0.5 / (0.4 * 0.8))

# ---------------------------------------------------------------- Go deeper
head('G1 line, efficiency, time constants')
w0 = V / K
i0 = 0.2  # A, friction and iron losses of a typical motor of this size, for the efficiency curve only
w = np.linspace(0, w0, 97)
Tm = K * (V - K * w) / R
I = Tm / K
Tl = np.clip(Tm - K * i0, 0, None)
eff = Tl * w / (V * I + 1e-9)
OUT['g1'] = dict(rpm=rpm(w).round().tolist(), P=(Tl * w).round(1).tolist(), eff=(eff * 100).round(1).tolist())
p('largest power at the shaft with and without this friction (W), at rpm', (Tl * w).max(), rpm(w[(Tl * w).argmax()]), (Tm * w).max(), rpm(w[(Tm * w).argmax()]))
p('best efficiency (%), at rpm, formula (1 - sqrt(I0/Is))^2', eff.max() * 100, rpm(w[eff.argmax()]), (1 - math.sqrt(i0 / 20)) ** 2 * 100)
p('efficiency at half the no-load speed (%)', 100 * eff[48])
p('motor constant K/sqrt(R) (Nm per root W); mechanical time constant (ms); electrical (ms)', K / math.sqrt(R), J * R / K**2 * 1000, L / R * 1000)
p('slope of the line (rpm per mNm)', rpm(R / K**2) / 1000)

head('G2 data sheet: maxon EC 60 flat 24 V (values read on the product page)')
Km, Rm, Jm = 0.0534, 0.307, 1210e-7
p('179 rpm/V as Nm/A', 60 / (2 * pi * 179))
p('24 V / 0.307 ohm (A), times Kt (Nm); 24 V x 179 (rpm)', 24 / Rm, 24 / Rm * Km, 24 * 179.0)
p('stall / continuous torque', 4.18 / 0.28)
p('Kt x 5.37 A (Nm)', Km * 5.37)
p('motor constant (Nm per root W)', Km / math.sqrt(Rm))
p('hobby motor "1000 KV" as Nm/A', 60 / (2 * pi * 1000))
p('per ampere of phase amplitude / from the wire-to-wire voltage: 1.5/sqrt3', 1.5 / math.sqrt(3))

head('G3 heat')
a = 0.0039
R25 = R / (1 + a * 100)
p('winding cold 25 deg C (ohm), at 125 deg C (ohm), ratio', R25, R, 1 + a * 100)
for I in (4.0, 6.0, 10.0, 20.0):
    x, t = TAMB, 0.0
    while x < TMAX - (0.2 if I < 5 else 0) and t < 600:
        x += (I * I * R25 * (1 + a * (x - 25)) - (x - TAMB) / RTH) / CTH * 0.001
        t += 0.001
    p(f'{I:.0f} A with R that grows: seconds to 125 deg C', t, 'end', x)
p('if 1.2 ohm were the COLD value: end temperature at 4 A (deg C)', 25 + 16 * 1.2 * RTH / (1 - a * 16 * 1.2 * RTH))
p('   and the current that ends at 125 deg C (A)', math.sqrt(100 / RTH / (1.2 * 1.39)))
# two nodes: winding -> housing -> air. Same total resistance and the same 26 s for the winding
Rwh, Rha = 1.7, 3.5
Cw = 26.0 / Rwh
Ch = 120.0
p('two nodes: C of the winding (J/K) = copper (g), C housing, time constant housing (s)', Cw, Cw / 0.385, Ch, Ch * Rha)


def two(I, T, dt=0.02, start=(TAMB, TAMB)):
    a_, b_ = start
    out = [(0, a_, b_)]
    for k in range(int(T / dt)):
        q = (a_ - b_) / Rwh
        a_ += (I * I * R - q) / Cw * dt
        b_ += (q - (b_ - TAMB) / Rha) / Ch * dt
        out.append(((k + 1) * dt, a_, b_))
    return np.array(out)


for I in (4.0, 6.0, 10.0):
    z = two(I, 2400)
    k = np.argmax(z[:, 1] >= 125) if (z[:, 1] >= 125).any() else -1
    p(f'{I:.0f} A, two nodes: seconds to 125 deg C, housing then, winding after 60 s', z[k, 0] if k > 0 else 'never', z[k, 2], z[3000, 1])
Cw_ = Cw
Cw = 5.0
z = two(6.0, 400)
p('6 A, two nodes, but the light winding of the simple model (5 J/K): seconds to 125 deg C', z[np.argmax(z[:, 1] >= 125), 0])
Cw = Cw_
z2 = two(6.0, 400)
one = lambda I, t: 25 + I * I * R * RTH * (1 - np.exp(-t / 26))
tt = np.arange(0, 301, 5)
OUT['g3'] = dict(t=tt.tolist(), w=[round(float(z2[int(t / 0.02), 1]), 1) for t in tt], h=[round(float(z2[int(t / 0.02), 2]), 1) for t in tt], one=[round(float(min(one(6.0, t), 220)), 1) for t in tt])
p('maxon EC 60: (125-25)/(3.8+2.49) (W)', 100 / (3.8 + 2.49))

head('G4 driver')
td, f = 0.5e-6, 20e3
p('dead time 0.5 us at 20 kHz: lost share, volts in one half bridge, in a full bridge', td * f, td * f * V, 2 * td * f * V)
p('current through 1.2 ohm by that voltage (A)', 2 * td * f * V / R)
sh = tw * ww * ETA
Tq = sh / 300
Ib = Tq / K
Pe = sh - Ib**2 * R
p('downhill 1 m/s, per motor: wheel W, shaft W, current A, copper W, back to the battery W; both', tw * ww, sh, Ib, Ib**2 * R, Pe, 2 * Pe)
C_, U1 = 1e-3, 30.0
E_ = 0.5 * C_ * (U1**2 - V**2)
p('gear 30 blocked and cold at 24 V (A, Nm of the motor)', V / (R / 1.39), K * V / (R / 1.39))
p('1000 uF from 24 to 30 V: energy (J), time (ms)', E_, E_ / (2 * Pe) * 1000)
p('brake resistor for this power at 28 V (ohm)', 28**2 / (2 * Pe))
p('braking by a short circuit at full speed, gear 30 at 1 m/s: back-EMF (V), first current (A), heat in the winding (W)', K * 300, K * 300 / R, (K * 300) ** 2 / R)
p('   the same from the speed without load at 24 V (A)', V / R)
p('ripple D(1-D)U/(Lf) at D = 0.5, 0.25 for 20 kHz peak to peak (A)', V / (4 * L * f), 0.25 * 0.75 * V / (L * f))

head('G5 FOC')
wc = 2 * pi * 1000
p('PI gains for 1 kHz bandwidth: Kp = L wc (V/A), Ki = R wc (V/(A s))', L * wc, R * wc)
p('largest voltage arrow: sine U/2, space vector U/sqrt3, gain (%)', V / 2, V / math.sqrt(3), (2 / math.sqrt(3) - 1) * 100)
ang = math.radians(40)
ia, ib, ic = [4 * math.cos(ang - 2 * pi * k / 3) for k in range(3)]
al, be = ia, (ia + 2 * ib) / math.sqrt(3)
th = math.radians(-50)
p('example: ia ib ic (A); i_alpha i_beta; id iq with rotor at -50 deg', ia, ib, ic, al, be, math.cos(th) * al + math.sin(th) * be, -math.sin(th) * al + math.cos(th) * be)
p('sum of the three', ia + ib + ic)
p('angle error of 10, 30 deg: torque left (%)', 100 * math.cos(math.radians(10)), 100 * math.cos(math.radians(30)))

p('two currents d, q = (3, 4) A: share of the best torque / current^2; 3 A along d, limit 5 A: q left (A)', 4 / 5, math.sqrt(5**2 - 3**2))
idq = (-3.0, 4.0)
r_ = math.radians(30)  # the program thinks that the rotor stands 30 degrees away: the real q current for the same measured arrow
p('d, q = (-3, 4) A and an angle error of 30 deg, either way: torque left (%)', 100 * (idq[1] * math.cos(r_) + idq[0] * math.sin(r_)) / idq[1], 100 * (idq[1] * math.cos(r_) - idq[0] * math.sin(r_)) / idq[1])

head('G6 six-step')
p('sine back-EMF: lowest / highest torque, mean / highest', math.cos(pi / 6), 3 / pi)
p('cogging periods per turn, 12 slots 14 poles (lcm); 12 slots 10 poles', math.lcm(12, 14), math.lcm(12, 10))

head('G7 reflected inertia')
JL = M / 2 * RW**2
p('load per wheel (kg m2), best ratio for acceleration without a hill', JL, math.sqrt(JL / J))
Gs = np.arange(5, 201, 5)
acc = lambda G, T=0.2: 2 * T * G / RW / (M + 2 * G * G * J / RW**2)
for G in (10, 30, 60, 63, 100, 200):
    p(f'gear {G}: acceleration at 0.2 Nm per motor, no friction (m/s2); two rotors feel like (kg)', acc(G), 2 * G * G * J / RW**2)
OUT['g7'] = dict(G=Gs.tolist(), a=[round(float(acc(x)), 2) for x in Gs], light=[round(float(2 * 0.2 * x / RW / M), 2) for x in Gs])
p('gear 100 and gear 6 with the same rotor: ratio of felt inertia', (100 / 6) ** 2)
p('maxon EC 60 rotor 1210 g cm2 behind gear 100 (kg m2) = 1 m stick end mass (kg); behind gear 9', Jm * 1e4, Jm * 1e4, Jm * 81)

head('G8 ratios')
p('18/54: ring fixed, carrier fixed, sun fixed', 1 + 54 / 18, -54 / 18, 1 + 18 / 54)
p('two stages for 30: 5 x 6', 5 * 6)

head('G9 efficiency')
for n in (1, 2, 3, 4):
    p(f'{n} stages at 0.9', 0.9**n)
for e in (0.9, 0.8, 0.7, 0.6, 0.5, 0.4):
    p(f'driving {e}: driven backwards 2 - 1/eta', 2 - 1 / e)
p('maxon EC 60: no-load current 0.482 A x Kt (mNm) at 4,240 rpm, behind 100:1 (Nm)', 0.482 * Km * 1000, 0.482 * Km * 100)

head('G10 load cycle')
phases = [('start', 1, 1.0, 0, 0.5), ('level', 20, 0, 0, 1), ('ramp', 10, 0, 1, 1), ('level', 14, 0, 0, 1), ('brake', 1, -1.0, 0, 0.5), ('wait', 14, 0, 0, 0)]


def cycle(G, m=M):
    rows = []
    Jm2 = 2 * G * G * J / RW**2
    for n, t, a_, ramp, v in phases:
        F = m * a_ + (Froll * m / M if v else 0) + ramp * m * g0 * math.sin(ALPHA) if v else 0.0
        Tw = F * RW / 2
        Trot = J * G * a_ / RW
        Tm = (Tw / (G * ETA) if Tw >= 0 else Tw * ETA / G) + Trot
        i = Tm / K
        wm = (1.0 if n != 'wait' else 0) * G / RW
        rows.append((n, t, F, Tm, i, K * wm + R * i, wm))
    Tt = sum(r[1] for r in rows)
    rms = math.sqrt(sum(r[1] * r[4] ** 2 for r in rows) / Tt)
    lo, hi = temp_cycle([(r[1], r[4]) for r in rows], n=30)
    return rows, rms, lo, hi


for G in (15, 20, 30, 40):
    rows, rms, lo, hi = cycle(G)
    p(f'gear {G}: RMS current (A), winding (deg C)', rms, lo, hi)
    for r in rows:
        p('     ' + r[0], f'{r[1]} s  F {r[2]:.1f} N  T {r[3]:.3f} Nm  I {r[4]:.2f} A  U {r[5]:.1f} V  w {r[6]:.0f}')
rows, rms, lo, hi = cycle(30, 80.0)
p('gear 30 with 80 kg: RMS, winding; ramp current (A), voltage (V)', rms, lo, hi, rows[2][4], rows[2][5])
rows, rms, lo, hi = cycle(30)
Ibr = rows[4][4]
p('braking with 1 m/s2, gear 30: current (A); U I at 1 m/s (W, minus: back); no energy back below (m/s)', Ibr, (K * 300 + R * Ibr) * Ibr, -R * Ibr / (K * 300))
OUT['g10'] = [[r[0], r[1], round(r[2], 1), round(r[3], 3), round(r[4], 2), round(r[6] * 60 / 2 / pi)] for r in rows]
p('length of the ramp and way in one cycle (m)', 10.0, 0.5 + 20 + 10 + 14 + 0.5)

mean = sum(r[1] * r[6] * (0.5 if r[0] in ('start', 'brake') else 1) for r in rows) / 60
p('gear 30, effective point: torque (Nm), mean speed (rpm)', rms * K, mean * 60 / 2 / pi)
OUT['g10eff'] = [round(rms * K, 4), round(mean * 60 / 2 / pi)]

head('The program of the exercise: speed on an endless ramp with its simple controller (P gain 0.3 G)')
for G in (5, 10, 15, 20, 30, 40):
    p(f'gear {G}: m/s', 1 - RW * (tw / (G * ETA * K)) * R / (0.35 * G))
p('gear 5 at rest: V, A; needed on the ramp (A)', 0.35 * 5 * 10, 0.35 * 5 * 10 / R, tw / (5 * ETA * K))

json.dump(OUT, open(ROOT + '/A4/A4_part1_numbers.json', 'w'))
