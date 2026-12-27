"""Every number of B1, part 2 (slides, notes, chapter), calculated again.

    .venv/bin/python B1/B1_part2_numbers.py            prints them topic by topic
"""
import math
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']

deg, rad, pi, g = math.degrees, math.radians, math.pi, 9.81

# the drone of the exercise, webots_exercises/B1_2_first_flight/controllers/fly/tools.py
MASS, ARM, THRUST, DRAG, LAG = 0.5, 0.12, 1.362e-5, 2e-7, 0.025
INERTIA = np.array([0.0035, 0.0035, 0.006])
SPIN = np.array([1, -1, -1, 1])  # front left, front right, rear left, rear right; 1: counter-clockwise seen from above
PLACE = np.array([(1, 1), (1, -1), (-1, 1), (-1, -1)])  # x forwards, y left, in units of ARM
KP_POSITION, KP_SPEED, KP_ANGLE, KP_RATE = 1.2, 2.5, 8.0, 25.0


def head(t):
    print('\n== ' + t)


def opening():
    head('cost of transport = energy / (mass g distance)')
    print(f'car, 15 kWh for 100 km, 1800 kg: {15 * 3.6e6 / (1800 * g * 1e5):.4f}')
    d = 1.6 * 90 * 60
    print(f'Spot, 564 Wh, 32.7 kg, 90 min at 1.6 m/s = {d / 1000:.2f} km: energy {564 * 3600 / 1e6:.2f} MJ, {564 * 3600 / (32.7 * g * d):.3f}')
    print(f'DJI Mini 5 Pro, 19.52 Wh, 249.9 g, 21 km: {19.52 * 3600 / (0.2499 * g * 21000):.4f}')


def legs():
    head('B1.3 inverted pendulum, height 0.9 m')
    h = 0.9
    T = math.sqrt(h / g)
    print(f'time constant sqrt(h/g) = {T:.4f} s')
    # one step of 0.55 m in 0.5 s, symmetric about the foot
    v0 = 0.275 / (T * math.sinh(0.25 / T))
    print(f'step 0.55 m in 0.5 s: slowest {v0:.3f} m/s above the foot, fastest {v0 * math.cosh(0.25 / T):.3f} m/s')
    for v in (0.5, 0.8, 1.1):
        print(f'capture point for {v} m/s, h = 0.9: {100 * v * T:.1f} cm; h = 0.6: {100 * v * math.sqrt(0.6 / g):.1f} cm')
    print('capture point of 0.5 m/s when the step comes later:', {t: round(100 * 0.5 * T * math.exp(t / T), 1) for t in (0, 0.1, 0.2, 0.3)}, 'cm')
    print(f'foot 0.10 m in front of the ankle: largest acceleration without a step {g * 0.10 / h:.2f} m/s2, largest speed {0.10 / T:.2f} m/s')
    head('Froude number 0.5')
    for n, l, G in (('person', 0.9, g), ('robot dog', 0.3, g), ('check yourself', 0.25, g), ('person on the Moon', 0.9, 1.62)):
        v = math.sqrt(0.5 * G * l)
        print(f'{n}, leg {l} m: {v:.2f} m/s = {3.6 * v:.1f} km/h; Fr = 1 at {math.sqrt(G * l):.2f} m/s')
    head('learning')
    print(f'4096 robots x 1500 x 24 x 0.02 s = {4096 * 1500 * 24 * 0.02 / 86400:.1f} days, each {1500 * 24 * 0.02 / 60:.0f} min')
    n = [45, 512, 256, 128, 12]
    print('weights of 45-512-256-128-12:', sum(a * b + b for a, b in zip(n, n[1:])))


def capture_steps(sole=0.10, longest=0.70, T=0.4, h=0.9):
    """Largest speed that can be stopped with 0, 1, 2, ... steps (Koolen and others 2012, model with a sole).

    d is the largest distance of the capture point in front of the ankle. While the foot swings, the ground pushes at the toe.
    """
    head(f'G11: how many steps stop a push? sole {sole} m in front of the ankle, longest step {longest} m, {T} s for a step')
    w = math.sqrt(g / h)
    q = math.exp(-w * T)
    d = [sole]
    for _ in range(12):
        d.append(sole + (longest + d[-1] - sole) * q)
    print(f'factor e^(-w T) = {q:.3f};', {n: f'{d[n]:.3f} m, {w * d[n]:.2f} m/s' for n in (0, 1, 2, 3, 12)})
    # check of one step by simulation: x starts at 0 with the speed w d1, the ground pushes at the toe, then the foot lands
    x, v = 0.0, w * d[1]
    for _ in range(40000):
        a = (x - sole) * w * w
        v += a * T / 40000
        x += v * T / 40000
    print(f'one step from {w * d[1]:.2f} m/s: capture point {x + v / w:.3f} m, foot {longest} m + sole {sole} m = {longest + sole:.2f} m')


