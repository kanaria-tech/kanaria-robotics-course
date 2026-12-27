"""A small network learns to follow the car ahead by watching a driver (calculated). Two students: one sees the road,
the other one also gets its own last acceleration. Test 1: the recording (no feedback). Test 2: it drives (feedback).
    .venv/bin/python C9/C9_learner.py   ->  C9_learner.json          about 3 minutes"""

import json
import warnings
from pathlib import Path

import numpy as np
from sklearn.neural_network import MLPRegressor

warnings.filterwarnings('ignore')
DT = 0.1
NOISE = (0.08, 0.7)  # the measured distance is wrong by about 8%, the closing speed by 0.7 m/s


def lead(rng, seconds=120):
    """speed of the car ahead: city traffic, between stops and 50 km/h"""
    v, out, wish = 0.0, [], 0.0
    left = rng.uniform(1, 4)
    for _ in range(int(seconds / DT)):
        left -= DT
        if left <= 0:
            wish = 0.0 if wish > 0 and rng.random() < 0.5 else rng.uniform(4, 13.9)
            left = rng.uniform(3, 8) if wish == 0 else rng.uniform(6, 16)
        v += np.clip((wish - v) * 0.8, -2.5, 1.8) * DT
        out.append(max(0.0, v))
    return np.array(out)


def driver(gap, v, closing):
    """the teacher: the following rule of the exercise, 1.5 s behind the car ahead"""
    room = 2 + max(0.0, v * 1.5 + v * closing / (2 * np.sqrt(2.0 * 2.0)))
    return float(np.clip(2.0 * (1 - (v / 13.9) ** 4 - (room / max(gap, 0.3)) ** 2), -7, 2))


def see(rng, gap, v, closing):
    return [gap * (1 + NOISE[0] * rng.normal()), v, closing + NOISE[1] * rng.normal()]


def checker(s, wish):
    """the rule outside of the network: brake with 6 m/s^2 if the measured distance is shorter than
    1 m + the way of 0.4 s + (closing speed)^2 / (2 * 4 m/s^2). Else the wish of the network passes."""
    gap, v, closing = s
    return -6.0 if v > 0.1 and gap < 1.0 + 0.4 * v + max(0.0, closing) ** 2 / (2 * 4.0) else wish


def ride(rng, vl, control):
    """returns the log (distance, own speed, acceleration, what was seen, last acceleration, speed ahead) at the beginning of every step,
    the state after the last step (distance, own speed, acceleration, speed ahead), and: was there a contact?"""
    gap, v, a, log = 2.5, 0.0, 0.0, []
    for u in vl:
        s = see(rng, gap, v, v - u)
        new = control(s, a, (gap, v, v - u))
        log.append((gap, v, new, *s, a, u))
        a = new
        v = max(0.0, v + a * DT)
        gap += (u - v) * DT
        if gap <= 0:
            break
    return np.array(log), (gap, v, a, u), gap <= 0


def teach(seed, rides=60):
    rng = np.random.default_rng(seed)
    logs = [ride(rng, lead(rng), lambda s, a, true: 0.6 * a + 0.4 * driver(*true))[0] for _ in range(rides)]
    return np.concatenate(logs)


def longest(still):
    """longest time in one piece, in seconds"""
    best = now = 0
    for x in still:
        now = now + 1 if x else 0
        best = max(best, now)
    return best * DT


def exam(control, rides=100, keep=None):
    """60 s in city traffic, for every program the same 100 rides. Counts the rides with: a contact; a car that stands for more than
    5 s in one piece although the car ahead drives; the same at the end of the ride; real braking harder than 4 m/s^2 in any step, also in the
    last one; a step in by the checker; hard braking in a ride in which the checker never stepped in. And: how much faster we were at the contacts"""
    r = np.random.default_rng(5000)
    n = dict(contact=0, stuck=0, stuck_at_the_end=0, hard=0, stepped_in=0, hard_without_step_in=0)
    follow, steps, faster = [], 0, []
    for k in range(rides):
        q = np.random.default_rng(int(r.integers(1 << 30)))
        count = [0]
        log, end, contact = ride(q, lead(q, 60), lambda s, a, true: control(s, a, true, count))
        still = (log[:, 1] < 0.1) & (log[:, 7] > 3)
        n['contact'] += contact
        n['stuck'] += longest(still) > 5
        n['stuck_at_the_end'] += bool(still[-1])
        hard = bool((-np.diff(np.append(log[:, 1], end[1])) / DT > 4).any())
        n['hard'] += hard
        n['stepped_in'] += count[0] > 0
        n['hard_without_step_in'] += hard and count[0] == 0
        if contact:
            faster.append(3.6 * (end[1] - end[3]))
        steps += count[0] / len(log) / rides
        follow.append(np.median(log[:, 0]))
        if keep is not None and k < 12:
            keep.append(np.vstack([log[:, [0, 1, 2, 7]], end]).round(4).tolist())   # the last row: after the last step
    return {k: int(v) for k, v in n.items()} | dict(share_of_time_stepped_in=round(100 * steps, 2), distance=round(float(np.mean(follow)), 1),
                                                      faster_at_contact=round(float(np.median(faster)), 1) if faster else None)


