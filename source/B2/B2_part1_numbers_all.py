"""Every number of deck B2_1 that is calculated: main part and Go deeper -> B2_part1_numbers_all.json
Run all of it, or single parts (time needs plan, factory needs plan):
python3 B2/B2_part1_numbers_all.py plan time line torque collide goals repeat errors layout delta chain factory"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

w_ = sys.argv[1:]
sys.argv = [sys.argv[0], '-']
from B2_part1_motion_planning import *

do = do_(w_)
OUT = ROOT + '/B2/B2_part1_numbers_all.json'
N = json.load(open(OUT)) if os.path.exists(OUT) else {}
VM, AM = np.radians(180), np.radians(450)  # speed: data sheet of the UR5e; acceleration: our assumption


def say(k, v):
    N[k] = v
    print(f'{k:26s}', v if not isinstance(v, (list, dict)) or len(str(v)) < 300 else str(v)[:300] + ' ...')


# ---------------------------------------------------------------- UR5e in closed form (table of A2.G4), hand = flange
DH = dict(d1=0.1625, a2=-0.425, a3=-0.3922, d4=0.1333, d5=0.0997, d6=0.0996)


def dh(q, a, d, al):
    c, s, ca, sa = c_(q), s_(q), c_(al), s_(al)
    return np.array([[c, -s * ca, s * sa, a * c], [s, c * ca, -c * sa, a * s], [0, sa, ca, d], [0, 0, 0, 1]])


def fk_dh(q):
    T = np.eye(4)
    for t, (a, d, al) in zip(
        q, ((0, DH['d1'], pi / 2), (DH['a2'], 0, 0), (DH['a3'], 0, 0), (0, DH['d4'], pi / 2), (0, DH['d5'], -pi / 2), (0, DH['d6'], 0))
    ):
        T = T @ dh(t, a, d, al)
    return T


def ik_dh(T):
    """all answers, up to eight"""
    out = []
    P, R = T[:3, 3], T[:3, :3]
    p5 = P - DH['d6'] * R[:, 2]
    r = math.hypot(p5[0], p5[1])
    if r < DH['d4']:
        return out
    for s1 in (1, -1):
        q1 = math.atan2(p5[1], p5[0]) + s1 * math.acos(DH['d4'] / r) + pi / 2
        k = (P[0] * s_(q1) - P[1] * c_(q1) - DH['d4']) / DH['d6']
        if abs(k) > 1:
            continue
        for s5 in (1, -1):
            q5 = s5 * math.acos(k)
            if abs(s_(q5)) < 1e-6:
                continue
            q6 = math.atan2((-R[0, 1] * s_(q1) + R[1, 1] * c_(q1)) / s_(q5), (R[0, 0] * s_(q1) - R[1, 0] * c_(q1)) / s_(q5))
            T14 = np.linalg.inv(dh(q1, 0, DH['d1'], pi / 2)) @ T @ np.linalg.inv(dh(q5, 0, DH['d5'], -pi / 2) @ dh(q6, 0, DH['d6'], 0))
            p = T14 @ np.array([0, -DH['d4'], 0, 1.0])
            D = (p[0] ** 2 + p[1] ** 2 - DH['a2'] ** 2 - DH['a3'] ** 2) / (2 * DH['a2'] * DH['a3'])
            if abs(D) > 1:
                continue
            for s3 in (1, -1):
                q3 = s3 * math.acos(D)
                q2 = math.atan2(p[1], p[0]) - math.atan2(DH['a3'] * s_(q3), DH['a2'] + DH['a3'] * c_(q3))
                T34 = np.linalg.inv(dh(q2, DH['a2'], 0, 0) @ dh(q3, DH['a3'], 0, 0)) @ T14
                q4 = math.atan2(T34[1, 0], T34[0, 0])
                q = np.array([q1, q2, q3, q4, q5, q6])
                out.append((q + pi) % (2 * pi) - pi)
    return out


def tool_dh(tool):
    T = np.eye(4)
    T[2, 3] = tool
    return T


# frame of the base in the table of A2.G4, seen from the base of the MuJoCo model
_q = np.array([0.3, -1.1, 1.2, -0.7, 0.9, 0.4])
_p, _R = A0.A.fk(_q)
_M = np.eye(4)
_M[:3, :3], _M[:3, 3] = _R, _p - _R[:, 2] * A0.A.t
BASE = _M @ np.linalg.inv(fk_dh(_q))
_e = max(np.abs(BASE[:3, 3]).max(), 0)
_r = np.random.default_rng(1)
_err = []
for _ in range(200):
    q = _r.uniform(-3, 3, 6)
    p, R = A0.A.fk(q)
    T = BASE @ fk_dh(q)
    _err.append(max(np.abs(T[:3, 3] + T[:3, 2] * A0.A.t - p).max(), np.abs(T[:3, :3] - R).max()))
    S_ = ik_dh(fk_dh(q))
    assert S_ and all(np.abs(fk_dh(s) - fk_dh(q)).max() < 1e-6 for s in S_), 'inverse kinematics is wrong'
print('model against table: largest difference', max(_err), 'base', BASE.round(3).tolist())


def ik_all(p, R, tool):
    """all joint angles of the UR5e that bring the finger tips to p with the orientation R (base of the model)"""
    T = np.eye(4)
    T[:3, :3], T[:3, 3] = R, np.array(p) - R[:, 2] * tool
    return ik_dh(np.linalg.inv(BASE) @ T)


# ---------------------------------------------------------------- times (the method is in B2_part1_time_along_a_path.py)
from B2_part1_time_along_a_path import fastest as along, rest_to_rest as trapezoid, rounded

rest_to_rest = lambda D: trapezoid(D, VM, AM)
fastest = lambda Q: along(Q, VM, AM)


def fill(p, st=0.02):
    return dens(p, st)


# ---------------------------------------------------------------- plan: 100 runs with 1 cm of padding, then shorten, round, time
RUNS = ROOT + '/B2/intermediate/runs100.pkl'
OBSTACLES = ('upright board', 'shelf board', 'floor')  # the names in World


def stops(P):
    return sum(rest_to_rest(np.abs(b - a).max()) for a, b in zip(P, P[1:]))


def finish(W, p, r):
    """cut the corners, round them, and return: the short path, the pieces between two stops, and all of it as one list of positions"""
    s = short(W, p, r, 150)
    pieces = rounded(s, lambda K: not any(W.hit(q) for q in K))
    return s, pieces, [q for k in pieces for q in k]


def nearest(W, P):
    """the smallest distance between arm and scene over all positions of P: (metres, board or floor, part of the arm). W: a World with more padding than the distance"""
    best = (9.0, None, None)
    for q in P:
        W.hit(q)
        for c in range(W.d.ncon):
            a, b = sorted(W.d.contact.geom[c], key=lambda i: W.m.geom_bodyid[i])
            n = W.m.geom(a).name
            if n in OBSTACLES and W.m.geom_bodyid[b] > 2:
                best = min(best, (float(W.d.contact.dist[c]), n, 'gripper' if W.m.geom(b).name == 'tool' else W.m.body(W.m.geom_bodyid[b]).name), key=lambda x: x[0])
    return best


def drawn_arm():
    """the arm as it is drawn: open gripper Robotiq 2F-85 with the collision shapes of its maker's model, wall and shelf board without padding"""
    sp = ursp(True)
    scenery(sp.worldbody)
    m = sp.compile()
    d = mujoco.MjData(m)

    def touches(P):
        for q in P:
            d.qpos[:6] = q
            mujoco.mj_kinematics(m, d)
            mujoco.mj_comPos(m, d)
            mujoco.mj_collision(m, d)
            for a, b in d.contact.geom[: d.ncon]:
                A, B = sorted((m.geom_bodyid[a], m.geom_bodyid[b]))
                if A == 0 and B > 2:
                    return True
        return False

    return touches


