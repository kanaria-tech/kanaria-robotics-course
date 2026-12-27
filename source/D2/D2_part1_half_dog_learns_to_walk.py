"""A planar half dog learns to walk by trying (random search with a linear policy). MuJoCo, our own small model.

    python3 D2/D2_part1_half_dog_learns_to_walk.py 1 2 3 4 5 6 7 8 9 10            ten training runs with these random seeds, 4 at a time
    python3 D2/D2_part1_half_dog_learns_to_walk.py noclock 1 2 3 4 5 6 7 8 9 10    the same without the clock as an input
    python3 D2/D2_part1_half_dog_learns_to_walk.py vary 1 2 3 4 5 6 7 8 9 10       the floor, the delay and the load change from test run to test run

Every run: 100 rounds, saved in intermediate/dog<seed>.pkl or dog_noclock<seed>.pkl. Summary: D2_part1_half_dog_results.json.
"Walks" = in all four tests of 4 s it stays on its feet (trunk above 25 cm, tilt below 20 degrees) and only the feet touch the floor."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import mujoco, numpy as np, time, sys, pickle

XML = '''<mujoco><option timestep=".004" iterations="6" ls_iterations="8" integrator="implicitfast"/><visual><global offwidth="1600" offheight="900"/></visual>
<default><geom type="capsule" friction=".9" density="600" condim="3" contype="1" conaffinity="2" solref=".01 1"/><joint damping="1.2" armature=".012" limited="true"/><motor ctrlrange="-1 1" ctrllimited="true"/></default>
<worldbody><geom name="floor" type="plane" size="60 3 .1" contype="2" conaffinity="1"/>
<body name="trunk" pos="0 0 .36"><joint name="x" type="slide" axis="1 0 0" damping="0" armature="0" limited="false"/><joint name="z" type="slide" axis="0 0 1" damping="0" armature="0" limited="false"/><joint name="p" type="hinge" axis="0 1 0" damping="0" armature="0" limited="false"/>
<geom name="trunk" type="box" size=".24 .06 .05" density="1300"/><geom name="head" type="box" size=".06 .05 .045" pos=".29 0 .05" density="500"/>
%s</body></worldbody><actuator>%s</actuator></mujoco>'''


def leg(n, x, y):
    return f'''<body name="{n}t" pos="{x} {y} 0"><joint name="{n}h" axis="0 1 0" range="-20 100"/><geom name="{n}t" fromto="0 0 0 0 0 -.2" size=".022"/>
<body name="{n}s" pos="0 0 -.2"><joint name="{n}k" axis="0 1 0" range="-150 -30"/><geom name="{n}s" fromto="0 0 0 0 0 -.19" size=".016"/><geom name="{n}f" type="sphere" size=".022" pos="0 0 -.2"/></body></body>'''


LEGS = [('fl', 0.2, 0.09), ('fr', 0.2, -0.09), ('bl', -0.2, 0.09), ('br', -0.2, -0.09)]


def model():
    return mujoco.MjModel.from_xml_string(
        XML % (''.join(leg(*l) for l in LEGS), ''.join(f'<motor joint="{n}{j}" gear="{g}"/>' for n, _, _ in LEGS for j, g in (('h', 24), ('k', 24))))
    )


M = model()
D = mujoco.MjData(M)
Q0 = np.array([0.75, -1.45] * 4)
CLOCK = [1.0]  # 0: the brain does not get the clock
WORLD = dict(friction=0.9, delay=0, mass=1.0)  # friction of the feet, decisions of 20 ms that a command comes too late, factor on the mass of the trunk
_M0 = (M.body_mass.copy(), M.body_inertia.copy())


def world(friction=0.9, delay=0, mass=1.0):
    """another floor, another delay, another load"""
    WORLD.update(friction=friction, delay=delay, mass=mass)
    M.geom_friction[:, 0] = friction
    M.body_mass[1] = _M0[0][1] * mass
    M.body_inertia[1] = _M0[1][1] * mass


FS = 5  # 50 Hz decisions


def reset(rng, D=D):
    mujoco.mj_resetData(M, D)
    D.qpos[1] = -0.36 + 0.31
    D.qpos[3:] = Q0 + rng.normal(0, 0.03, 8)
    mujoco.mj_forward(M, D)


OFF = [0, np.pi, np.pi, 0]


def obs(D, t):  # one row per leg: trunk, own joints, own clock
    b = [D.qpos[2], D.qvel[2] * 0.2, D.qvel[0] * 0.5, D.qvel[1] * 0.5]
    O = np.zeros((4, 11))
    for l in range(4):
        ph = 2 * np.pi * t * 0.02 * 2.0 + OFF[l]
        O[l] = b + [
            D.qpos[3 + 2 * l] - Q0[2 * l],
            D.qpos[4 + 2 * l] - Q0[2 * l + 1],
            D.qvel[3 + 2 * l] * 0.05,
            D.qvel[4 + 2 * l] * 0.05,
            np.sin(ph) * CLOCK[0],
            np.cos(ph) * CLOCK[0],
            1.0,
        ]
    return O


NA, NO = 4, 11  # front legs share two rows, back legs share two rows: 44 numbers


def act(W, O):
    return np.clip(np.concatenate([W[0:2] @ O[0], W[0:2] @ O[1], W[2:4] @ O[2], W[2:4] @ O[3]]), -1, 1) * 0.6


def roll(W, rng, T=200, push=None, log=None, V=1.0):
    reset(rng)
    R = 0
    last = np.zeros(8)
    x0 = D.qpos[0]
    Rs = np.zeros(6)
    late = [np.zeros(8)] * WORLD['delay']
    for t in range(T):
        a = act(W, obs(D, t))
        late.append(a)
        goal = Q0 + late.pop(0)
        for _ in range(FS):
            D.ctrl[:] = np.clip((14 * (goal - D.qpos[3:]) - 0.35 * D.qvel[3:]) / 24, -1, 1)
            mujoco.mj_step(M, D)
        if log is not None:
            log.append(D.qpos.copy())
        v = D.qvel[0]
        h = 0.36 + D.qpos[1]
        pit = abs(D.qpos[2])
        r = np.array([3 * min(v, V) / V, 0.3, -0.6 * pit, -0.02 * D.qvel[1] ** 2 * 5, -0.15 * np.sum((D.ctrl) ** 2) / 8 * 4, -0.08 * np.sum((a - last) ** 2)])
        last = a
        R += r.sum()
        Rs += r
        if h < 0.17 or pit > 1.0 or not np.isfinite(R):
            break
    return R, t + 1, D.qpos[0] - x0, Rs


FLOOR = mujoco.mj_name2id(M, mujoco.mjtObj.mjOBJ_GEOM, 'floor')
FEET = [mujoco.mj_name2id(M, mujoco.mjtObj.mjOBJ_GEOM, n + 'f') for n, _, _ in LEGS]


def look(W, seed):
    """one test of 4 s: seconds on its legs, distance, lowest trunk, largest tilt (degrees), share of moments in which something else than a foot touches the floor"""
    L = []
    r = roll(W, np.random.default_rng(seed), log=L)
    L = np.array(L)
    bad = 0
    E = mujoco.MjData(M)
    for q in L:
        E.qpos[:] = q
        mujoco.mj_forward(M, E)
        bad += any(FLOOR in g and not (g[0] in FEET or g[1] in FEET) for g in (E.contact[c].geom for c in range(E.ncon)))
    return r[1] * 0.02, r[2], float(0.36 + L[:, 1].min()), float(np.degrees(np.abs(L[:, 2]).max())), bad / len(L)


def train(job):
    seed, clock, IT = job[:3]
    vary = len(job) > 3  # every pair of runs gets another floor, delay and load
    CLOCK[0] = clock
    rng = np.random.default_rng(seed)
    W = np.zeros((NA, NO))
    N, B, nu, al = 12, 6, 0.08, 0.06
    hist = []
    snap = {0: W.copy()}
    steps = 0
    t0 = time.time()
    for it in range(IT):
        d = rng.normal(size=(N, NA, NO))
        res = []
        for k in range(N):
            sd = int(rng.integers(1e9))
            if vary:
                world(rng.uniform(0.3, 1.25), int(rng.integers(0, 3)), rng.uniform(0.8, 1.6))
            a = roll(W + nu * d[k], np.random.default_rng(sd))
            b = roll(W - nu * d[k], np.random.default_rng(sd))
            res.append((a[0], b[0]))
            steps += a[1] + b[1]
        res = np.array(res)
        top = np.argsort(-res.max(1))[:B]
        sg = res[top].std() + 1e-6
        W = W + al / (B * sg) * np.tensordot(res[top, 0] - res[top, 1], d[top], 1)
        world()
        if it % 5 == 4 or it == 0:
            e = [roll(W, np.random.default_rng(900 + i)) for i in range(4)]
            hist.append((it + 1, steps * 0.02, float(np.mean([q[0] for q in e])), float(np.mean([q[1] for q in e])) * 0.02, float(np.mean([q[2] for q in e]))))
            snap[it + 1] = W.copy()
    pickle.dump((snap, hist), open(f'D2/intermediate/dog{"_vary" if vary else "" if clock else "_noclock"}{seed}.pkl', 'wb'))
    T = [look(W, 900 + i) for i in range(4)]
    walks = all(t[0] > 3.99 and t[2] > 0.25 and t[3] < 20 and t[4] == 0 for t in T)
    first = next((h[1] / 60 for h in hist if h[4] / 4 > 0.5), None)  # minutes of practice until 0.5 m/s on average
    r = dict(seed=seed, clock=clock, minutes=[round(h[1] / 60, 2) for h in hist], speed=[round(h[4] / 4, 3) for h in hist], stands=[round(h[3], 2) for h in hist],
             end_speed=float(np.mean([t[1] for t in T])) / 4, walks=bool(walks), tests=np.round(T, 3).tolist(), first=first, wall=round(time.time() - t0))
    print('clock' if clock else 'no clock', 'seed', seed, 'practice %.0f min' % r['minutes'][-1], 'speed %.2f m/s' % r['end_speed'], 'walks' if walks else 'DOES NOT WALK', '0.5 m/s after', first and round(first), 'min |', np.round(T, 2).tolist()[0], r['wall'], 's', flush=True)
    return r


if __name__ == '__main__':
    import json
    from multiprocessing import Pool

    clock = 0.0 if 'noclock' in sys.argv else 1.0
    seeds = [int(a) for a in sys.argv[1:] if a.isdigit()]
    with Pool(4) as p:
        R = p.map(train, [(s, clock, 100) + (('vary',) if 'vary' in sys.argv else ()) for s in seeds], chunksize=1)
    F = 'D2/D2_part1_half_dog_results.json'
    o = json.load(open(F)) if os.path.exists(F) else {}
    o['vary' if 'vary' in sys.argv else 'clock' if clock else 'noclock'] = R
    json.dump(o, open(F, 'w'))
    f = [r['first'] for r in R if r['first']]
    print('walk:', sum(r['walks'] for r in R), 'of', len(R), '| speed', round(min(r['end_speed'] for r in R), 2), 'to', round(max(r['end_speed'] for r in R), 2), '| 0.5 m/s after', f and (round(min(f)), round(float(np.median(f))), round(max(f))), 'min')