def main():
    J = {'runs': [], 'teacher': exam(lambda s, a, true, c: 0.6 * a + 0.4 * driver(*true)),
         'teacher sees like the students': exam(lambda s, a, true, c: 0.6 * a + 0.4 * driver(*s)),       # only the noise is new
         'teacher sees like the students, not smooth': exam(lambda s, a, true, c: driver(*s)),
         'teacher with checker': None}

    def with_checker(f):
        def g(s, a, true, c):
            wish = f(s, a, true, c)
            new = checker(s, wish)
            c[0] += new != wish
            return new
        return g
    J['teacher with checker'] = exam(with_checker(lambda s, a, true, c: 0.6 * a + 0.4 * driver(*s)))
    print(J)
    test = teach(999, 20)
    for seed in range(8):
        D = teach(seed)
        for name, cols in (('road', [3, 4, 5]), ('road and own last acceleration', [3, 4, 5, 6])):
            X, y = D[:, cols], D[:, 2]
            m, s = X.mean(0), X.std(0)
            net = MLPRegressor(hidden_layer_sizes=(32, 32), max_iter=60, random_state=seed, early_stopping=True).fit((X - m) / s, y)
            say = lambda Z: net.predict((Z - m) / s)
            Z = test[:, cols]
            error = float(np.abs(say(Z) - test[:, 2]).mean())
            f = lambda s_, a, true, c: float(np.clip(say(np.array([(s_ + [a])[: len(cols)]]))[0], -7, 2))
            keep = J.setdefault('example ' + name, []) if seed == 0 else None
            a = exam(f, keep=keep)
            b = exam(with_checker(f))
            more = {}
            if len(cols) == 4:                                  # how much does the answer follow the own last acceleration? (teacher: 0.6)
                up, down = Z.copy(), Z.copy()
                up[:, 3] += 0.25; down[:, 3] -= 0.25
                more['weight_of_last'] = round(float(((say(up) - say(down)) / 0.5).mean()), 3)
                near, far = Z.copy(), Z.copy()                  # and the distance? (compared with the teacher's rule)
                near[:, 0] *= 0.8
                more['answer_to_20%_less_distance'] = round(float((say(near) - say(Z)).mean()), 3)
                T = lambda A: np.array([0.4 * driver(*q) for q in A[:, :3]])
                more['teacher_to_20%_less_distance'] = round(float((T(near) - T(Z)).mean()), 3)
            J['runs'].append(dict(seed=seed, sees=name, error=round(error, 3), **a, checked=b, **more))
            print(J['runs'][-1], flush=True)
    for name in ('road', 'road and own last acceleration'):
        R = [x for x in J['runs'] if x['sees'] == name]
        J['sum ' + name] = {k: sum(x[k] for x in R) for k in ('contact', 'stuck', 'stuck_at_the_end', 'hard')} | {'checked ' + k: sum(x['checked'][k] for x in R) for k in ('contact', 'stuck', 'stuck_at_the_end', 'hard', 'stepped_in', 'hard_without_step_in')} | {
            'range contact': [min(x['contact'] for x in R), max(x['contact'] for x in R)], 'error': [min(x['error'] for x in R), max(x['error'] for x in R)],
            'time stepped in': round(sum(x['checked']['share_of_time_stepped_in'] for x in R) / 8, 2)}
        print(name, J['sum ' + name])
    json.dump(J, open(Path(__file__).with_name('C9_learner.json'), 'w'))


if __name__ == '__main__':
    main()