if do('plan'):
    W = World(0.01)
    FAR = World(0.03)  # only for measuring distances
    DR = drawn_arm()
    fastest([q0, (q0 + q1) / 2, q1])  # the first call compiles the program
    R100 = []
    for sd in range(100):
        r = np.random.default_rng(sd)
        W.n = 0
        t0 = time.perf_counter()
        p, k = rrtc(W, q0, q1, r)
        ms, n = (time.perf_counter() - t0) * 1000, W.n
        s, pieces, R_ = finish(W, p, r)
        n2 = W.n - n
        ms_all = (time.perf_counter() - t0) * 1000
        t0 = time.perf_counter()
        T = [fastest(fill(x, 0.01))[0][-1] for x in pieces]
        ms_time = (time.perf_counter() - t0) * 1000
        t0 = time.perf_counter()
        near = nearest(FAR, fill(R_, 0.002))
        ms_test = (time.perf_counter() - t0) * 1000
        R100.append(dict(p=p, s=s, r=R_, pieces=pieces, k=k, n=n, n2=n2, ms=ms, ms_all=ms_all, ms_time=ms_time, ms_test=ms_test, slow=along.slow, lp=length(p), ls=length(s), t=(stops(p), stops(s), float(sum(T))), near=near, drawn=DR(fill(R_, 0.002))))
    pickle.dump(R100, open(RUNS, 'wb'))
    f3 = lambda k, d=2: [round(float(f([x[k] for x in R100])), d) for f in (np.median, min, max)]
    say('runs', len(R100))
    say('length_raw', f3('lp'))
    say('length_short', f3('ls'))
    say('length_direct', round(length([q0, q1]), 2))
    say('direct_time', round(rest_to_rest(np.abs(q1 - q0).max()), 2))
    say('direct_biggest_deg', round(float(np.degrees(np.abs(q1 - q0).max())), 1))
    say('checks', f3('n', 0))
    say('checks_shorten', f3('n2', 0))
    say('ms_here', f3('ms', 1))
    say('ms_with_shortening_and_rounding', f3('ms_all', 1))
    say('ms_to_add_the_times_compiled', f3('ms_time', 1))
    say('ms_to_test_the_finished_path', f3('ms_test', 1))
    say('slowed_down_by', f3('slow', 4))
    say('growth_steps', f3('k', 0))
    say('corners', [float(np.median([len(x[k]) - 2 for x in R100])) for k in ('p', 's')])
    say('runs_with_a_stop_at_a_corner', sum(len(x['pieces']) > 1 for x in R100))
    TT = np.array([x['t'] for x in R100])
    say('seconds_raw_short_rounded', np.median(TT, axis=0).round(2).tolist())
    say('seconds_final_min_max', [round(float(TT[:, 2].min()), 2), round(float(TT[:, 2].max()), 2)])
    say('final_seconds_of_all_runs', TT[:, 2].round(3).tolist())
    say('lengths_of_all_runs', [round(x['ls'], 3) for x in R100])
    say('finished_paths_that_touch', sum(x['near'][0] < 0 for x in R100))
    say('finished_paths_nearer_than_the_padding', sum(x['near'][0] < 0.01 - 1e-6 for x in R100))
    say('smallest_distance_mm', round(1000 * min(x['near'][0] for x in R100), 1))
    say('finished_paths_where_the_drawn_gripper_touches', sum(x['drawn'] for x in R100))
    say('best_run', int(np.argmin(TT[:, 2])))
    k = int(np.argsort(TT[:, 2])[50])
    say('median_run', k)
    say('median_run_seconds', [round(float(x), 2) for x in TT[k]])
    o = []
    for pad in (0, 0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.05):
        W = World(pad)
        L, D, raw, cut, drawn = [], [], 0, 0, 0
        goal = bool(W.hit(q1))  # a planner refuses a goal that is not free
        for sd in range(0 if goal else 100):
            r = np.random.default_rng(sd)
            p, _ = rrtc(W, q0, q1, r)
            if p is not None:
                s, pieces, R_ = finish(W, p, r)
                L.append(float(sum(fastest(fill(x, 0.01))[0][-1] for x in pieces)))
                raw += nearest(FAR, fill(p, 0.002))[0] < 0
                cut += nearest(FAR, fill(s, 0.002))[0] < 0
                D.append(nearest(FAR, fill(R_, 0.002)))
                drawn += D[-1][0] < 0 and DR(fill(R_, 0.002))
        T = [x for x in D if x[0] < 0]
        count = lambda k: {n: sum(x[k] == n for x in T) for n in sorted({x[k] for x in T})}
        o.append(dict(cm=pad * 100, goal_free=not goal, found=len(L), seconds=round(float(np.median(L)), 2) if L else None, touch_as_found=raw, touch_after_cutting=cut, touch=len(T), touch_drawn_gripper=drawn, touched_board=count(1), touching_part=count(2), smallest_distance_mm=round(1000 * min(x[0] for x in D), 1) if D else None, nearer_than_padding=sum(x[0] < pad - 1e-6 for x in D)))
        print('  ', o[-1], flush=True)
    say('padding', o)
    # which board is near at the goal? every part of the arm, every board
    m, d = A0.m, A0.d
    d.qpos[A0.A.qa] = q1
    mujoco.mj_forward(m, d)
    D = {n: min((round(100 * mujoco.mj_geomDistance(m, d, m.geom(n).id, i, 1.0, None), 2), m.body(m.geom_bodyid[i]).name) for i in range(m.ngeom) if m.geom_contype[i] and m.geom_bodyid[i] > 2) for n in OBSTACLES[:2]}
    say('cm_to_the_boards_at_the_goal', {k: list(v) for k, v in D.items()})

