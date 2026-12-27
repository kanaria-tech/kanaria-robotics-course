"""The arm of lecture A6 as a small calculation, many arms at once. Used by A6_numbers.py and by the pictures and animations.

The arm is the one of A2, part 2: 1.2 kg, centre of mass 0.30 m from the joint, inertia 0.128 kg m2, joint friction 0.1 Nms/rad.
The hand is 0.42 m from the joint. It holds a load that the program does not know. The program is the one of the exercise
A6_three_loads: P, I and D on an angle that is `delay` seconds old, times `strength`, plus the known weight of the arm itself.
Webots solves the same task with its own physics engine; A6_numbers.py compares the two."""

import math

import numpy as np

G, MASS, C, INERTIA, FRICTION, HAND = 9.81, 1.2, 0.30, 0.128, 0.1, 0.42
WEIGHT = MASS * G * C  # 3.53 Nm: torque of the weight of the arm when it is horizontal
KP, KI, KD, MOTOR, DT = 20.0, 40.0, 3.0, 12.0, 0.002
LOADS = (0.0, 0.5, 1.0)


def inertia(load):
    return INERTIA + np.asarray(load) * HAND**2


def pull(load):
    """Torque of the weight at the horizontal, in Nm."""
    return WEIGHT + np.asarray(load) * G * HAND


def run(
    load=0.0,
    strength=1.0,
    delay=0.0,
    motor=MOTOR,
    push=10.0,
    target=0.0,
    kp=KP,
    ki=KI,
    kd=KD,
    T=8.0,
    load_at=0.5,
    push_at=4.0,
    push_time=0.1,
    start=None,
    speed0=0.0,
    knows=None,
    friction=FRICTION,
    shake=0.0,
    shake_hz=1.0,
    noise=0.0,
    every=1,
    tau_filter=0.0,
    clamp=True,
    dry=0.0,
    seed=0,
    dt=DT,
    sub=4,
    keep=True,
    rule=False,
    later=None,
    held=0.0,
):
    """All arguments may be arrays of the same shape: one arm for each entry. Angles in degrees, 0 is horizontal, up is positive.
    push: force on the hand in N, downwards when the arm is horizontal, for push_time seconds. knows: mass in the hand that the program knows of (kg), from the moment the load arrives. shake: torque in Nm that swings with shake_hz. every: control in every n-th step.
    rule: the three steps of our solution of the exercise that read the torque for the load from the sum and choose the strength from it. later: (time, strength): from this time on another strength.
    held: torque in Nm that the sum of I already holds at the start."""
    one = np.broadcast(*[np.asarray(a, float) for a in (load, strength, delay, motor, push, target, kp, ki, kd, speed0, shake, shake_hz, friction, noise, 0 if start is None else start, dry)])
    shape = one.shape or (1,)
    f = lambda a: np.broadcast_to(np.asarray(a, float), shape).copy()
    load, strength, delay, motor, push, target, kp, ki, kd, w, shake, shake_hz, friction, noise, dry = (
        f(a) for a in (load, strength, delay, motor, push, target, kp, ki, kd, speed0, shake, shake_hz, friction, noise, dry)
    )
    more = 0.0 if knows is None else f(knows) * G * HAND  # what the program knows about the load, from the moment it gets the load
    tg = np.radians(target)
    q = tg.copy() if start is None else np.radians(f(start))
    r = np.random.default_rng(seed)
    n, late = round(T / dt), np.rint(delay / dt).astype(int)
    size = int(late.max()) + 1
    past = np.repeat(q[None], size, 0)  # the queue of old angles
    idx = np.indices(shape)
    total, old, u, speed_f = f(held) / np.where(strength * ki == 0, 1, strength * ki), q.copy(), np.zeros(shape), np.zeros(shape)
    Q, U, W, Y = ([np.degrees(q)], [u.copy()], [w.copy()], [np.degrees(q)]) if keep else ([], [], [], [])
    for k in range(1, n + 1):
        t = k * dt
        past[k % size] = q + (np.radians(noise) * r.normal(size=shape) if noise.any() else 0.0)
        if k % every == 0:
            y = past[(((k - np.minimum(late, k)) % size),) + tuple(idx)]
            h = every * dt
            e, speed = tg - y, (y - old) / h
            old = y
            if tau_filter:
                speed_f += h / (tau_filter + h) * (speed - speed_f)
                speed = speed_f
            wish = strength * (kp * e + ki * total - kd * speed) + (WEIGHT + (more if t >= load_at else 0.0)) * np.cos(y)
            if later and t >= later[0]:
                wish += (later[1] - strength) * (kp * e + ki * total - kd * speed)
            if rule:
                load_torque = 20 * total
                wish = (0.45 + 0.08 * np.clip(load_torque, 0, 4)) * (kp * e - kd * speed) + load_torque + WEIGHT * np.cos(y)
            total += np.where((np.abs(wish) < motor) | (not clamp), e * h, 0.0)
            u = np.clip(wish, -motor, motor)
        m = load if t >= load_at else 0.0 * load
        J, P = inertia(m), pull(m)
        ext = np.where((t >= push_at) & (t < push_at + push_time), -push * HAND, 0.0) + shake * np.sin(2 * math.pi * shake_hz * t)
        for _ in range(sub):
            a = u + ext - P * np.cos(q)
            if dry.any():
                a = a - dry * np.tanh(w / 0.01)
            w = (w + dt / sub * a / J) / (1 + dt / sub * friction / J)
            q = q + dt / sub * w
        if keep:
            Q.append(np.degrees(q))
            U.append(u.copy())
            W.append(w.copy())
            Y.append(np.degrees(old))
        else:
            Q.append(np.degrees(q).astype(np.float32))
            U.append(u.astype(np.float32))
    return dict(t=np.arange(len(Q)) * dt + (0 if keep else dt), q=np.array(Q), u=np.array(U), w=np.array(W), y=np.array(Y), target=target, load_at=load_at, push_at=push_at, dt=dt)


def facts(o, band=2.0, still=0.5):
    """The numbers of the exercise. works: in the last second before the push and in the last second of the run the arm is within
    2 degrees of the target and moves by less than 0.5 degrees (from its lowest to its highest point): this is "calm".
    back: seconds after the push from which on it stays within 2 degrees. It may still move inside this band, so it is not yet calm."""
    t, d = o['t'], o['q'] - o['target']
    before, after, end = t < o['push_at'], t >= o['push_at'], t >= t[-1] - 1.0
    calm = (t >= o['push_at'] - 1.0) & before
    out = np.abs(d) >= band

    def back(mask):
        m = out & mask[:, None].reshape((-1,) + (1,) * (d.ndim - 1))
        last = np.where(m.any(0), len(t) - 1 - np.argmax(m[::-1], 0), -1)
        first = np.argmax(mask)
        return np.where(last < 0, 0.0, (last + 1 - first) * o['dt'])

    late = (t >= o['load_at'])
    works = (np.abs(d[calm]).max(0) < band) & (np.abs(d[end]).max(0) < band) & (np.ptp(d[calm], axis=0) < still) & (np.ptp(d[end], axis=0) < still)
    return dict(
        back=back(after),
        settle=back(late & before),
        lowest=-d.min(0),
        dip_load=-d[before].min(0),
        dip_push=-d[after].min(0),
        highest=d.max(0),
        effort=np.abs(o['u'][late]).max(0),
        swing=np.ptp(d[end], axis=0),
        end=d[end].mean(0),
        works=works,
    )