def rimless(alpha, gamma, l=1.0, w0=0.0, steps=12):
    """Rimless wheel: spokes 2 alpha apart, slope gamma. Speed after each impact."""
    c = math.cos(2 * alpha)
    gain = 4 * g / l * math.sin(alpha) * math.sin(gamma)
    w = [w0]
    for _ in range(steps):
        w.append(c * math.sqrt(w[-1] ** 2 + gain))
    return w, c, gain


def hybrid():
    head('G12: rimless wheel, spokes 30 degrees apart, length 1 m')
    a = rad(15)
    for s in (1, 2, 4):
        w, c, gain = rimless(a, rad(s), w0=1.5)
        fix = math.sqrt(c * c * gain / (1 - c * c))
        need = math.sqrt(2 * g * (1 - math.cos(a - rad(s))))
        print(f'slope {s} deg: factor {c:.3f}, square {c * c:.3f}, fixed point {fix:.3f} rad/s, needed to pass the top {need:.3f}, steps from 1.5: {[round(x, 2) for x in w[:8]]}')
    lo, hi = 0.0, 10.0
    for _ in range(60):
        m = (lo + hi) / 2
        c = math.cos(2 * a)
        fix = c * c * 4 * g * math.sin(a) * math.sin(rad(m)) / (1 - c * c)
        lo, hi = (m, hi) if fix < 2 * g * (1 - math.cos(a - rad(m))) else (lo, m)
    print(f'smallest slope with a steady gait: {hi:.3f} deg; energy lost in one impact {100 * (1 - math.cos(2 * a) ** 2):.0f} %')


def mixer():
    M = np.zeros((4, 4))  # rows: lift, roll, pitch, yaw torque; columns: propellers
    M[0] = 1
    M[1] = PLACE[:, 1] * ARM
    M[2] = -PLACE[:, 0] * ARM
    M[3] = -SPIN * DRAG / THRUST
    return M


def drone():
    head('B1.4 the drone of the exercise')
    f0 = MASS * g / 4
    w0 = math.sqrt(f0 / THRUST)
    print(f'hover: {f0:.3f} N for each propeller, {w0:.0f} rad/s = {w0 * 60 / 2 / pi:.0f} turns per minute')
    M = mixer()
    print('forces -> lift, roll, pitch, yaw\n', M.round(4), '\nrank', np.linalg.matrix_rank(M), '\ninverse\n', np.linalg.inv(M).round(3))
    d = 0.3  # N more on two, less on two
    for n, s in (('roll', PLACE[:, 1]), ('pitch', -PLACE[:, 0]), ('yaw', -SPIN)):
        t = M @ (f0 + d * s)
        i = {'roll': 1, 'pitch': 2, 'yaw': 3}[n]
        print(f'{n}: propellers {[round(x, 2) for x in f0 + d * s]} -> torque {t[i]:.4f} N m, acceleration {t[i] / INERTIA[i - 1]:.2f} rad/s2')
    print(f'the same change of force: roll torque / yaw torque = {ARM * THRUST / DRAG:.1f}')
    head('leaning')
    for t in (5, 10, 15, 20, 30, 45, 60):
        print(f'{t} deg: {g * math.tan(rad(t)):.2f} m/s2, pull x {1 / math.cos(rad(t)):.3f}')
    head('one order through the four loops: goal 1 m to the right, drone at rest and level')
    v = min(1.5, KP_POSITION * 1.0)
    a = KP_SPEED * v
    ang = a / g
    r = KP_ANGLE * ang
    q = KP_RATE * r
    tau = INERTIA[0] * q
    df = tau / (4 * ARM)
    print(f'speed {v:.2f} m/s, push {a:.2f} m/s2, lean {ang:.3f} rad = {deg(ang):.1f} deg, rate {r:.2f} rad/s = {deg(r):.0f} deg/s, turn {q:.1f} rad/s2, torque {tau:.3f} N m, propellers left {f0 + df:.2f} N, right {f0 - df:.2f} N')
    print(f'exact: tan -> {deg(math.atan(a / g)):.1f} deg')
    head('exercise: wind and parcel')
    k = KP_POSITION * KP_SPEED
    print(f'wind 5 m/s: {0.12 * 5:.2f} N, {0.12 * 5 / MASS:.2f} m/s2, outer loops {k:.1f} m/s2 per m, error {0.12 * 5 / MASS / k:.3f} m, lean {deg(math.atan(0.12 * 5 / MASS / g)):.1f} deg')
    print(f'parcel 0.1 kg: {0.1 * g:.3f} N, {0.1 * g / MASS:.3f} m/s2, error {0.1 * g / MASS / k:.3f} m')


