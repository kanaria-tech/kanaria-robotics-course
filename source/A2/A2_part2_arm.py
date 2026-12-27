"""The arm of A2 part 2 with everything visible: one joint, 1.2 kg, 12 Nm. Used by the animations and by A2_part2_numbers.py.

run(...) gives time, angle and the torque of every single term (P, I, D, weight from the model), so that a picture can show who pushes.
The controller is the one of the exercise A2_2_lifting_arm. A2_part2_simulations.lift gives the same angles (tested in A2_part2_numbers.py)."""

import math
from types import SimpleNamespace

import numpy as np

G, MASS, C, INERTIA, FRICTION, LIMIT = 9.81, 1.2, 0.30, 0.128, 0.1, 12.0
WEIGHT = MASS * G * C  # 3.53 Nm, the torque of gravity with the arm horizontal
rad, deg = math.radians, math.degrees


def run(kp=20.0, ki=0.0, kd=0.0, T=6.0, start=-90.0, target=0.0, limit=LIMIT, clamp=True, model=0.0, every=1, constant=None, extra=lambda t: 0.0,
        ki_from=0.0, held_until=0.0, noise=0.0, tau_filter=0.0, back=0.0, seed=0, dt=0.002, sub=4, speed0=0.0, base=0.0, most=None):
    """Angles in degrees. constant: torque without a look at the arm (open loop). model: mass that the program believes, 0 = no weight term.
    extra(t): additional mass in kg at the weight (0.42 m). ki_from: the I term starts at this time. held_until: a person holds the arm.
    noise: standard deviation of the sensor in degrees. tau_filter: time constant of a filter for the speed. back: gain of back-calculation.
    base: constant torque that is always added. most: largest value of the I term in Nm."""
    q, w = rad(start), speed0
    old, memory, seen = q, 0.0, q
    speed_f = 0.0
    n = round(T / dt)
    r = np.random.default_rng(seed)
    out = {k: np.zeros(n + 1) for k in ('q', 'w', 'p', 'i', 'd', 'g', 'u', 'wish', 'seen', 'weight')}
    P = I = D = W = u = wish = 0.0
    out['q'][0] = out['seen'][0] = start
    h_ctrl = every * dt
    for k in range(1, n + 1):
        t = k * dt
        if k % every == 0:
            y = q + (rad(noise) * r.normal() if noise else 0.0)
            seen = y
            e = rad(target) - y
            speed = (y - old) / h_ctrl
            old = y
            if tau_filter:
                speed_f += h_ctrl / (tau_filter + h_ctrl) * (speed - speed_f)
                speed = speed_f
            P, D, I = kp * e, -kd * speed, ki * memory
            if most is not None:
                I = max(-most, min(most, I))
                memory = I / ki
            W = model * G * C * math.cos(y) if model else 0.0
            wish = P + I + D + W + base if constant is None else constant
            u = max(-limit, min(limit, wish))
            if ki and t >= ki_from:
                if back:
                    memory += (e + back * (u - wish)) * h_ctrl
                elif not clamp or abs(wish) < limit:
                    memory += e * h_ctrl
        m = extra(t)
        inertia, pull = INERTIA + m * 0.42**2, WEIGHT + m * G * 0.42
        for _ in range(sub):
            h = dt / sub
            w += h * (u - FRICTION * w - pull * math.cos(q)) / inertia
            if t < held_until:
                w = 0.0
            q += h * w
        for name, v in zip(out, (deg(q), w, P, I, D, W, u, wish, deg(seen), -pull * math.cos(q))):
            out[name][k] = v
    for name in ('p', 'i', 'd', 'g', 'u', 'wish', 'weight'):
        out[name][0] = out[name][1]
    return SimpleNamespace(t=np.arange(n + 1) * dt, **out)


def measure(t, q, target=0.0, band=2.0):
    """The report of the exercise (tools.py of A2_2_lifting_arm), for every simulation of this lecture. Angles in degrees.
    mean: target minus angle, mean of the last half second. top: highest point above the target, never negative. swing: highest minus lowest
    angle in the last half second. settled: from this sample until the end the angle is inside the band. None: it was not inside for the
    whole last half second. The target may be a number or an array with the plan."""
    half = round(0.5 / (t[1] - t[0]))
    late = np.where(np.abs(q - target) > band)[0]
    settled = 0.0 if not len(late) else t[late[-1] + 1] if late[-1] + 1 < len(t) else np.inf
    return dict(mean=round(float(np.mean((target - q)[-half:])), 2), top=round(float(max(0.0, (q - target).max())), 1), swing=round(float(np.ptp(q[-half:])), 1),
                settled=round(float(settled), 3) if settled <= t[-1] - 0.5 + 1e-9 else None)


def facts(o, target=0.0, band=2.0):
    """measure() for the result of run()"""
    return measure(o.t, o.q, target, band)
