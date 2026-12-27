"""Every number of lecture A6 that is not measured in Webots. Prints them by topic and writes the curves of the charts to A6_chart_data.json.

    .venv/bin/python A6/A6_numbers.py

Linear model of the arm near the horizontal: J q'' + b q' = u + d, u = -(S)(KP + KI/s + KD s) e^(-s tau) q. The weight of the arm is balanced by
the program, the weight of the load by the sum. tau is the age of the angle plus 2 ms: 1 ms because the torque is held for one step of 2 ms,
1 ms because the speed is a difference of two angles."""

import json
import math
from pathlib import Path

import numpy as np
from A6_model import DT, FRICTION, G, HAND, INERTIA, KD, KI, KP, LOADS, MOTOR, WEIGHT, facts, inertia, pull, run
from scipy.linalg import expm, solve_continuous_are
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
NAMES = ('empty hand', '0.5 kg', '1 kg')
EXTRA = 0.002
L = np.array(LOADS)
data = {}


def head(t):
    print(f'\n=== {t}')


# ------------------------------------------------------------------ the open loop with delay
def loop(w, load=0.0, strength=1.0, delay=0.02, kp=KP, ki=KI, kd=KD, friction=FRICTION, extra=EXTRA):
    """L(jw): what comes back when a swing goes once around the loop."""
    s = 1j * np.asarray(w, float)
    return strength * (kp + ki / s + kd * s) * np.exp(-s * (delay + extra)) / (inertia(load) * s**2 + friction * s)


def margins(load=0.0, strength=1.0, delay=0.02, **k):
    """Crossover (rad/s), phase margin (degrees), extra delay (s), factor upwards, factor downwards."""
    w = np.geomspace(0.05, 3000, 60000)
    l = loop(w, load, strength, delay, **k)
    mag, ph = np.abs(l), np.unwrap(np.angle(l))
    ph -= 2 * math.pi * round((ph[0] + math.pi) / (2 * math.pi))  # near -180 or -270 degrees at slow swings
    if ph[0] > 0:
        ph -= 2 * math.pi
    i = np.where((mag[:-1] > 1) & (mag[1:] <= 1))[0]
    f = lambda x: abs(loop(math.exp(x), load, strength, delay, **k)) - 1
    wc = math.exp(brentq(f, math.log(w[i[-1]]), math.log(w[i[-1] + 1])))
    pm = math.pi + np.interp(math.log(wc), np.log(w), ph)
    cross = [j for j in range(len(w) - 1) if (ph[j] + math.pi) * (ph[j + 1] + math.pi) < 0]
    gains = [1 / np.interp(0, [ph[j + 1] + math.pi, ph[j] + math.pi] if ph[j + 1] < ph[j] else [ph[j] + math.pi, ph[j + 1] + math.pi], [mag[j + 1], mag[j]] if ph[j + 1] < ph[j] else [mag[j], mag[j + 1]]) for j in cross]
    up = min([g for g in gains if g > 1], default=math.inf)
    down = max([g for g in gains if g < 1], default=0.0)
    return dict(wc=wc, pm=math.degrees(pm), more=pm / wc, up=up, down=down)


def limit_delay(load=0.0, strength=1.0, **k):
    """Largest age of the angle (s) for which the linear loop still settles."""
    m = margins(load, strength, 0.0, **k)
    return m['more']


def stable_sim(load, strength, delay):
    return bool(facts(run(load=load, strength=strength, delay=delay, keep=False))['works'][0])