def inner(rate, lag=LAG, ka=KP_ANGLE, kr=KP_RATE):
    """Largest eigenvalue (size) of the angle and rate loops, computed `rate` times per second, with a motor lag of first order."""
    h = 1 / rate
    A = np.array([[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, -1 / lag, 1 / lag], [0, 0, 0, 0.0]])  # angle, turning rate, acceleration, order
    E, term = np.eye(4), np.eye(4)
    for i in range(1, 60):
        term = term @ A * h / i
        E = E + term
    F, G = E[:3, :3], E[:3, 3]
    K = np.array([kr * ka, kr, 0])
    return max(abs(np.linalg.eigvals(F - np.outer(G, K)))), F, G, K


def limit(**kw):
    lo, hi = 2.0, 400.0  # unstable, stable
    for _ in range(60):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if inner(m, **kw)[0] > 1 else (lo, m)
    return hi


def attitude():
    head('G15: how often must the two inner loops run? Largest eigenvalue, below 1 is stable')
    for r in (250, 125, 50, 25, 20, 15, 12, 10):
        m = inner(r)[0]
        print(f'{r} per second: {m:.3f}, after 1 s x {m ** r:.3g}')
    print(f'limit with the motor lag 25 ms: {limit():.2f} per second; without lag {limit(lag=1e-3):.2f}; lag 50 ms {limit(lag=0.05):.2f}; KP_RATE 50: {limit(kr=50.0):.2f}; KP_RATE 12.5: {limit(kr=12.5):.2f}')
    print(f'continuous loop: s^3 T + s^2 + kr s + kr ka: stable while ka T = {KP_ANGLE * LAG:.2f} < 1; poles', np.roots([LAG, 1, KP_RATE, KP_RATE * KP_ANGLE]).round(2))


def failure():
    from B1_part2_quadrotor_simulation import fly, tilt

    head('one propeller stops: real tilt of the axis')
    log, _ = fly(T=3.4, goals=lambda t: (0, 0, 1.7), start=((0, 0, 1.7), (0, 0, 0)), fail=(0, 2.0))  # a drone that hovers
    for q in log:
        a = tilt(q[9], q[10])
        if a > 75:
            print(f'{a:.1f} deg after {q[0] - 2:.2f} s')
            break


def flat():
    head('G16: circle of 1 m radius')
    for v in (1.0, 2.0, 3.0):
        a, j = v * v, v**3
        T = math.hypot(g, a)
        print(f'{v} m/s: a {a:.2f} m/s2, tilt {deg(math.atan(a / g)):.1f} deg, pull / mass {T:.2f} m/s2 ({T / g:.2f} g), turning rate {j / T:.2f} rad/s, one round {2 * pi / v:.2f} s')


def hover_power(m, d, n=4, rho=1.225, grav=g):
    A = n * pi * (d / 2) ** 2
    return math.sqrt((m * grav) ** 3 / (2 * rho * A)), A


