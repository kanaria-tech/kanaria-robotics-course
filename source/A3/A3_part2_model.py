"""Models that several scripts of A3, part 2 use: the number 0.59, the distance sensor of the exercise, a CAN bus.
The scripts of the figures and A3_part2_numbers.py import this file, so that a number is the same everywhere."""

import math, random

import numpy as np

# ---- the number of the lecture. The meal robot drives at 0.5 m/s towards the counter. All lengths in mm, times in ms.
SPEED = 0.5  # m/s = mm/ms
PERIOD = 10  # one measurement every 10 ms
SENSOR_DELAY = 60
WINDOW = 9
FILTER_DELAY = (WINDOW - 1) // 2 * PERIOD
OFFSET = 35
SIGMA = 15
TRUTH = 500  # what a tape measure says at the moment when the program prints its number
NINE = [597, 612, 590, 241, 603, 566, 592, 574, 581]  # the last nine values of the sensor, the oldest first


def nine_truth():
    """the true distance when each of the nine values was measured"""
    return [TRUTH + SPEED * (SENSOR_DELAY + PERIOD * (WINDOW - 1 - i)) for i in range(WINDOW)]


def balance():
    """number of the program = truth + too old (sensor) + too old (filter) + offset + rest of the noise.
    The filter counts with its delay on average, 40 ms. This time the median took the third value, which is 60 ms older than the newest one,
    so the number is 120 ms old and not 100. The rest of 5 mm is what chance leaves: 10 mm more from the age, 5 mm less from the noise of this value."""
    n = sorted(NINE)[WINDOW // 2]
    a, b = SPEED * SENSOR_DELAY, SPEED * FILTER_DELAY
    return dict(number=n, truth=TRUTH, sensor=a, filter=b, offset=OFFSET, noise=n - TRUTH - a - b - OFFSET)


# ---- the distance sensor: the same model and the same random numbers as in the exercise A3_2_ten_centimetres.
# Only the rounding to 1 mm is missing here: the figures show the distribution before it.
class Sensor:
    def __init__(s, seed=0):
        s.random, s.late = random.Random(seed), []

    def read(s, truth):
        """truth and result in metres. One call every 10 ms"""
        v = truth + 0.035 + s.random.gauss(0, 0.015)
        if s.random.random() < 0.03:
            v -= s.random.uniform(0.15, 0.5)
        s.late.append(v)
        return s.late.pop(0) if len(s.late) > 6 else s.late[0]


def standing(n=1000, at=0.5, seed=0):
    """the experiment CALIBRATE = True: stand still, read 1010 values, leave out the first ten"""
    s = Sensor(seed)
    return np.array([s.read(at) for _ in range(n + 10)][10:]) * 1000


def counter_drive(seed, corrected=False, lecture=True):
    """One drive to the counter with the sensor and the rule of the exercise: noise, dust, 60 ms, median of nine, brake with 2 m/s2 as soon as
    10 cm and the braking distance are left. lecture=True puts the nine values of the lecture where 500 mm are left when the last of them arrives.
    corrected: the program subtracts the offset and speed x delay. Returns the true distance and the number of the program every 10 ms, in mm."""
    r = random.Random(seed)

    def value(truth):
        v = truth + OFFSET + r.gauss(0, SIGMA)
        if r.random() < 0.03:
            v -= r.uniform(150, 500)
        return round(v)

    late = SENSOR_DELAY // PERIOD
    start = 1080.0
    first = int((start - nine_truth()[0]) / (SPEED * PERIOD))  # the step in which the first of the nine values is measured
    seen = [value(start) for _ in range(WINDOW + late)]
    d, v, brake, T, P = start, SPEED, False, [], []
    for k in range(400):
        new = value(d)
        seen.append(NINE[k - first] if lecture and 0 <= k - first < WINDOW else new)
        p = sorted(seen[-WINDOW - late : -late])[WINDOW // 2] - (OFFSET + v * (SENSOR_DELAY + FILTER_DELAY) if corrected else 0)
        T.append(d)
        P.append(p)
        brake = brake or p <= 100 + 1000 * SPEED**2 / 4
        v = max(0.0, v - 0.02) if brake else v
        d -= v * PERIOD
        if v < 1e-9 and k > 30 and T[-1] == T[-15]:
            break
    return T, P


def moving(f, w, x):
    """filter f over the last w values"""
    return np.array([f(x[max(0, i - w + 1) : i + 1]) for i in range(len(x))])


# ---- CAN (Davis, Burns, Bril, Lukkien 2007). Times in microseconds
def can_bits(s, extended=False):
    """A frame with s data bytes has at most this many bits, stuff bits and the pause of 3 bits included. A bound: with 8 bytes and an
    11-bit identifier the fixed bits of the frame leave room for one stuff bit less (can_stuff_bits), so 134 and not 135."""
    g = 54 if extended else 34
    return g + 8 * s + 13 + (g + 8 * s - 1) // 4


def can_stuff_bits(s):
    """The largest number of stuff bits in a frame with an 11-bit identifier, if start bit and control bits have their fixed values.
    Identifier, data and even the checksum are free here, so a real frame has never more."""
    bits = [(0,)] + [(0, 1)] * 11 + [(0,)] * 3 + [(int(b),) for b in f'{s:04b}'] + [(0, 1)] * (8 * s + 15)
    most = {(None, 0): 0}  # (last bit on the wire, how many equal ones): most stuff bits so far
    for allowed in bits:
        new = {}
        for (last, run), n in most.items():
            for b in allowed:
                state, m = (b, run + 1 if b == last else 1), n
                if state[1] == 5:
                    state, m = (1 - b, 1), n + 1
                new[state] = max(m, new.get(state, 0))
        most = new
    return max(most.values())


def can_response(msgs, tau=1.0):
    """msgs: (name, bytes, period in us), the most urgent first. Longest wait w and response time w + C of each message.
    Sufficient test of Davis et al. (2007): B is the longest frame on the bus, the own one included. It is never too short as long as
    the result is not longer than the period; otherwise the function stops with an error."""
    C = [can_bits(m[1]) * tau for m in msgs]
    out = []
    for i, (n, s, T) in enumerate(msgs):
        B = max(C)
        w = B
        while True:
            if w + C[i] > T:
                raise ValueError(f'{n}: no bound, the wait grows beyond the period')
            new = B + sum(math.ceil((w + tau) / msgs[k][2]) * C[k] for k in range(i))
            if new == w:
                break
            w = new
        out.append((n, B, w, w + C[i], T))
    return out


def can_simulate(msgs, tau=1.0, seconds=20, seed=1):
    """longest response time of each message seen on a simulated bus, independent runs of one second, each with new random phases"""
    r = np.random.default_rng(seed)
    C = [can_bits(m[1]) * tau for m in msgs]
    worst = [0.0] * len(msgs)
    for _ in range(seconds):
        ev = sorted((t, i) for i, m in enumerate(msgs) for t in np.arange(r.uniform(0, m[2]), 1e6, m[2]))
        t, k, q = 0.0, 0, []
        while k < len(ev) or q:
            if not q:
                t = max(t, ev[k][0])
            while k < len(ev) and ev[k][0] <= t:
                q.append((ev[k][1], ev[k][0]))
                k += 1
            q.sort()
            i, t0 = q.pop(0)
            t += C[i]
            worst[i] = max(worst[i], t - t0)
    return worst