if __name__ == '__main__':
    head('the arm with its loads')
    for n, m in zip(NAMES, L):
        J, P = float(inertia(m)), float(pull(m))
        w0 = math.sqrt(KP / J)
        z = (KD + FRICTION) / (2 * math.sqrt(KP * J))
        print(f'{n:11s} inertia {J:.3f} kg m2, weight at the horizontal {P:.2f} Nm = {P / MOTOR:.0%} of 12 Nm; without the sum {math.degrees((P - WEIGHT) / KP):.1f} deg; '
              f'w0 {w0:.1f} rad/s = {w0 / 2 / math.pi:.2f} Hz, one swing {2 * math.pi / w0:.2f} s, damping ratio {z:.2f}')
    print(f'each kilogram: {G * HAND:.2f} Nm, {HAND**2:.3f} kg m2; largest load at 12 Nm {(MOTOR - WEIGHT) / G / HAND:.2f} kg')
    print('push 10 N x 0.42 m =', 10 * HAND, 'Nm, impulse', round(10 * HAND * 0.1, 3), 'Nms; speed after it (deg/s):', [round(math.degrees(0.42 / float(inertia(m))), 0) for m in L])

    head('A6.1 the bowl: arm straight up, only P')
    for n, m in zip(NAMES, L):
        print(f'{n}: the weight pushes away with {float(pull(m)):.2f} Nm per rad = {float(pull(m)) * math.pi / 180:.3f} Nm per degree; P must be larger')
    for name, length in (('pencil 18 cm', 0.18), ('ruler 30 cm', 0.30), ('broom 1.4 m', 1.4)):
        r = math.sqrt(1.5 * G / length)
        print(f'{name}: runs away with {r:.2f} per s, doubles every {math.log(2) / r:.3f} s; from 1 deg to 32 deg in {5 * math.log(2) / r:.2f} s')
    for n, m in zip(NAMES, L):
        r = max(np.roots([float(inertia(m)), FRICTION, -float(pull(m))]).real)
        print(f'arm straight up, {n}, no motor: doubles every {math.log(2) / r:.3f} s')

    head('A6.3 limits of the delay')
    for n, m in zip(NAMES, L):
        for s in (0.5, 1, 2, 3):
            print(f'{n:11s} strength {s}: linear limit {1000 * limit_delay(m, s):.0f} ms', end=' | ')
        print()
    for n, m in zip(NAMES, L):
        lo = max(a for a in np.arange(0.0, 0.15, 0.002) if stable_sim(m, 1.0, a))  # the program works in steps of 2 ms
        print(f'{n}: works in the simulation up to {1000 * lo:.0f} ms; crossover {margins(m, 1.0, 0.0)["wc"]:.1f} rad/s = {margins(m, 1.0, 0.0)["wc"] / 2 / math.pi:.2f} Hz, one swing {2 * math.pi / margins(m, 1.0, 0.0)["wc"]:.2f} s')

    head('A6.6 margins, strength 1, delay 20 ms')
    for s in (0.5, 0.7, 1.0, 1.4, 2.0):
        for n, m in zip(NAMES, L):
            r = margins(m, s, 0.02)
            print(f'strength {s} {n:11s} crossover {r["wc"]:.1f} rad/s ({r["wc"] / 2 / math.pi:.2f} Hz), phase margin {r["pm"]:.0f} deg, extra delay {1000 * r["more"]:.0f} ms, stronger x{r["up"]:.2f}, weaker x{r["down"]:.3f}')

    # ---------------------------------------------------------------- A6.1: a bowl made by the motor
    head('A6.1 P against the weight, arm straight up, empty hand, start 5 degrees beside the top')

    def upright(kp, kd=0.4, m=0.0, start=5.0, T=6.0, h=0.001):
        J, P, q, w, out = float(inertia(m)), float(pull(m)), math.radians(start), 0.0, []
        for k in range(int(T / h)):
            w += h * (P * math.sin(q) - kp * q - (kd + FRICTION) * w) / J
            q += h * w
            out.append(math.degrees(q))
        return np.array(out)

    for kp in (0, 2, 3, 5, 20):
        o = upright(kp)
        rest = 0.0 if kp > WEIGHT else (180.0 if kp == 0 else math.degrees(brentq(lambda x: WEIGHT * math.sin(x) - kp * x, 0.2, math.pi)))
        print(f'P = {kp}: after 6 s at {o[-1]:.1f} deg from the top, largest {o.max():.1f}; new resting place {rest:.0f} deg')
        data[f'upright_{kp}'] = [round(float(v), 2) for v in o[::50]]

    head('A6.1 load on, with and without the sum (delay 20 ms)')
    for ki in (0.0, 40.0):
        o = run(load=L, ki=ki, push=0.0, delay=0.02, T=4.0)
        i = [round(x / DT) for x in (0.5, 1.0, 2.0, 3.9)]
        print(f'KI {ki}: angles at 0.5, 1, 2, 3.9 s', np.round(o['q'][i], 2).tolist(), 'deepest', np.round(o['q'].min(0), 1))

    # ---------------------------------------------------------------- A6.2
    head('A6.2 three dampings (P 20, 1 kg, no delay, no sum, start 20 degrees above the target)')
    for kd in (0.0, 0.5, 1.0, 3.0, 4.84, 15.0):
        J = float(inertia(1.0))
        z = (kd + FRICTION) / 2 / math.sqrt(KP * J)
        o = run(load=1.0, kd=kd, ki=0.0, knows=1.0, push=0.0, start=20.0, load_at=0.0, T=6.0, motor=99)
        q = o['q'][:, 0]
        late = np.where(abs(q) > 1)[0]
        print(f'KD {kd}: damping ratio {z:.2f}, past the target {max(0, -q.min()):.1f} deg, within 1 deg after {late[-1] * DT:.2f} s, formula {100 * math.exp(-math.pi * z / math.sqrt(1 - z * z)) if z < 1 else 0:.0f}%')
    print('KD for a damping ratio of 1:', [round(2 * math.sqrt(KP * float(inertia(m))) - FRICTION, 1) for m in L])
    print('largest KI without delay (no swing that grows):', [round((KD + FRICTION) * KP / float(inertia(m))) for m in L])
    for ki in (40, 120, 200, 250):
        f = facts(run(load=L, ki=ki, delay=0.0))
        print(f'KI {ki}, fresh data: works {f["works"]}, past the target {np.round(f["highest"], 1)}, swing at the end {np.round(f["swing"], 1)}')
    for ki in (40, 100, 150, 200):
        f = facts(run(load=L, ki=ki, delay=0.02))
        print(f'KI {ki}, 20 ms: works {f["works"]}, past the target {np.round(f["highest"], 1)}, swing at the end {np.round(f["swing"], 1)}, within 2 deg after push {np.round(f["back"], 2)}')

    # ---------------------------------------------------------------- A6.3
    head('A6.3 the shower: 3 s of pipe, 38 degrees wanted, start at 20')

    def shower(k, late=3.0, T=60.0, h=0.05):
        warm, pipe, out = 20.0, [20.0] * int(late / h), []
        for i in range(int(T / h)):
            felt = pipe.pop(0)
            warm = min(60.0, max(10.0, warm + h * k * (38 - felt)))
            pipe.append(warm)
            out.append(felt)
        return np.array(out)

    for k in (0.12, 0.2, 0.45, 0.6):
        o = shower(k)
        print(f'reaction {k} per s, strength times delay {3 * k:.2f}: hottest {o.max():.0f}, coldest after that {o[int(o.argmax()):].min():.0f}, last 10 s {o[-200:].min():.1f} to {o[-200:].max():.1f}')
        data[f'shower_{k}'] = [round(float(v), 2) for v in o[::10]]
    head('A6.3 a late push: work of P during one swing of the empty hand (3.8 Hz), as a share of what it stores')
    w = margins(0.0, 1.0, 0.0)['wc']
    for d in (0.0, 0.02, 0.04, 0.054, 0.06):
        x = w * (d + EXTRA if d else 0.0)
        print(f'{1000 * d:.0f} ms = {math.degrees(x):.0f} degrees of the swing = {x / 2 / math.pi:.0%}: P puts in {math.pi * KP * math.sin(x):.1f}, D takes out {math.pi * KD * w * math.cos(x):.1f}, friction {math.pi * FRICTION * w:.1f}, the sum puts in {math.pi * KI / w * math.cos(x):.1f} (J per rad2)')

    # ---------------------------------------------------------------- A6.4
    head('A6.4 shaking: angle with control divided by angle without control')
    f = np.geomspace(0.1, 30, 241)
    for s in (1.0, 3.0):
        for n, m in zip(NAMES, L):
            r = 1 / np.abs(1 + loop(2 * math.pi * f, m, s, 0.02 if s == 1 else 0.02))
            i = r.argmax()
            one = f[np.where((r[:-1] < 1) & (r[1:] >= 1))[0][0]]
            print(f'strength {s} {n:11s}: 0.1 Hz {r[0]:.4f}, 0.3 Hz {np.interp(0.3, f, r):.3f}, 1 Hz {np.interp(1, f, r):.2f}, crosses 1 at {one:.1f} Hz, worst {r[i]:.2f} at {f[i]:.1f} Hz, 10 Hz {np.interp(10, f, r):.2f}, 20 Hz {np.interp(20, f, r):.2f}')
            data[f'shake_{s:g}_{m:g}'] = [round(float(v), 4) for v in r]
    data['shake_f'] = [round(float(v), 4) for v in f]
    head('A6.4 the same in the simulation, 0.5 kg, 0.5 Nm of shaking')
    for hz in (0.3, 1, 3, 4, 10):
        on = run(load=0.5, delay=0.02, shake=0.5, shake_hz=hz, push=0, T=20.0, load_at=0.0)
        a = np.ptp(on['q'][-5000:, 0]) / 2
        J = float(inertia(0.5))
        free = math.degrees(0.5 / math.hypot(J * (2 * math.pi * hz) ** 2, FRICTION * 2 * math.pi * hz))
        print(f'{hz} Hz: with control {a:.2f} deg, without control {free:.2f} deg, ratio {a / free:.3f}; largest torque of the controller {np.abs(on["u"][-5000:, 0]).max():.2f} Nm')
    head('A6.4 noise of the sensor 0.05 degrees')
    for s, tf in ((1.0, 0.0), (3.0, 0.0), (1.0, 0.005), (1.0, 0.02)):
        o = run(load=0.5, strength=s, delay=0.02, noise=0.05, push=0, tau_filter=tf, T=8.0)
        i = slice(2500, None)
        c = facts(run(load=0.0, strength=s, delay=0.02, tau_filter=tf))
        print(f'strength {s}, filter {1000 * tf:.0f} ms: torque swings by +-{o["u"][i, 0].std():.2f} Nm (one standard deviation), angle by {o["q"][i, 0].std():.3f} deg; empty hand works {c["works"][0]}, past {c["highest"][0]:.1f} deg')
    head('A6.4 say it in advance: the program knows 1 kg')
    for kn in (0.0, 0.8, 1.0):
        f_ = facts(run(load=1.0, knows=kn, delay=0.02))
        print(f'knows {kn} kg from the start: dips by {f_["dip_load"][0]:.1f} deg, largest torque {f_["effort"][0]:.1f} Nm, highest {f_["highest"][0]:.1f}')

    # ---------------------------------------------------------------- A6.5
    head('A6.5 strong enough to hold, strong enough to recover: 1 kg, target 45 degrees, 7 Nm')
    P1 = float(pull(1.0))
    print(f'holding at 45 deg: {P1 * math.cos(math.pi / 4):.2f} Nm; the weight is stronger than 7 Nm below {math.degrees(math.acos(7 / P1)):.1f} deg')
    pushes = np.arange(0, 41, 0.5)
    f_ = facts(run(load=1.0, target=45.0, motor=7.0, push=pushes, delay=0.02))
    w = f_['works']
    edges = [(float(pushes[i]), bool(w[i])) for i in range(len(w)) if i == 0 or w[i] != w[i - 1]]
    print('push (N) and whether it comes back, changes at:', edges)
    print('dip of the largest push that comes back directly:', round(float(f_['dip_push'][w][pushes[w] < 15][-1]), 1), 'deg')
    for motor in (6.0, 6.5, 7.0, 7.5, 8.0, 9.0, 10.0, 12.0):
        w = facts(run(load=1.0, target=45.0, motor=motor, push=pushes, delay=0.02))['works']
        print(f'45 deg, motor {motor}: first push that is lost', pushes[np.argmin(w)] if not w.all() else 'none up to 40', 'N')
    for motor in (7.5, 7.7, 8.0, 9.0, 10.0, 12.0):
        o = facts(run(load=1.0, motor=motor, push=10.0, delay=0.02))
        print(f'0 deg, motor {motor}: dips {o["dip_load"][0]:.0f} deg under the load, {o["dip_push"][0]:.0f} after the push, within 2 deg after {o["back"][0]:.2f} s, works {o["works"][0]}')

    # ---------------------------------------------------------------- A6.6
    head('A6.6 which strength? 1,000 arms with random load, friction, age of the data and motor')
    r = np.random.default_rng(6)
    n = 1000
    R = dict(load=r.uniform(0, 1.5, n), friction=r.uniform(0.05, 0.3, n), delay=r.uniform(0.01, 0.05, n), motor=r.uniform(10.5, 12, n))
    table = []
    for s in (0.25, 0.35, 0.5, 0.7, 1.0, 1.4, 2.0, 3.0, 4.0):
        f_ = facts(run(strength=s, keep=False, **R))
        table.append((s, float(f_['works'].mean()), float(np.median(f_['dip_push'][f_['works']])), float(np.median(f_['back'][f_['works']]))))
        print(f'strength {s}: {f_["works"].sum()} of {n} work; median dip after the push {table[-1][2]:.1f} deg, within 2 deg after {table[-1][3]:.2f} s; failed: mean load {R["load"][~f_["works"]].mean() if (~f_["works"]).any() else float("nan"):.2f} kg')
    data['random'] = table
    for s in (0.7, 1.0, 1.4, 3.0):
        f_ = facts(run(load=L, strength=s, delay=0.02))
        print(f'as tested (three loads, 20 ms): strength {s}: works {f_["works"]}, dip after push {np.round(f_["dip_push"], 1)}, within 2 deg after {np.round(f_["back"], 2)}, largest torque {np.round(f_["effort"], 1)}')

    # ---------------------------------------------------------------- checks after the audit
    head('checks after the audit')
    ages = np.arange(0.0, 0.1001, 0.002)  # the program works in steps of 2 ms
    for s in (1.0, 2.0, 4.0):
        w = np.array([facts(run(load=L, strength=s, delay=a, keep=False))['works'] for a in ages])
        print(f'strength {s}: oldest data that work (ms), empty, 0.5 and 1 kg:', [round(1000 * float(ages[w[:, i]].max())) for i in range(3)])
    print('20 ms, all three work at strength:', {s: bool(facts(run(load=L, strength=s, delay=0.02))['works'].all()) for s in (0.55, 0.56, 2.8, 2.85, 2.9)})
    print('two changes at once, empty hand:', {(s, a): bool(facts(run(load=0.0, strength=s, delay=a))['works'][0]) for s, a in ((1.0, 0.032), (1.75, 0.02), (1.75, 0.03), (1.75, 0.032))})
    print('a corner of the ranges of the 1,000 arms: empty, 50 ms, friction 0.05, 10.5 Nm: works', facts(run(load=0.0, delay=0.05, friction=0.05, motor=10.5))['works'], '; with friction 0.1:', facts(run(load=0.0, delay=0.05, motor=10.5))['works'])
    for hz in (4.0, 4.7, 9.0):
        print(f'0.5 kg, {hz} Hz: motion with control / without for strength 1, 2, 3:', [round(float(1 / abs(1 + loop(2 * math.pi * hz, 0.5, s, 0.02))), 2) for s in (1, 2, 3)])
    for s in (1.0, 3.0):
        o = run(load=0.5, strength=s, noise=0.05, push=0, delay=0.02, load_at=0.0, T=60.0)
        print(f'noise 0.05 deg for 60 s, strength {s}: standard deviation of the hand {o["q"][1500:, 0].std():.3f} deg, of the torque {o["u"][1500:, 0].std():.2f} Nm')
    # an arm that starts at rest at 23 degrees, below the point of no return: first the motor pushes down, then the controller takes over
    J1, h = float(inertia(1.0)), 0.0005
    for first in np.arange(0.0, 2.0, 0.05):
        q, v, low, back = math.radians(23), 0.0, 23.0, None
        for k in range(int(8 / h)):
            u = -7.0 if k * h < first else max(-7.0, min(7.0, KP * (math.radians(45) - q) - KD * v + P1 * math.cos(q)))
            v += h * (u - P1 * math.cos(q) - FRICTION * v) / J1
            q += h * v
            low = min(low, math.degrees(q))
            if abs(math.degrees(q) - 45) < 1 and abs(v) < 0.05:
                back = k * h
                break
        if back:
            print(f'from 23 deg at rest, 7 Nm: pushes down for {first:.2f} s, swings to {low:.0f} deg, back at 45 deg after {back:.2f} s')
            break

    HERE.joinpath('A6_chart_data.json').write_text(json.dumps(data))