# ---------------------------------------------------------------- time: speeds of one typical run
if do('time'):
    x = pickle.load(open(RUNS, 'rb'))[N['median_run']]
    P_ = [fastest(fill(k, 0.01)) for k in x['pieces']]
    ends = np.r_[0, np.cumsum([k[0][-1] for k in P_])]
    t, X, qd, qdd = (np.concatenate([k[i] + (ends[j] if i == 0 else 0) for j, k in enumerate(P_)]) for i in range(4))
    use = np.maximum(np.abs(qd) / VM, np.abs(qdd) / AM)
    dt = np.r_[np.diff(t), 0]
    say('time_run', dict(seconds=round(float(t[-1]), 2), length=round(x['ls'], 2), peak=round(float(np.degrees(np.abs(qd)).max())), share_at_limit=round(float(dt[use.max(1) > 0.95].sum() / t[-1]), 3)))
    T = np.arange(0, t[-1] + 1e-9, 0.02)
    say('best_speed', dict(t=T.round(3).tolist(), q=[np.degrees(np.interp(T, t, qd[:, j])).round(1).tolist() for j in range(6)]))
    b = use.argmax(1)
    seg = []
    for tt, j in zip(t, b):
        if not seg or seg[-1][0] != int(j):
            seg.append([int(j), float(tt), float(tt)])
        seg[-1][2] = float(tt)
    say('limiting_joint', [[a + 1, round(x_, 2), round(y, 2)] for a, x_, y in seg if y - x_ > 0.04])