def power():
    head('B1.4 hover power, momentum theory, 1 kg on four propellers')
    for i in (5, 10, 15, 20, 28):
        P, A = hover_power(1, i * 0.0254)
        print(f'{i} inch = {i * 2.54:.1f} cm: area {A:.4f} m2, {P:.1f} W, air speed below {2 * math.sqrt(g / (2 * 1.225 * A)):.1f} m/s')
    P, A = hover_power(1, 0.25)
    print(f'exactly 25 cm: {P:.1f} W, area {A:.3f}')
    print(f'twice the mass: x {2 ** 1.5:.3f}')
    print(f'DJI Mini 5 Pro: 19.52 Wh in 36 min: {19.52 / 0.6:.1f} W, {19.52 / 0.6 / 0.2499:.0f} W per kg')
    head('flight time: rest 0.8 kg, 200 Wh/kg, 10 inch, 50 %')
    t = lambda b: 60 * 200 * b * 0.5 / hover_power(0.8 + b, 0.254)[0]
    print({b: round(t(b), 1) for b in (0.2, 0.4, 0.8, 1.6, 2.4, 3.0)})
    head('Mars: Ingenuity 1.8 kg, two rotors of 1.2 m on one axis, air 0.02 kg/m3, 3.71 m/s2')
    A = pi * 0.6**2
    for rho in (0.015, 0.02):
        print(f'rho {rho}: {math.sqrt((1.8 * 3.71) ** 3 / (2 * rho * A)):.0f} W ideal; on Earth with the same rotor {math.sqrt((1.8 * g) ** 3 / (2 * 1.225 * A)):.0f} W')
    head('G17 forward flight, 1.2 kg, four 10 inch, drag area 0.02 m2, blades 25 W x (1 + 4.65 (V / 60 m/s)^2), 60 m/s = speed of the blade tips')
    m, (P0, A) = 1.2, hover_power(1.2, 0.254)
    best = []
    for V in np.arange(0, 20.01, 0.1):
        D = 0.5 * 1.225 * 0.02 * V * V
        T = math.hypot(m * g, D)
        sa = D / T
        vi = math.sqrt(T / (2 * 1.225 * A))
        for _ in range(200):
            vi = 0.5 * vi + 0.5 * T / (2 * 1.225 * A * math.hypot(V * math.sqrt(1 - sa * sa), V * sa + vi))
        best.append((V, T * (vi + V * sa) + 25 * (1 + 4.65 * (V / 60) ** 2)))
    b = np.array(best)
    i, k = b[:, 1].argmin(), (b[1:, 1] / b[1:, 0]).argmin() + 1
    print(f'hover {b[0, 1]:.0f} W, least power {b[i, 1]:.0f} W at {b[i, 0]:.1f} m/s, least energy per metre {b[k, 1] / b[k, 0]:.1f} J/m at {b[k, 0]:.1f} m/s')
    return b[::5]  # the chart needs a point every 0.5 m/s only


def ground_water():
    head('B1.5 ground pressure in N/cm2')
    for n, m, A in (('car', 1500, 600), ('robot, wheels', 50, 80), ('person, one foot', 75, 200), ('robot, tracks', 50, 1200)):
        print(f'{n}: {m * g / A:.2f}')
    print(f'wheels / tracks = {1200 / 80:.0f}')
    head('boat 1 m/s, river 3 m wide, current 0.6 m/s')
    u = 0.6
    print(f'aims at the goal: {3 / (1 - u * u):.3f} s; aims {deg(math.asin(u)):.1f} deg upstream: {3 / math.sqrt(1 - u * u):.3f} s; ratio {math.sqrt(1 - u * u):.2f}')
    x, y, t, off = 0.0, 0.0, 0.0, 0.0
    while math.hypot(3 - x, y) > 1e-3:
        d = math.hypot(3 - x, y)
        x += 1e-4 * (3 - x) / d
        y += 1e-4 * (-y / d - u)
        off = max(off, -y)
        t += 1e-4
    print(f'simulated {t:.2f} s, carried away by at most {off:.2f} m')
    print(f'check yourself: current 0.5: {deg(math.asin(0.5)):.0f} deg, {math.cos(math.asin(0.5)):.2f} m/s across')
    head('buoyancy, 12 kg and 12 litres')
    print(f'weight {12 * g:.1f} N; in sea water of 1025 kg/m3 lighter by {12 * 0.025:.2f} kg = {0.3 * g:.2f} N')
    print('righting moment, points 6 cm apart:', {a: round(12 * g * 0.06 * math.sin(rad(a)), 2) for a in (10, 30, 90)}, 'N m')
    print(f'pressure at 100 m: {1000 * g * 100 / 1e5:.2f} bar; on a window of 10 cm: {pi * 25:.1f} cm2, {1000 * g * 100 * pi * 0.05**2:.0f} N = {1000 * 100 * pi * 0.05**2:.0f} kg')
    print(f'sound 1500 m/s, 1 km and back: {2000 / 1500:.2f} s; photo of 200 kB at 5 kbit/s: {200e3 * 8 / 5e3 / 60:.1f} min')
    head('G18: added mass, drag, floating boat')
    r = (0.75 * 0.012 / pi) ** (1 / 3)
    print(f'sphere of 12 litres: radius {100 * r:.1f} cm, added mass 6 kg, feels like 18 kg')
    for v in (0.5, 1.0, 2.0):
        F = 0.5 * 1000 * 0.8 * 0.05 * v * v
        print(f'drag, area 0.05 m2, coefficient 0.8, {v} m/s: {F:.1f} N, {F * v:.1f} W')
    B, T, KG = 0.30, 0.10, 0.10
    print(f'box boat {B} m wide, {T} m deep in the water: BM = {B * B / 12 / T:.3f} m, KB = {T / 2:.3f} m, GM = {T / 2 + B * B / 12 / T - KG:.3f} m with the centre of mass {KG} m above the bottom')
    print(f'its righting moment at 12 deg with 9 kg (0.3 m long): {9 * g * 0.025 * math.sin(rad(12)):.2f} N m')
    print(f'highest centre of mass that is stable: {T / 2 + B * B / 12 / T:.3f} m; half the width: BM = {(B / 2) ** 2 / 12 / T:.4f} m')
    head('G18: glider at 0.35 m/s forwards, glide angle 26 deg')
    print(f'sinks with {0.35 * math.tan(rad(26)):.2f} m/s, lift to drag {1 / math.tan(rad(26)):.2f}; 1000 m down and up: {2 * 1000 / (0.35 * math.tan(rad(26))) / 3600:.1f} h, {2 * 1000 / math.tan(rad(26)) / 1000:.1f} km')


