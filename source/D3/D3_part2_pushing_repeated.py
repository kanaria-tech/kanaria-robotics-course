"""The little world model of pushing (D3_part2_world_model_of_pushing.py), repeated and tested fairly (topic D3.8).

What is new:
  * six trainings with their own pushes and their own start values, 100 goals each (before: one training, 60 goals)
  * the robot that does not look stops when it BELIEVES that the block is at the goal (before: it always made 8 pushes)
  * the robot that does not look pushes where it BELIEVES the block to be (before 27 Dec 2026 the finger still knew the true place)
  * the prediction is tested on blocks that look the same but are ten times heavier: the movement stays right, the force does not

    python3 D3/D3_part2_pushing_repeated.py plan 0 1 2     trainings 0, 1, 2 (one process); 3 4 5 in a second one
    python3 D3/D3_part2_pushing_repeated.py unseen 0 1 2   only the two parts without looking (drift and blind), into the same files
    python3 D3/D3_part2_pushing_repeated.py force          the force test (five trainings)
    python3 D3/D3_part2_pushing_repeated.py hope           calculated against real result of one planned push (six trainings)
    python3 D3/D3_part2_pushing_repeated.py table          -> D3_part2_pushing_repeated.json
    python3 D3/D3_part2_pushing_repeated.py film           two examples for the pictures -> intermediate/push_pictures.pkl
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start
import D3_part2_world_model_of_pushing as W
from D3_part2_world_model_of_pushing import *

OUT = ROOT + '/D3/D3_part2_pushing_repeated.json'
PART = lambda k: f'{ROOT}/D3/intermediate/push_seed_{k}.json'
SIZES = (30, 100, 300, 1000, 4000)
NG = 100


def collect(r, n):
    A = sample(r, n)
    D = np.empty((n, 3))
    for i, a in enumerate(A):
        reset()
        s0 = state()
        push(a)
        D[i] = delta(s0, state())
    return A, D


def push_at(a, s, rec=None):
    """the push a, made for a block that is believed to be at s = (x, y, angle); the finger does not know where the block really is.
    If the block really stands where the finger would come down, the finger starts further back."""
    R = rot(s[2])
    v = np.array([math.cos(a[0]), math.sin(a[0])])
    n = np.array([-v[1], v[0]])
    back = 0.09
    while True:
        p0 = s[:2] + R @ (-v * back + n * a[1])
        d.mocap_pos[0] = [*p0, 0.03]
        mujoco.mj_forward(m, d)
        if not any(m.geom_bodyid[g] == 2 for c in range(d.ncon) for g in (d.contact[c].geom1, d.contact[c].geom2)):
            break
        back += 0.01
    v = R @ v
    N = int((back + a[2]) / 0.15 / 0.002)
    for i in range(N):
        d.mocap_pos[0] = [*(p0 + v * (back + a[2]) * (i / N)), 0.03]
        mujoco.mj_step(m, d)
        if rec is not None and i % 25 == 0:
            rec.append((state(), d.mocap_pos[0][:2].copy()))
    d.mocap_pos[0] = [1, 1, 0.03]
    for i in range(40):
        mujoco.mj_step(m, d)
    if rec is not None:
        rec.append((state(), np.array([1.0, 1.0])))


def unseen(sd):
    """ten pushes in a row without looking, and planning without looking: the finger goes to the calculated place of the block"""
    r = np.random.default_rng(1000 + sd)
    A, D = collect(r, 4300)
    PR = fit(A[:4000], D[:4000], seed=sd)
    J = json.load(open(PART(sd)))
    e = PR(A[4000:]) - D[4000:]
    assert abs(100 * np.median(np.hypot(e[:, 0], e[:, 1])) - J['one']['4000'][0]) < 1e-3, 'not the same network as before'
    r = np.random.default_rng(7000 + sd)
    E = np.zeros((100, 10, 2))
    for j in range(100):
        reset()
        s = state()
        for k in range(10):
            a = sample(r, 1)[0]
            push_at(a, s)
            s = step(s, PR(a))[0]
            q = state()
            E[j, k] = [100 * math.hypot(*(s[:2] - q[:2])), abs(math.degrees((s[2] - q[2] + np.pi) % (2 * np.pi) - np.pi))]
    J['dream'] = np.median(E, 0).tolist()
    rg = np.random.default_rng(5000)
    res = []
    for q, z in zip(rg.uniform(-np.pi, np.pi, NG), rg.uniform(-1.2, 1.2, NG)):
        g = np.array([0.12 * math.cos(q), 0.12 * math.sin(q), z])
        reset()
        im, k = state(), 0
        while k < 8 and not good(im, g):
            a, _ = plan(PR, im, g, r)
            push_at(a, im)
            im = step(im, PR(a))[0]
            k += 1
        res.append([int(good(state(), g)), k])
    res = np.array(res)
    J['plan']['blind'] = [float(res[:, 0].mean() * 100), float(res[:, 1].mean())]  # success; pushes, mean of all 100 goals
    print(sd, 'after 1, 5, 10 pushes', np.round(np.array(J['dream'])[[0, 4, 9]], 2).tolist(), 'blind', J['plan']['blind'], flush=True)
    json.dump(J, open(PART(sd), 'w'), indent=0)


def one_seed(sd):
    t0 = time.time()
    r = np.random.default_rng(1000 + sd)
    A, D = collect(r, 4300)
    J = {'one': {}, 'plan': {}}
    M = {n: fit(A[:n], D[:n], seed=sd) for n in SIZES}
    for n in SIZES:
        e = M[n](A[4000:]) - D[4000:]
        J['one'][n] = [float(100 * np.median(np.hypot(e[:, 0], e[:, 1]))), float(np.degrees(np.median(np.abs(e[:, 2]))))]
    PR = M[4000]
    E = np.zeros((100, 10, 2))
    for j in range(100):  # ten pushes in a row, never looking (replaced by unseen(): here the finger still knows the true place)
        reset()
        s = state()[None]
        for k in range(10):
            a = sample(r, 1)[0]
            s = step(s, PR(a))
            push(a)
            q = state()
            E[j, k] = [100 * math.hypot(*(s[0, :2] - q[:2])), abs(math.degrees((s[0, 2] - q[2] + np.pi) % (2 * np.pi) - np.pi))]
    J['dream'] = np.median(E, 0).tolist()
    print(sd, 'trained', J['one'], round(time.time() - t0), 's', flush=True)
    rg = np.random.default_rng(5000)  # the same goals for every training
    goals = [np.array([0.12 * math.cos(q), 0.12 * math.sin(q), z]) for q, z in zip(rg.uniform(-np.pi, np.pi, NG), rg.uniform(-1.2, 1.2, NG))]

    def runs(net, look, n):
        """at most 8 pushes; looking: the true block decides when to stop; not looking: the imagined one"""
        res = []
        for g in goals:
            reset()
            im = state()
            k = 0
            while k < 8 and not good(state() if look else im, g):
                s = state() if look else im
                a, _ = plan(net, s, g, r, n)
                im = step(s, net(a))[0]
                push(a)
                k += 1
            res.append([int(good(state(), g)), k])
        res = np.array(res)
        return [float(res[:, 0].mean() * 100), float(res[res[:, 0] == 1, 1].mean()) if res[:, 0].any() else None]

    for nm, a in [(f'look_{n}', (M[n], True, 600)) for n in (30, 100, 1000, 4000)] + [('blind', (PR, False, 600))] + [
        (f'futures_{n}', (PR, True, n)) for n in (1, 5, 20, 100)
    ]:
        J['plan'][nm] = runs(*a)
        print(sd, nm, J['plan'][nm], round(time.time() - t0), 's', flush=True)
        json.dump(J, open(PART(sd), 'w'), indent=0)


def force_push(a, heavy, rec=None):
    """the same push, slowly (6 cm/s) -> (movement of the block, force); heavy: the block has ten times the mass.
    force: median of the force between finger and block over the time in which they touch (above 1e-6 N), 0 if they never touch"""
    global m, d
    W.m, W.d = m, d = BLOCKS[heavy]  # reset() and state() of the first script use the same pair
    reset()
    fg = [i for i in range(m.ngeom) if m.geom_bodyid[i] == 2][0]
    v = np.array([math.cos(a[0]), math.sin(a[0])])
    n = np.array([-v[1], v[0]])
    p0 = -v * 0.09 + n * a[1]
    N = int((0.09 + a[2]) / 0.06 / 0.002)
    F = []
    buf = np.zeros(6)
    for i in range(N):
        d.mocap_pos[0] = [*(p0 + v * (0.09 + a[2]) * (i / N)), 0.03]
        mujoco.mj_step(m, d)
        f = np.zeros(3)
        for c in range(d.ncon):
            if fg in (d.contact[c].geom1, d.contact[c].geom2):
                mujoco.mj_contactForce(m, d, c, buf)
                f += d.contact[c].frame.reshape(3, 3).T @ buf[:3]
        q = np.linalg.norm(f)
        F.append(q)
        if rec is not None and i % 25 == 0:
            rec.append((state(), d.mocap_pos[0][:2].copy(), float(np.median(F[-25:]))))
    end = state()
    F = np.array(F)
    on = F > 1e-6
    return delta(np.zeros(3), end), float(np.median(F[on])) if on.any() else 0.0


heavy_model = mujoco.MjModel.from_xml_string(XML.replace('mass=".15"', 'mass="1.5"').replace('mass=".05"', 'mass=".5"'))
BLOCKS = {False: (m, d), True: (heavy_model, mujoco.MjData(heavy_model))}


def dm_all(L, Hv):
    return np.hypot(*(L - Hv)[:, :2].T) * 1000


def movement_and_force(A, Y, seed):
    """two separate networks from the same pushes, with other start values: one for the movement (3 numbers), one for the force"""
    a = fit(A, Y[:, :3], seed=seed)
    b = fit(A, np.column_stack([Y[:, 3] * SC[0], Y[:, 3] * SC[1], Y[:, 3] * SC[2]]), seed=seed + 100)  # the force, learned three times and averaged
    return a, lambda x: (b(x) / SC).mean(1)


if __name__ == '__main__':
    if sys.argv[1] == 'plan':
        [(one_seed(int(k)), unseen(int(k))) for k in sys.argv[2:]]
    if sys.argv[1] == 'unseen':
        [unseen(int(k)) for k in sys.argv[2:]]
    if sys.argv[1] == 'force':
        t0 = time.time()
        J = {}
        r = np.random.default_rng(77)
        meas = lambda A, h: (lambda q: np.column_stack([np.array([z[0] for z in q]), [z[1] for z in q]]))([force_push(a, h) for a in A])
        T = sample(r, 300)
        L, Hv = meas(T, False), meas(T, True)
        hit = (L[:, 3] > 0) & (np.hypot(L[:, 0], L[:, 1]) > 0.005)  # pushes that move the block by more than 5 mm
        J['pushes'] = int(hit.sum())
        J['same_place_mm'] = [float(np.median(np.hypot(*(L - Hv)[hit, :2].T)) * 1000), float(np.percentile(np.hypot(*(L - Hv)[hit, :2].T), 90) * 1000)]
        dm = np.hypot(*(L - Hv)[hit, :2].T) * 1000
        J['same_place_more'] = dict(max_mm=float(dm.max()), over_0_1mm=int((dm > 0.1).sum()), over_1mm=int((dm > 1).sum()))
        J['force_light'] = [float(np.median(L[hit, 3])), *map(float, np.percentile(L[hit, 3], [5, 95]))]
        J['force_heavy'] = [float(np.median(Hv[hit, 3])), *map(float, np.percentile(Hv[hit, 3], [5, 95]))]
        J['mass_kg'] = [float(BLOCKS[h][0].body_mass[1]) for h in (False, True)]
        print(J, round(time.time() - t0), 's', flush=True)
        J['runs'] = []
        for sd in range(5):
            r = np.random.default_rng(300 + sd)
            A = sample(r, 2000)
            a, b = movement_and_force(A, meas(A, False), sd)
            q = {}
            for nm, Y in (('light', L), ('heavy', Hv)):
                e = a(T)[hit] - Y[hit, :3]
                q[nm] = [float(np.median(np.hypot(e[:, 0], e[:, 1])) * 1000), float(np.degrees(np.median(np.abs(e[:, 2])))), float(np.median(b(T)[hit])), float(np.median(Y[hit, 3]))]
            J['runs'].append(q)
            print(sd, q, round(time.time() - t0), 's', flush=True)
        # one push for the pictures: of the test pushes that move the block by 3 cm or more, the one whose error is closest to the median of all
        e = np.hypot(*(a(T)[:, :2] - L[:, :2]).T)
        far = np.hypot(L[:, 0], L[:, 1])
        w = np.degrees(np.abs((a(T)[:, 2] - L[:, 2])))
        c = np.abs(e - np.median(e[hit])) + 0.001 * np.abs(w - np.median(w[hit])) + 0.002 * np.abs(np.log10(np.maximum(Hv[:, 3], 1e-6) / J['force_heavy'][0]))
        demo = T[int(np.where(hit & (far > 0.03) & (dm_all(L, Hv) < 0.01), c, 9).argmin())]
        film = {}
        for nm, h in (('light', False), ('heavy', True)):
            rec = []
            D, F = force_push(demo, h, rec)
            film[nm] = (rec, D, F)
        film['pred'] = (a(demo)[0], float(b(demo)[0]))
        pickle.dump(film, open(ROOT + '/D3/intermediate/push_force_film.pkl', 'wb'))
        J['demo'] = dict(light=[*map(float, film['light'][1]), film['light'][2]], heavy=[*map(float, film['heavy'][1]), film['heavy'][2]], predicted=[*map(float, film['pred'][0]), film['pred'][1]])
        print(J['demo'])
        json.dump(J, open(ROOT + '/D3/intermediate/push_force.json', 'w'), indent=0)
    if sys.argv[1] == 'hope':  # the planner looks for the best calculated result: how much better is it than the real one? (D3.G17)
        J = {}
        rg = np.random.default_rng(5000)
        goals = [np.array([0.12 * math.cos(q), 0.12 * math.sin(q), z]) for q, z in zip(rg.uniform(-np.pi, np.pi, NG), rg.uniform(-1.2, 1.2, NG))]
        for sd in range(6):
            r = np.random.default_rng(1000 + sd)
            A, D = collect(r, 4000)
            for size in (30, 4000):
                net = fit(A[:size], D[:size], seed=sd)
                for n in (1, 20, 600, 5000):
                    q = []
                    for g in goals:
                        reset()
                        push(sample(r, 1)[0])  # any place to start from
                        s0 = state()
                        a, c = plan(net, s0, g, r, n)
                        push(a)
                        q.append([c, float(cost(state()[None], g)[0])])
                    J.setdefault(f'{size}_{n}', []).append(np.mean(q, 0).tolist())
            print(sd, {k: np.round(v[-1], 2).tolist() for k, v in J.items()}, flush=True)
        json.dump({k: np.mean(v, 0).round(2).tolist() for k, v in J.items()}, open(ROOT + '/D3/intermediate/push_hope.json', 'w'), indent=0)
    if sys.argv[1] == 'film':  # two examples for the pictures: ten pushes without looking, and one goal with and without looking
        r = np.random.default_rng(1000)
        A, D = collect(r, 4000)
        PR = fit(A, D, seed=0)
        T = json.load(open(OUT))
        typical = [q['mean'] for q in T['dream_cm']]
        best = None
        for j in range(300):  # the chain whose error after 5 and 10 pushes is closest to the mean of the table
            reset()
            im, S = state(), []
            for k in range(10):
                a = sample(r, 1)[0]
                push_at(a, im)
                im = step(im, PR(a))[0]
                S.append((state(), im.copy()))
            e = [100 * math.hypot(*(u[:2] - v[:2])) for u, v in S]
            c = abs(e[0] - typical[0]) + abs(e[4] - typical[4]) + abs(e[9] - typical[9]) + 0.5 * max(0, 100 * np.ptp([u[0] for u, _ in S]) - 30)
            if best is None or c < best[0]:
                best = (c, S, e)
        print('chain', np.round(best[2], 2))
        pair = None
        for gi in range(200):
            g = np.array([0.12 * math.cos(gi * 0.7), 0.12 * math.sin(gi * 0.7), ((gi * 0.37) % 2.0) - 1.0])
            res = []
            for look in (True, False):
                reset()
                rr = np.random.default_rng(gi)
                im, S = state(), []
                rec = []
                while len(S) < 8 and not good(state() if look else im, g):
                    s = state() if look else im
                    a, _ = plan(PR, s, g, rr)
                    push_at(a, s, rec)
                    im = step(s, PR(a))[0]
                    S.append((state(), im.copy()))
                res.append((S, rec, good(state(), g), 100 * math.hypot(*(state()[:2] - g[:2])), abs(math.degrees((state()[2] - g[2] + np.pi) % (2 * np.pi) - np.pi))))
            if res[0][2] and not res[1][2] and len(res[0][0]) == 3 and len(res[1][0]) == 2 and 2 < res[1][3] < 4:
                pair = (g, res)
                break
        print('pair', None if pair is None else [(len(q[0]), q[2], round(q[3], 1), round(q[4])) for q in pair[1]])
        pickle.dump(dict(chain=best[1:], pair=pair), open(ROOT + '/D3/intermediate/push_pictures.pkl', 'wb'))
    if sys.argv[1] == 'table':
        L = [json.load(open(PART(k))) for k in range(6)]
        st = lambda v: dict(mean=round(float(np.mean(v)), 2), lo=round(float(np.min(v)), 2), hi=round(float(np.max(v)), 2))
        O = dict(goals=NG, trainings=6)
        O['one_mm'] = {n: st([10 * q['one'][str(n)][0] for q in L]) for n in SIZES}
        O['one_deg'] = {n: st([q['one'][str(n)][1] for q in L]) for n in SIZES}
        O['dream_cm'] = [st([q['dream'][k][0] for q in L]) for k in range(10)]
        O['dream_deg'] = [st([q['dream'][k][1] for q in L]) for k in range(10)]
        O['success'] = {k: st([q['plan'][k][0] for q in L]) for k in L[0]['plan']}
        O['pushes'] = {k: st([q['plan'][k][1] for q in L if q['plan'][k][1]] or [0]) for k in L[0]['plan']}
        O['force'] = json.load(open(ROOT + '/D3/intermediate/push_force.json'))
        O['hope'] = json.load(open(ROOT + '/D3/intermediate/push_hope.json'))
        json.dump(O, open(OUT, 'w'), indent=1)
        [print(k, v) for k, v in O.items()]