# ---------------------------------------------------------------- line: straight move against joint move, close to the base
if do('line'):
    A = A0.A
    res = {}
    for X0 in (0.15, 0.20, 0.30, 0.45):
        a, b = np.array([X0, -0.50, 0.30]), np.array([X0, 0.50, 0.30])
        best = None
        r = np.random.default_rng(0)
        for _ in range(60):
            g0 = np.radians([r.uniform(60, 260), r.uniform(-140, -60), r.uniform(60, 140), r.uniform(-150, -60), -90, 0])
            q = A.ik(g0, a, DOWN)
            if q is None:
                continue
            Q = [q]
            for k in range(1, 201):
                q = A.ik(Q[-1], a + (b - a) * k / 200, DOWN)
                if q is None or np.abs(q - Q[-1]).max() > 0.5:
                    break
                Q.append(q)
            if len(Q) == 201 and (best is None or length(Q) < length(best)):
                best = Q
        Q = np.array(best)
        D = Q[-1] - Q[0]
        T = 5.0
        t = np.linspace(0, T, 401)
        u = quintic(t / T)
        L = np.array([[np.interp(x, np.linspace(0, 1, 201), Q[:, j]) for j in range(6)] for x in u])
        P = Q[0] + D * u[:, None]
        dl, dp = (np.degrees(np.gradient(Z, t, axis=0)) for Z in (L, P))
        H_ = np.array([A.fk(q)[0] for q in P])
        tl, tp = fastest(Q)[0][-1], rest_to_rest(np.abs(D).max())
        res[X0] = dict(
            line=round(float(np.abs(dl).max())), joint=round(float(np.abs(dp).max())), beside_cm=round(100 * float(np.abs(H_[:, 0] - X0).max())),
            z_cm=round(100 * float(np.abs(H_[:, 2] - 0.3).max())), fastest_line=round(tl, 2), fastest_joint=round(tp, 2))
        print(X0, res[X0])
        if X0 == 0.20:
            k = np.arange(0, 401, 5)
            res['chart'] = dict(t=t[k].round(3).tolist(), line=np.abs(dl).max(1)[k].round(1).tolist(), joint=np.abs(dp).max(1)[k].round(1).tolist())
            pickle.dump(dict(L=L, P=P, T=T), open(ROOT + '/B2/intermediate/line_or_joint.pkl', 'wb'))
    say('line_or_joint', {str(k): v for k, v in res.items()})
    say('line_wrist_offset_cm', round(100 * DH['d4'], 1))

# ---------------------------------------------------------------- torque at the joints
if do('torque'):
    TL = np.array([150, 150, 150, 28, 28, 28.0])  # table of Universal Robots for UR5e
    sp_ = ursp(False)
    w3 = [b for b in sp_.bodies if b.name == 'wrist_3_link'][0]
    lb = w3.add_body(name='load', pos=(0, 0.16, 0))
    e = g(lb, BX, [0.043, 0.043, 0.043], (0, 0, 0))
    B = Arm(ursp(False), 0.06)  # tool point = centre of the load, 6 cm below the flange
    cur, posts = {}, None
    for M in (0, 2.5, 5):
        e.mass = max(M, 1e-4)
        m = sp_.compile()
        d = mujoco.MjData(m)
        q = np.radians([180, -120, 140, -110, -90, 0])
        o = []
        for r_ in np.arange(0.30, 0.801, 0.02):
            q2 = B.ik(q, np.array([r_, -0.133, 0.30]), DOWN)
            if q2 is None:
                break
            q = q2
            d.qpos[:6] = q
            mujoco.mj_forward(m, d)
            o.append((round(float(r_), 2), round(float(d.qfrc_bias[1]), 1)))
        side = np.sign(o[-1][1])  # positive: the stretched arm pulls down in front. Close to the base the empty arm pulls a little to the back
        cur[str(M)] = [(r_, float(round(side * v_, 1)) + 0.0) for r_, v_ in o]
        static = d.qfrc_bias[:6].copy()
        res = np.zeros(m.nv)
        e2 = np.zeros(m.nv)
        e2[1] = np.sign(static[1]) * AM  # the shoulder starts to lift the stretched arm with 450 deg/s2
        mujoco.mj_mulM(m, d, res, e2)
        say(f'torque_all_joints_{M}kg', dict(r=o[-1][0], static=np.abs(static).round(1).tolist(), starting=np.abs(static + res[:6]).round(1).tolist()))
    say('torque_shoulder', cur)
    a5, a0 = dict(cur['5']), dict(cur['0'])
    for r_ in (0.30, 0.5, 0.78):
        print('  at', r_, 'arm', a0.get(r_), 'with 5 kg', a5.get(r_), 'load alone m g r', round(5 * 9.81 * r_, 1))
    say('mass_model_arm', round(float(sum(B.m.body_mass[1:])), 1))
    say('payload_by_weight', {k: round(a / b, 3) for k, (a, b) in dict(UR5e=(5, 20.7), Franka=(3, 18.3), SCARA=(6, 30), KUKA=(210, 1111)).items()})
    # the same 5 kg as a cube of steel and as a long box: inertia about the last joint axis and lever
    say('box_40cm_lever_Nm', round(5 * 9.81 * 0.40, 1))
    say('cube_5kg_steel_edge_cm', round((5 / 7850) ** (1 / 3) * 100, 1))
    say('bar_5kg_1m_inertia', round(5 * 1.0**2 / 12, 3))
    say('cube_5kg_inertia', round(5 * ((5 / 7850) ** (1 / 3)) ** 2 / 6, 4))

