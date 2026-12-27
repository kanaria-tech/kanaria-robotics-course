"""Extra checks for D2, part 1, made after the audit of December 2026. Results: D2_part1_extra_checks.json

    python3 D2/D2_part1_extra_checks.py            everything, about 3 minutes
    python3 D2/D2_part1_extra_checks.py tried      only this part: tried shaping sizes goal judge copies dogs2 (dogs2 trains 24 more half dogs, about 10 minutes)"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2', ROOT + '/webots_exercises/D2_1_too_weak/controllers/swing_up']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math, pickle, random
import numpy as np

FILE = 'D2/D2_part1_extra_checks.json'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]


def keep(**k):
    R = json.load(open(FILE)) if os.path.exists(FILE) else {}
    R.update(k)
    json.dump(R, open(FILE, 'w'), indent=0)


# ---------- how many of the 2,700 numbers were really tried (not: how many changed)
def tried(job):
    from practice import Table, move, points, MOVES

    first, seed, stop = job
    T, seen, at = Table(first), set(), None
    rng = random.Random(seed)
    for n in range(1000):
        if n == stop:
            at = len(seen), len({s for s in seen if 9 <= s[0] // 25 < 27})
        angle, speed = -math.pi / 2 + rng.uniform(-0.1, 0.1), 0.0
        cell = T.cell(angle, speed)
        rate = 0.35 - 0.3 * n / 1000
        for _ in range(120):
            row = T.q[cell]
            a = rng.randrange(3) if rng.random() < 0.1 else row.index(max(row))
            seen.add((cell, a))
            angle, speed = move(angle, speed, MOVES[a], 1.2)
            cell = T.cell(angle, speed)
            row[a] += rate * (points('height', angle, speed) + 0.95 * max(T.q[cell]) - row[a])
    return len(seen), at


# ---------- another goal: stay near an angle from the bottom. 0, +-2 Nm hold the arm still only at 0, 34.5, 145.5 and 180 degrees
def goal(job):
    import practice as P

    degrees, tolerance, seed = job
    g = math.radians(degrees) - math.pi / 2
    off = lambda a: abs((a - g + math.pi) % (2 * math.pi) - math.pi)
    P.points = lambda kind, a, w: -min(1.0, off(a) / (math.pi / 2))
    P.Table.is_up = lambda self, a: off(a) < math.radians(tolerance)
    T = P.Table(0.0)
    exams = P.practise(T, 1000, 0.1, 0.95, 'goal', 1.2, seed)
    a, w, d = -math.pi / 2, 0.0, []
    for _ in range(400):
        a, w = P.move(a, w, T.best(T.cell(a, w)), 1.2)
        d.append(math.degrees(a) + 90)
    return float(np.median(exams[-5:])), min(d[200:]), max(d[200:])


if __name__ == '__main__':
    if do('goal'):
        from multiprocessing import Pool

        r = {}
        with Pool(2) as pool:
            for degrees, tolerance in ((20, 5), (34.5, 5)):
                q = pool.map(goal, [(degrees, tolerance, s) for s in range(1, 21)])
                r[f'{degrees} +- {tolerance}'] = dict(arms=len(q), learned=sum(v[0] > 0.5 for v in q), lowest=round(min(v[1] for v in q), 1), highest=round(max(v[2] for v in q), 1))
                print('goal', degrees, 'degrees, permitted error', tolerance, r[f'{degrees} +- {tolerance}'], '(angles: seconds 10 to 20)', flush=True)
        keep(goal=r)

    # ---------- the judge of the comparisons sees the angle in steps of 10 degrees: how often does it turn two films round?
    if do('judge'):
        from D2_part1_deeper_numbers import mv, cel

        def film(rng):
            q, w, exact, steps = rng.uniform(-math.pi, math.pi), rng.uniform(-6, 6), 0.0, 0.0
            for _ in range(20):
                q, w = mv(q, w, (rng.randrange(3) - 1) * 2.0)
                exact += math.sin(q) / 20
                steps += math.sin((cel(q, w) // 25 + 0.5) * 2 * math.pi / 36 - math.pi / 2) / 20
            return exact, steps

        rng, wrong = random.Random(0), []
        for _ in range(10000):
            (a, A), (b, B) = film(rng), film(rng)
            if (a > b) != (A > B):
                wrong.append(abs(a - b) * 30)
        r = dict(pairs=10000, turned_round=len(wrong), largest_difference_cm=round(max(wrong), 2))
        print('judge', r, flush=True)
        keep(judge=r)

    # ---------- how many copies are better than the recorded arm, by any amount? The same arms and recordings as in D2_part1_deeper_numbers.py stitch
    if do('copies'):
        from D2_part1_deeper_numbers import learn as arm50, run as exam, record, offline

        T, k = [], 0
        while len(T) < 50:
            Q, C = arm50(7000 + k, 300, 0, 0.1, 0.0, 0, 0.0)
            if 0.0 < C[-1] < 0.5:
                T.append((Q, C[-1]))
            k += 1
        r = {}
        for n in (6000, 30000, 120000):
            q = np.array([[exam(p, 200)[0] - t for p in offline(record(Q, s, n, 0.1), True)] for s, (Q, t) in enumerate(T)])
            r[str(n // 1200)] = {nm: dict(better=int((q[:, i] > 1e-9).sum()), equal=int((abs(q[:, i]) < 1e-9).sum())) for i, nm in enumerate(('careful', 'copy'))}
            print('recordings', n // 1200, 'min', r[str(n // 1200)], flush=True)
        keep(copies=r)

    if do('tried'):
        from multiprocessing import Pool

        r = {}
        with Pool(4) as pool:
            for first in (0.0, -20.0):
                q = pool.map(tried, [(first, s, 100) for s in range(1, 51)])
                r[str(first)] = dict(tried=float(np.median([v[0] for v in q])), least=min(v[0] for v in q), most=max(v[0] for v in q), after100=float(np.median([v[1][0] for v in q])), after100_upper=float(np.median([v[1][1] for v in q])))
                print('start value', first, r[str(first)], flush=True)
        keep(tried=r)

    # ---------- signposts: the potential of the slides is k (height - 1); the same with k height
    if do('shaping'):
        import numba as nb
        from D2_part1_deeper_numbers import cel, mv, run

        @nb.njit
        def learn(seed, k, off):
            np.random.seed(seed)
            Q, C = np.zeros((900, 3)), np.zeros(51)
            for n in range(1000):
                if n % 20 == 0:
                    C[n // 20] = run(Q, 200)[0]
                q, w = -math.pi / 2 + np.random.uniform(-0.1, 0.1), 0.0
                c, rate = cel(q, w), 0.35 - 0.3 * n / 1000
                for t in range(120):
                    a = np.random.randint(0, 3) if np.random.random() < 0.1 else int(np.argmax(Q[c]))
                    h0 = (1 + math.sin(q)) / 2 - off
                    q, w = mv(q, w, (a - 1) * 2.0)
                    d, h = cel(q, w), (1 + math.sin(q)) / 2 - off
                    r = (0.0 if math.sin(q) > 0.94 else -1.0) + k * (0.95 * h - h0)
                    Q[c, a] += rate * (r + 0.95 * Q[d].max() - Q[c, a])
                    c = d
            C[-1] = run(Q, 200)[0]
            return C

        r = {}
        for k, off in ((0, 1), (1, 1), (5, 1), (1, 0), (5, 0)):
            C = [learn(3000 + s, k, off) for s in range(50)]
            hit = [next((i * 2.0 for i, v in enumerate(c) if v > 0.5), 999) for c in C]
            r[f'{k}|height-{off}'] = dict(good=int(sum(np.median(c[-5:]) > 0.5 for c in C)), first=float(np.median(hit)))
            print('k', k, 'potential k (height -', off, ')', r[f'{k}|height-{off}'], flush=True)
        keep(shaping=r)

    # ---------- how many adjustable numbers has each method?
    if do('sizes'):
        import jax
        import D2_part1_deep_rl as rl

        n = lambda P: int(sum(np.size(v) for v in jax.tree.leaves(P)))
        key = jax.random.PRNGKey(0)
        d, p, s = rl.dqn()[0](key), rl.ppo()[0](key), rl.sac()[0](key)
        r = dict(dqn=n(d[0]), ppo=n(p[0]), sac=n(s[0]) + n(s[1]))
        print(r)
        keep(sizes=r)

    # ---------- a second group of 24 new half dogs for ONE question that was fixed before: does variation help with a trunk that is 30% heavier?
    if do('dogs2'):
        from multiprocessing import Pool
        import D2_part1_half_dog_learns_to_walk as dog

        jobs = [(s, 1.0, 100) for s in range(13, 25)] + [(s, 1.0, 100, 'vary') for s in range(13, 25)]
        with Pool(4) as pool:
            Q = pool.map(dog.train, jobs, chunksize=1)
        r = {}
        for group in ('', '_vary'):
            B = [pickle.load(open(f'D2/intermediate/dog{group}{s}.pkl', 'rb'))[0][100] for s in range(13, 25)]
            for nm, k in {'as in training': {}, 'trunk 30% heavier': dict(mass=1.3)}.items():
                dog.world(**k)
                T = [[dog.look(b, 900 + i) for i in range(4)] for b in B]
                r[f'{"varied" if group else "one world"}|{nm}'] = int(sum(all(t[0] > 3.99 and t[1] > 2 and t[2] > 0.25 and t[3] < 20 and t[4] == 0 for t in q) for q in T))
        dog.world()
        print('second group', r, flush=True)
        keep(dogs2=r)