def space():
    head('space: orbit at 400 km')
    GM, R = 3.986e14, 6.371e6 + 4e5
    v = math.sqrt(GM / R)
    print(f'{v:.0f} m/s, one round {2 * pi * R / v / 60:.1f} min, gravity {GM / R**2:.2f} m/s2 = {100 * GM / R**2 / g:.0f} % of the ground')
    print(f'throwing 1 kg at 5 m/s, body 100 kg: {5 * 1 / 100 * 100:.0f} cm/s')
    I, Iw = 10 * 0.3**2 / 6, 0.5 * 0.2 * 0.04**2
    n = 3000
    print(f'cube 10 kg, 30 cm: {I:.3f} kg m2; wheel 0.2 kg, radius 4 cm: {Iw:.2e} kg m2, ratio {I / Iw:.0f}; {n} turns per minute: body {n * Iw / I:.2f} turns per minute = {n * Iw / I * 6:.1f} deg/s, 90 deg in {90 / (n * Iw / I * 6):.1f} s; one body turn needs {I / Iw:.0f} wheel turns')


def arms():
    head('B1.6 error of the hand')
    l, sb, sa = 0.8, 2.0, rad(2)
    s1 = 100 * l * sa
    s = math.hypot(s1, sb)
    print(f'2 deg x 0.8 m = {s1:.2f} cm; with 2 cm of the base: {s:.2f} cm (independent), {s1 + sb:.2f} cm (worst case of these two numbers)')
    print(f'within 1.5 cm: {100 * math.erf(1.5 / s / math.sqrt(2)):.1f} %; within 1.5 cm with 0.5 cm error: {100 * math.erf(1.5 / 0.5 / math.sqrt(2)):.1f} %')
    print(f'1 deg at 0.9 m: {90 * rad(1):.2f} cm')
    head('chain of 12 steps')
    print({p: round(100 * p**12, 1) for p in (0.95, 0.99, 0.999, 1 - 0.05**2)})
    head('G20: covariance, arm 0.8 m, base sigma 2 cm, 2 cm, 2 deg')
    for a in (0, 90):
        J = np.array([[1, 0, -l * math.sin(rad(a))], [0, 1, l * math.cos(rad(a))]])
        C = J @ np.diag([0.02**2, 0.02**2, sa**2]) @ J.T
        print(f'arm direction {a} deg: sigma x {100 * C[0, 0] ** 0.5:.2f} cm, y {100 * C[1, 1] ** 0.5:.2f} cm')


def other():
    head('B1.8 soft arm 0.4 m, curvature 5 per m')
    k, L = 5, 0.4
    print(f'angle {k * L:.1f} rad = {deg(k * L):.0f} deg, x {100 * (1 - math.cos(k * L)) / k:.1f} cm, y {100 * math.sin(k * L) / k:.1f} cm')
    head('Reynolds number = speed x length / viscosity')
    for n, v, d, nu in (('person swimming', 1, 1.7, 1e-6), ('small fish', 0.1, 0.03, 1e-6), ('bacterium', 30e-6, 2e-6, 1e-6), ('magnetic screw 0.3 mm', 1e-3, 0.3e-3, 1e-6)):
        print(f'{n}: {v * d / nu:.2g}')


if __name__ == '__main__':
    opening(), legs(), capture_steps(), hybrid(), drone(), attitude(), failure(), flat(), power(), ground_water(), space(), arms(), other()