# ---------------------------------------------------------------- collision checking: pairs, boxes, step size
if do('collide'):
    m, d = A0.m, A0.d
    G_ = [i for i in range(m.ngeom) if m.geom_contype[i]]
    say('shapes', [len(G_), sum(m.geom_bodyid[i] == 0 for i in G_), sum(m.geom_bodyid[i] > 0 for i in G_)])
    n = len(G_)
    pairs = [(a, b) for k, a in enumerate(G_) for b in G_[k + 1 :]]
    par = m.body_parentid

    def needed(a, b):
        A, B = m.geom_bodyid[a], m.geom_bodyid[b]
        if A == B or (par[A] == B and A > 0) or (par[B] == A and B > 0):
            return False  # same part, or neighbours
        return not (min(A, B) == 0 and max(A, B) <= 2)

    P = [p for p in pairs if needed(*p)]
    say('pairs_all_and_needed', [len(pairs), len(P)])
    r = np.random.default_rng(0)
    # every tested pose is a pose from the search trees: take the 100 raw paths' neighbourhood = random poses between limits
    left, touch, T1 = [], 0, 3000
    for _ in range(T1):
        q = r.uniform(np.radians([-180, -180, -150, -180, -180, -180]), np.radians([180, 0, 150, 180, 180, 180]))
        d.qpos[A0.A.qa] = q
        mujoco.mj_kinematics(m, d)
        mujoco.mj_comPos(m, d)
        lo, hi = [], []
        bx = {}
        for i in G_:
            c, h_ = m.geom_aabb[i][:3], m.geom_aabb[i][3:]
            R = d.geom_xmat[i].reshape(3, 3)
            cc, hh = d.geom_xpos[i] + R @ c, np.abs(R) @ h_
            bx[i] = (cc - hh, cc + hh)
        k = sum(1 for a, b in P if (bx[a][0] <= bx[b][1]).all() and (bx[b][0] <= bx[a][1]).all())
        left.append(k)
        touch += A0.hit(q)
    say('pairs_left_after_boxes', [round(float(np.mean(left)), 1), int(np.median(left)), int(max(left))])
    say('random_poses_that_touch', round(touch / T1, 3))
    # the largest distance of any point of the arm from the axis of each joint, over all positions. The farthest points are corners of the box around the gripper
    from scipy.optimize import minimize

    tool = m.geom('tool').id
    corners = np.array([[a, b, c] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]) * m.geom_size[tool]

    def lever(j, r=np.random.default_rng(0)):
        def f(q):
            A0.A.fk(q)
            mujoco.mj_forward(m, d)
            i = m.dof_jntid[A0.A.va[j]]
            P = d.geom_xpos[tool] + corners @ d.geom_xmat[tool].reshape(3, 3).T
            return -float(np.linalg.norm(np.cross(d.xaxis[i], P - d.xanchor[i]), axis=1).max())

        return max(-minimize(f, r.uniform(-3, 3, 6), method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-6, fatol=1e-9)).fun for _ in range(25))

    say('largest_lever_m', [round(float(lever(j)), 3) for j in range(6)])
    say('mm_per_step_of_0.05rad_one_joint', round(50 * N['largest_lever_m'][0], 1))
    # how far does the hand move in one step? one joint, or all six joints at once (starts at the wall)
    far = [max(np.linalg.norm(A0.A.fk(q + 0.05 * np.array(s_))[0] - A0.A.fk(q)[0]) for s_ in __import__('itertools').product((-1, 1), repeat=6)) for q in (q0, q1)]
    say('mm_per_step_all_joints_start_goal', [round(1000 * float(x), 1) for x in far])
    # smallest thing in our scene: wall board 28 mm; forearm capsule
    say('shapes_of_the_arm', {n: sum(m.geom_type[i] == k for i in G_ if m.geom_bodyid[i] > 0) for n, k in (('capsules', CP), ('cylinders', CY), ('boxes', BX))})
    R_ = {m.body(m.geom_bodyid[i]).name + str(i): round(float(m.geom_size[i][0] * 2000)) for i in G_ if m.geom_bodyid[i] > 0 and m.geom_type[i] == CP}
    say('capsule_diameters_mm', R_)
    # how often does a coarse test miss a contact? straight joint moves between random free poses
    miss = {}
    r = np.random.default_rng(5)
    E = []
    while len(E) < 3000:
        a = q0 + (q1 - q0) * r.random() + r.normal(size=6) * 0.5
        b = a + r.normal(size=6) * 0.5
        if not A0.hit(a) and not A0.hit(b):
            E.append((a, b))
    tru = [not A0.edge(a, b, 0.004) for a, b in E]
    for st in (0.4, 0.2, 0.1, 0.05, 0.02):
        got = [not A0.edge(a, b, st) for a, b in E]
        miss[str(st)] = [round(float(np.degrees(st)), 1), sum(t and not g__ for t, g__ in zip(tru, got)), sum(tru)]
    say('missed_contacts', miss)
    say('edges_tested', len(E))

