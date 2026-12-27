"""Checks the exercise of lecture A4, part 1, against a second model that needs no Webots: one mass, one wheel, one rotor.

    .venv/bin/python A4/A4_part1_check_ramp_model.py

A run ends by the same rules as in the exercise: the first of "at the top", "slipped back by 40 cm", "not one centimetre more in four
seconds" and "60 seconds". A motor that was switched off counts as "too hot", also if the robot still rolls over the line.

The rotor stands here in the equation of motion. While the motor drives, the wheel feels ETA G^2 J, as the disc on the axle in Webots.
When the wheel drives the motor, it feels G^2 J / ETA here. Webots keeps its disc.

Compared with the runs in Webots R2027a (table MEASURED, December 2026):
- the same end of all 13 runs, the times within 0.15 s;
- the current on the ramp within 0.1 A, with one exception: gear 20 with 2 m/s, 4.8 A here and 5.1 A in Webots. So this climb makes 28 W
  of heat in each motor here, and about 31 W in Webots. In this model the robot is still slowing down between 2 m and 3 m;
- in total 4 to 14% less heat for the gears that arrive (gear 30: 158 instead of 180 J). This model has a simpler tyre: at the start
  and at the two edges of the ramp the wheels of Webots need a little more current.
"""
import math

R, K, ETA, J, GAIN = 1.2, 0.05, 0.8, 5e-5, 0.3
FOOT, TOP, GOAL, AXLE, r = 1.2, 1.2 + 4 * math.cos(math.radians(12)), 5.55, 0.25, 0.1
STEADY = (2.0, 3.0)                                          # metres: the averages of current and speed are taken here
HOT, LONGEST = 125.0, 60.0


def drive(G, speed=1.0, load=20.0, battery=24.0, dt=0.0001):
    """Returns a dictionary: end ('arrived', 'motor too hot', 'too slow' or 'too weak'), time, hot_after, hottest, current, speed, heat, watts."""
    m = 14 + load + 6                                       # body and four wheels
    x = v = w = t = 0.0                                     # w: speed of the driven wheels, rad/s
    temp = hot = 25.0
    heat, off, off_x, far, steady, progress = 0.0, None, None, 0.0, [], (0.0, 0.0)
    sin, cos = math.sin(math.radians(12)), math.cos(math.radians(12))
    while True:
        U = max(-battery, min(battery, K * G * speed / r + GAIN * G * (speed / r - w)))
        I = 0.0 if off else (U - K * G * w) / R
        up = sum(FOOT < x + a < TOP for a in (AXLE, -AXLE)) / 2          # the share of the wheels that stand on the ramp
        # motor -> rotor -> gear -> wheel. The rotor takes its part before the gear
        T = K * I * G
        T, disc = (T * ETA, G * G * J * ETA) if T * w >= 0 else (T / ETA, G * G * J / ETA)
        normal = m * 9.81 * (0.5 + up * sin * 0.2 / 0.5) / 2              # one driven wheel, a little more on the ramp
        slip = w * r - v
        push = max(-normal, min(normal, 10000 * slip))                     # tyre: friction 1.0
        w += (T - push * r) / (0.0075 + disc) * dt
        v += (2 * push - m * 9.81 * sin * up) / (m + 2 * 0.0075 / r**2) * dt
        x += v * (cos if up else 1) * dt
        temp += (I * I * R - (temp - 25) / 5.2) / 5.0 * dt
        heat += 2 * I * I * R * dt
        hot, far, t = max(hot, temp), max(far, x), t + dt
        if temp > HOT and off is None:
            off, off_x = t, x
        if STEADY[0] < x < STEADY[1] and x == far and off is None:
            steady.append((v, I))
        if far > progress[1] + 0.01:
            progress = t, far
        rolled_back = far > FOOT + 0.05 and x < far - 0.4
        if x > GOAL or rolled_back or t > progress[0] + 4 or t > LONGEST:
            break
    # the motor that was switched off comes first, as in the exercise
    end = 'motor too hot' if off else 'arrived' if x > GOAL else 'too slow' if t > LONGEST else 'too weak'
    ok = far > STEADY[1] and not (off and off_x < STEADY[1])               # no averages after an interrupted climb
    mean = (lambda f: sum(f(q) for q in steady) / len(steady)) if ok else (lambda f: None)
    return dict(end=end, time=t if end == 'arrived' else None, hot_after=off, hottest=hot, current=mean(lambda q: q[1]), speed=mean(lambda q: q[0]),
                heat=heat, watts=mean(lambda q: q[1] ** 2 * R))


# gear, speed, load, battery: end, time (to the top, or until the motor is too hot), hottest, current and speed on the ramp, heat. From the README of the exercise
MEASURED = {
    (10,): ('motor too hot', 5.5, 125, 10.2, 0.65, 1095),
    (5,): ('motor too hot', 4.2, 125, None, None, 1056),
    (15,): ('arrived', 6.5, 81, 6.8, 0.84, 635),
    (20,): ('arrived', 6.1, 58, 5.1, 0.91, 370),
    (30,): ('arrived', 5.9, 41, 3.4, 0.96, 180),
    (40,): ('arrived', 5.8, 35, 2.5, 0.98, 111),
    (60,): ('arrived', 7.6, 31, 1.7, 0.73, 67),
    (100,): ('arrived', 12.2, 28, 1.0, 0.46, 42),
    (30, 2.0): ('arrived', 4.2, 39, 3.4, 1.33, 159),
    (20, 2.0): ('arrived', 3.3, 53, 5.1, 1.79, 309),
    (15, 2.0): ('arrived', 3.2, 71, 6.8, 1.84, 502),
    (30, 1.0, 60.0): ('arrived', 6.1, 78, 6.8, 0.92, 594),
    (40, 1.0, 20.0, 18.0): ('arrived', 7.3, 34, 2.5, 0.75, 109),
}

if __name__ == '__main__':
    show = lambda x, n: '-' if x is None else f'{x:.{n}f}'
    print('                          this model, in brackets Webots')
    print('gear speed load battery | end             time          hottest    A on ramp   m/s on ramp    heat J        W in each second of the climb')
    for a, (end, time, hottest, current, speed, joule) in MEASURED.items():
        q = drive(*a)
        pair = lambda x, y, n: f'{show(x, n)} ({show(y, n)})'
        print(f'{str(a):24s}| {q["end"]:14s}{pair(q["time"] or q["hot_after"], time, 1):>13s}{pair(q["hottest"], hottest, 0):>12s}{pair(q["current"], current, 1):>13s}'
              f'{pair(q["speed"], speed, 2):>14s}{pair(q["heat"], joule, 0):>13s}{show(q["watts"], 1):>9s}  {100 * (q["heat"] / joule - 1):+.0f}%')
        assert q['end'] == end, a
    q = drive(10, 2.5, 30.0)  # the motor is switched off, and the robot still rolls over the line: this is no arrival
    print('(10, 2.5, 30.0)         |', q['end'], 'after', show(q['hot_after'], 1), 's, time to the top', q['time'])
    assert q['end'] == 'motor too hot' and q['time'] is None