# ---------------------------------------------------------------- the goal has eight answers
if do('goals'):
    say('answers_start', len(ik_all(S, DOWN, 0.18)))
    GG = []
    FAR = World(0.03)
    for q in ik_all(Gl, DOWN, 0.18):
        # the table of A2.G4 and the model of the planner differ by up to 2 mm (0.4 mm in one link). So the answer is made exact in the model of the planner
        q = A0.A.ik(q, Gl, DOWN)
        assert np.linalg.norm(A0.A.fk(q)[0] - Gl) < 1e-6
        # nearest whole turns to the start, inside the limits
        c = np.array([min((v + 2 * pi * k for k in (-2, -1, 0, 1, 2) if lo - 1e-9 <= v + 2 * pi * k <= hi + 1e-9), key=lambda z: abs(z - z0)) for v, lo, hi, z0 in zip(q, A0.lo, A0.hi, q0)])
        ok = not A0.hit(c)
        L, f, bad = [], 0, 0
        for sd in range(20 if ok else 0):
            r = np.random.default_rng(sd)
            p, k = rrtc(A0, q0, c, r, it=2500)
            if p is not None:
                f += 1
                s = short(A0, p, r, 150)
                if nearest(FAR, fill(s, 0.002))[0] < 0:  # the finished path is tested once more in fine steps. One that touches does not count
                    bad += 1
                else:
                    L.append(length(s))
        direct = [q0 + (c - q0) * k / 2000 for k in range(2001)]
        GG.append(dict(q=np.degrees(c).round(1).tolist(), base_turns=round(float(np.degrees(c[0] - q0[0])), 1), free=ok, direct=round(length([q0, c]), 2), direct_free=bool(ok and nearest(FAR, direct)[0] >= 0), found=f, touch=bad, median=round(float(np.median(L)), 2) if L else None, best=round(min(L), 2) if L else None))
        print(GG[-1], flush=True)
    say('goal_answers', GG)

# ---------------------------------------------------------------- repeatability and accuracy, tool point
if do('repeat'):
    r = np.random.default_rng(4)
    p0, _ = A0.A.fk(q0)
    zero = np.radians(r.normal(0, 0.02, 6))  # wrong zero of every joint, always the same
    noise = np.radians(0.0007)
    P = np.array([A0.A.fk(q0 + zero + r.normal(0, noise, 6))[0] for _ in range(30)]) * 1000
    c = P.mean(0)
    l = np.linalg.norm(P - c, axis=1)
    AP, RP = np.linalg.norm(c - p0 * 1000), l.mean() + 3 * l.std(ddof=1)
    say('iso_simulated', dict(accuracy_mm=round(float(AP), 2), repeatability_mm=round(float(RP), 3), mean_l=round(float(l.mean()), 4), s_l=round(float(l.std(ddof=1)), 4), ratio=round(float(AP / RP), 1)))
    pickle.dump(dict(P=P - p0 * 1000), open(ROOT + '/B2/intermediate/repeat30.pkl', 'wb'))
    say('zero_errors_deg', np.degrees(zero).round(3).tolist())
    # tool point by touching one fixed tip: R_i t + p_i = tip, unknown t and tip
    o = []
    t_true, tip = np.array([0.0, 0.0, 0.145]), np.array([0.5, 0.1, 0.2])
    for ang in (15, 45):
        for n in (3, 4, 8):
            E_ = []
            for _ in range(2000):
                ax = r.normal(size=(n, 3))
                ax[:, 2] *= 0.3
                ax /= np.linalg.norm(ax, axis=1)[:, None]
                Rs = [Rot.from_rotvec(a * math.radians(ang)).as_matrix() @ DOWN for a in ax]
                A_ = np.vstack([np.hstack([R, -np.eye(3)]) for R in Rs])
                b_ = np.concatenate([-(tip - R @ t_true + r.normal(0, 0.0002, 3)) for R in Rs])
                x = np.linalg.lstsq(A_, b_, rcond=None)[0]
                E_.append(1000 * np.linalg.norm(x[:3] - t_true))
            o.append([ang, n, round(float(np.median(E_)), 2), round(float(np.mean(E_)), 2), round(float(np.percentile(E_, 95)), 2)])
    say('tool_point_error_mm_median_mean_95', o)

# ---------------------------------------------------------------- errors, tolerance, chains, retries
if do('errors'):
    say('rss', [round(math.sqrt(a * a + b * b + c * c), 2) for a, b, c in ((3, 2, 0.5), (1.5, 2, 0.5), (3, 1, 0.5), (3, 2, 0.25))])
    P2 = lambda t, s: 100 * (1 - math.exp(-t * t / (2 * s * s)))
    say('inside_circle', {f'{t}mm': {s: round(P2(t, s), 1) for s in (1, 2, 3, 3.6, 5, 10, 12)} for t in (20, 8, 1)})
    r = np.random.default_rng(0)
    X_ = r.normal(0, 5, (400000, 2))
    say('inside_circle_simulated_8_5', round(100 * float((np.hypot(*X_.T) < 8).mean()), 1))
    from math import erf

    say('inside_strip_20mm', {s: round(100 * erf(20 / s / math.sqrt(2)), 1) for s in (3.6, 5, 10)})
    say('six_of_six_at_s5', round((P2(8, 5) / 100) ** 6, 3))
    say('tilt_1deg_at_31cm_mm', round(310 * math.tan(math.radians(1)), 1))
    say('tilt_half_deg_at_39cm_mm', round(390 * math.tan(math.radians(0.5)), 1))
    say('chain8', {p: round(p**8, 4) for p in (0.999, 0.995, 0.98, 0.97, 0.95)})
    say('chain80_at_98', round(0.98**80, 3))
    say('chain40', {p: round(100 * p**40, 1) for p in (0.999, 0.98, 0.95)})
    f = 1 - 0.85
    say('retry', [round(100 * (1 - f**k), 2) for k in (1, 2, 3)])
    say('retry_exact_chain', [round(100 * (1 - (1 - 0.98**8) ** k), 2) for k in (1, 2, 3)])
    # a share c of the failures is systematic: it happens again at every attempt
    say('retry_dependent', {c: [round(100 * (1 - f * (c + (1 - c) * f ** (k - 1))), 1) for k in (1, 2, 3)] for c in (0, 0.2, 0.5)})
    say('expected_attempts_until_3', {c: round(1 + f + f * (c + (1 - c) * f), 4) for c in (0, 0.2, 0.5)})
    say('check97', [round(0.97**8, 3), round(1 - (1 - 0.97**8) ** 2, 3)])
    say('rule_of_three', {x: round(3 / x) for x in (0.01, 0.001, 0.0001)})
    say('exact_no_failure_95', {x: math.ceil(math.log(0.05) / math.log(1 - x)) for x in (0.01, 0.001, 0.0001)})
    say('per_step_for_99.99', round(0.9999 ** (1 / 8), 6))

# ---------------------------------------------------------------- cell layout: where should the base stand?
if do('layout'):
    pick, place = np.array([0.45, -0.30]), np.array([0.41, 0.29])
    zp, zq, tool = 0.14, 0.17, 0.145
    yaw = 0.3 + pi / 2

    def seconds(bx, by, turn):
        """time of the fastest joint move from above the block to above the box, base at (bx, by) turned by turn; None if out of reach"""
        c, s = c_(turn), s_(turn)
        X = []
        for xy, z, ys in ((pick, zp, [yaw + k * pi / 2 for k in range(4)]), (place, zq, [k * pi / 2 for k in range(4)])):
            v = xy - (bx, by)
            p = (c * v[0] + s * v[1], -s * v[0] + c * v[1], z)
            X.append([q for y in ys for q in ik_all(p, rz(y - turn) @ DOWN, tool) if q[1] < 0.2 and q[1] > -pi - 0.2])
        if not X[0] or not X[1]:
            return None
        A_, B_ = np.array(X[0]), np.array(X[1])
        D = np.abs((A_[:, None] - B_[None] + pi) % (2 * pi) - pi).max(-1)
        return rest_to_rest(float(D.min()))

    base = seconds(0, 0, 0)
    say('layout_now', round(base, 3))
    gx, gy = np.arange(-0.45, 1.36, 0.05), np.arange(-0.90, 0.901, 0.05)
    Z = np.array([[seconds(x, y, 0) or np.nan for x in gx] for y in gy])
    # keep the base away from the block and the box
    for i, y in enumerate(gy):
        for j, x in enumerate(gx):
            if min(np.hypot(x - pick[0], y - pick[1]), np.hypot(x - 0.50, y - 0.27)) < 0.26:
                Z[i, j] = np.nan
    k = np.unravel_index(np.nanargmin(Z), Z.shape)
    say('layout_best', [round(float(gx[k[1]]), 2), round(float(gy[k[0]]), 2), round(float(Z[k]), 3)])
    k = np.unravel_index(np.nanargmax(Z), Z.shape)
    say('layout_worst', [round(float(gx[k[1]]), 2), round(float(gy[k[0]]), 2), round(float(Z[k]), 3)])
    say('layout_share_reachable', round(float(np.isfinite(Z).mean()), 2))
    pickle.dump(dict(Z=Z, gx=gx, gy=gy), open(ROOT + '/B2/intermediate/layout.pkl', 'wb'))

# ---------------------------------------------------------------- delta robot
if do('delta'):
    say('delta_peak_smooth_g', round(5.7735 * 0.305 / 0.15**2 / 9.81, 1))
    say('delta_least_g', round(4 * 0.305 / 0.15**2 / 9.81, 1))
    Rb, Re, L, l = 0.17, 0.045, 0.30, 0.72

    def legs(p):
        o = []
        for i in range(3):
            a = 2 * pi * i / 3
            e, t = np.array([c_(a), s_(a), 0]), np.array([-s_(a), c_(a), 0])
            d = np.array(p) + e * (Re - Rb)
            x, y, z = d @ e, d @ t, d[2]
            K = (x * x + y * y + z * z + L * L - l * l) / (2 * L)
            r = math.hypot(x, z)
            if abs(K) > r:
                return None
            o.append(math.atan2(z, x) + math.acos(K / r))
        return np.array(o)

    def knees(th):
        return [np.array([c_(2 * pi * i / 3), s_(2 * pi * i / 3), 0]) * (Rb - Re + L * c_(th[i])) + np.array([0, 0, L * s_(th[i])]) for i in range(3)]

    def plate(th):
        """three spheres of radius l around the knees (shifted by the plate) meet in two points; the lower one is the plate"""
        A_, B_, C_ = knees(th)
        M_ = 2 * np.array([B_ - A_, C_ - A_])
        b_ = np.array([B_ @ B_ - A_ @ A_, C_ @ C_ - A_ @ A_])
        n = np.cross(M_[0], M_[1])
        p0 = np.linalg.lstsq(M_, b_, rcond=None)[0]
        n /= np.linalg.norm(n)
        w = p0 - A_
        B1, C1 = w @ n, w @ w - l * l
        s = math.sqrt(B1 * B1 - C1)
        return min((p0 + n * (-B1 + s), p0 + n * (-B1 - s)), key=lambda q: q[2])

    p = np.array([0.10, 0.05, -0.75])
    th = legs(p)
    say('delta_example_angles_deg', np.degrees(th).round(1).tolist())
    say('delta_there_and_back_error', float(np.abs(plate(th) - p).max()))

    def jac(p):
        th = legs(p)
        k = knees(th)
        Jx, Jq = [], []
        for i in range(3):
            a = 2 * pi * i / 3
            s = np.array(p) - k[i]
            b = L * np.array([-s_(th[i]) * c_(a), -s_(th[i]) * s_(a), c_(th[i])])
            Jx.append(s)
            Jq.append(s @ b)
        return np.linalg.inv(np.array(Jx)) @ np.diag(Jq)

    e_ = 1e-6
    Jn = np.column_stack([(plate(th + e_ * np.eye(3)[i]) - plate(th - e_ * np.eye(3)[i])) / 2 / e_ for i in range(3)])
    say('delta_jacobian_error', float(np.abs(Jn - jac(p)).max()))
    T_ = {}
    for r_ in (0, 0.1, 0.2, 0.3, 0.4):
        q = (r_, 0, -0.75)
        if legs(q) is not None:
            sv = np.linalg.svd(jac(q))[1]
            T_[r_] = [round(float(x), 3) for x in sv]
            Up, Ji = np.linalg.svd(jac(q))[0], np.linalg.inv(jac(q))
            say(f'delta_directions_{r_}', dict(slowest=Up[:, 2].round(3).tolist(), fastest=Up[:, 0].round(3).tolist(), straight_up=round(1 / float(np.linalg.norm(Ji[:, 2])), 3), straight_out=round(1 / float(np.linalg.norm(Ji[:, 0])), 3), straight_beside=round(1 / float(np.linalg.norm(Ji[:, 1])), 3)))
    say('delta_singular_values_m_per_rad', T_)

# ---------------------------------------------------------------- the chain of three with numbers that fit the picture
if do('chain'):
    hand, cam, blk = np.array([0.45, -0.20, 0.30]), np.array([0, 0.06, -0.11]), np.array([0.0, 0.04, 0.39])
    in_base = lambda v: DOWN @ v
    c1 = hand + in_base(cam)
    c2 = c1 + in_base(blk)
    say('chain', [hand.tolist(), c1.round(3).tolist(), c2.round(3).tolist()])
    say('pixels_30ms_at_half_m_s_cm', round(0.5 * 0.1 * 100, 1))

# ---------------------------------------------------------------- factory
if do('factory'):
    say('takt', 7.5 * 3600 / 9000)
    say('plans_for_99_percent_best_quarter', math.ceil(math.log(0.01) / math.log(0.75)))
    oee = 0.90 * 0.95 * 0.98
    say('oee', [round(oee, 4), round(0.96 * 0.95 * 0.98, 4)])
    say('parts', [round(27000 * oee / 2.65), round(27000 * oee / 2.42), round(27000 * 0.96 * 0.95 * 0.98 / 2.65)])
    say('needed_cycle', round(3.0 * oee, 2))
    say('check_takt', [28800 / 7200, round(4 * 0.85, 2)])
    T = dict(long=6.9, updown=5.7, grip=1.95, look=0.7)
    s = sum(T.values())
    say('pick_seconds', [round(s, 2), {k: round(100 * v / s) for k, v in T.items()}])
    say('twice_as_fast', [round(100 * (T['long'] / 2) / s, 1), round(100 * ((T['long'] + T['updown']) / 2) / s, 1)])
    say('limit_flight_zero', round(100 * T['long'] / s, 1))
    say('parts_per_hour', round(3600 / 2.65))
    say('hours_per_stop_1e-4', round(1e4 / (3600 / 2.65), 1))
    say('irb360_per_minute', 60 / 0.30)
    say('map_cells', [360**2, float(360**6), round(360**6 * 1e-6 / 3600 / 24 / 365.25, 1)])
    say('saved_hours_5000', round(5000 * (N['seconds_raw_short_rounded'][0] - N['seconds_raw_short_rounded'][2]) / 3600, 1) if 'seconds_raw_short_rounded' in N else None)
    say('joint_error', [round(850 * math.radians(0.02), 2), round(800 * math.radians(0.02), 2)])

json.dump(N, open(OUT, 'w'), default=float, indent=0)
