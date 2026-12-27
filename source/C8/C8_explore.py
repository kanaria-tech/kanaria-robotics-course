"""Three simulations of lecture C8, all own programs. Results go to C8/C8_explore.json.
    .venv/bin/python C8/C8_explore.py buildings     100 random buildings, three ways to choose the next edge of the map
    .venv/bin/python C8/C8_explore.py views         300 random statues, five ways to choose the next view
    .venv/bin/python C8/C8_explore.py coast         the way to a door in a glass wall: straight, or past a statue"""
import json
import math
import os
import sys
from heapq import heappop, heappush
from multiprocessing import Pool

import numpy as np
from numba import njit
from scipy import ndimage as nd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = ROOT + '/C8/C8_explore.json'
CELL, NX, NY = 0.2, 130, 90                      # 26 m x 18 m
RANGE, RAYS = 5.0, 360


# ------------------------------------------------------------ unknown buildings
def building(seed):
    """Random floor: one or two corridors, rooms of different width on both sides, doors, some furniture. True = wall"""
    r = np.random.default_rng(seed)
    W = np.ones((NY, NX), bool)
    two = r.random() < 0.5
    cor = [NY // 2] if not two else [int(NY * 0.27), int(NY * 0.73)]
    for c in cor:
        W[c - 5:c + 5, 3:NX - 3] = False                                             # corridor 2 m wide
    if two:
        x = int(r.integers(10, NX - 20))
        W[cor[0]:cor[1], x:x + 10] = False                                           # a passage between the corridors
    bands = [(3, cor[0] - 6, cor[0] - 6, -1), (cor[-1] + 6, NY - 3, cor[-1] + 5, 1)]
    if two:
        mid = (cor[0] + cor[1]) // 2
        bands += [(cor[0] + 6, mid, cor[0] + 5, 1), (mid + 1, cor[1] - 6, cor[1] - 6, -1)]
    for a, b, door, side in bands:
        x = 3
        while x < NX - 12:
            w = int(r.integers(14, 32))
            w = w if NX - 3 - (x + w) > 12 else NX - 3 - x
            if two and side == 1 and a == cor[0] + 6 or two and side == -1 and b == cor[1] - 6:
                pass
            room = np.s_[a:b, x:x + w - 1]
            W[room] = False
            for _ in range(int(r.integers(0, 4))):                                   # furniture
                fw, fh = int(r.integers(3, 8)), int(r.integers(3, 6))
                fx, fy = int(r.integers(x + 1, max(x + 2, x + w - fw - 1))), int(r.integers(a + 1, max(a + 2, b - fh - 1)))
                W[fy:fy + fh, fx:fx + fw] = True
            dx = int(r.integers(x + 2, x + w - 7))
            lo, hi = (b - 1, door + 2) if side == -1 else (door - 1, a + 1)
            W[min(lo, hi):max(lo, hi), dx:dx + 5] = False                            # a door of 1 m
            if side == -1:
                W[b - 4:b, dx:dx + 5] = False
            else:
                W[a:a + 4, dx:dx + 5] = False
            x += w
    W[:3], W[-3:], W[:, :3], W[:, -3:] = True, True, True, True
    c = cor[int(r.integers(len(cor)))]
    start = (int(r.integers(8, NX - 8)), c)
    return W, start


@njit(cache=True)
def scan(W, M, x, y, rays, reach):
    """writes what the laser sees into the map M: -1 unknown, 0 free, 1 wall"""
    for k in range(rays):
        a = 2 * math.pi * k / rays
        dx, dy = math.cos(a) * 0.5, math.sin(a) * 0.5
        px, py = x + 0.5, y + 0.5
        for _ in range(int(reach * 2)):
            i, j = int(px), int(py)
            if W[j, i]:
                M[j, i] = 1
                break
            M[j, i] = 0
            px += dx
            py += dy


@njit(cache=True)
def unknown_behind(M, x, y, rays, reach):
    """how many unknown cells could a scan at this place show, if the unknown cells are empty?"""
    seen = np.zeros(M.shape, np.bool_)
    n = 0
    for k in range(rays):
        a = 2 * math.pi * k / rays
        dx, dy = math.cos(a) * 0.5, math.sin(a) * 0.5
        px, py = x + 0.5, y + 0.5
        for _ in range(int(reach * 2)):
            i, j = int(px), int(py)
            if j < 0 or i < 0 or j >= M.shape[0] or i >= M.shape[1] or M[j, i] == 1:
                break
            if M[j, i] == -1 and not seen[j, i]:
                seen[j, i] = True
                n += 1
            px += dx
            py += dy
    return n


@njit(cache=True)
def ways(ok, sx, sy):
    """shortest ways from the robot to all cells (Dijkstra, 8 neighbours). Returns length in cells and the cell before"""
    h, w = ok.shape
    g = np.full((h, w), np.inf)
    pre = np.full((h, w), -1, np.int64)
    g[sy, sx] = 0.0
    q = [(0.0, sx, sy)]
    while q:
        d, i, j = heappop(q)
        if d > g[j, i]:
            continue
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                if di == 0 and dj == 0:
                    continue
                a, b = i + di, j + dj
                if 0 <= a < w and 0 <= b < h and ok[b, a]:
                    e = d + (1.0 if di == 0 or dj == 0 else 1.4142135623730951)
                    if e < g[b, a] - 1e-12:
                        g[b, a] = e
                        pre[b, a] = j * w + i
                        heappush(q, (e, a, b))
    return g, pre


def explore(seed, choose, keep=False, stay=True, fade=0.2):
    """One building. choose: 'near', 'most', 'both'. stay: it keeps its goal as long as a scan there would show at least 12 unknown cells (else it chooses again after every 5 cells). An edge needs at least 3 cells; the drive ends when no such edge can be reached. Returns way in m and share of the reachable floor that is known, step by step"""
    W, (x, y) = building(seed)
    robot = nd.binary_dilation(W, np.ones((3, 3)))
    if robot[y, x]:
        robot[y, x] = False
    g, _ = ways(~robot, x, y)
    floor = (~W) & nd.binary_dilation(np.isfinite(g), iterations=2)
    M = np.full(W.shape, -1, np.int64)
    way, log, frames, last_goal = 0.0, [], [], None
    reach = RANGE / CELL
    scan(W, M, x, y, RAYS, reach)
    for _ in range(3000):
        log.append((way, float((M[floor] == 0).mean())))
        free = M == 0
        ok = free & ~nd.binary_dilation(M == 1, np.ones((3, 3)))
        ok[y, x] = True
        g, pre = ways(ok, x, y)
        edge = free & nd.binary_dilation(M == -1, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]))
        lab, n = nd.label(edge, np.ones((3, 3)))
        goals = []
        near = nd.binary_dilation(edge, np.ones((3, 3)), iterations=2)
        for m in range(1, n + 1):
            jj, ii = np.where(lab == m)
            if len(jj) < 3:
                continue
            a, b, c, d = max(0, jj.min() - 3), jj.max() + 4, max(0, ii.min() - 3), ii.max() + 4
            box = nd.binary_dilation(lab[a:b, c:d] == m, np.ones((3, 3)), iterations=2)
            gg = np.where(box, g[a:b, c:d], np.inf)
            k = np.unravel_index(np.argmin(gg), gg.shape)
            if np.isfinite(gg[k]):
                goals.append((float(gg[k]) * CELL, c + int(k[1]), a + int(k[0])))
        goals = [q for q in goals if q[0] > 0 or unknown_behind(M, q[1], q[2], 180, reach) > 0]
        goals = [q for q in goals if (q[1], q[2]) != (x, y)]
        if keep:
            frames.append((x, y, M.copy(), way, [q[1:] for q in goals]))
        if not goals:
            break
        kept = stay and last_goal and (x, y) != last_goal and np.isfinite(g[last_goal[1], last_goal[0]]) and unknown_behind(M, last_goal[0], last_goal[1], 180, reach) >= 12
        if kept:
            t = (0, *last_goal)
        elif choose == 'near':
            t = min(goals)
        else:
            u = [(unknown_behind(M, q[1], q[2], 180, reach), q) for q in goals]
            t = max(u, key=lambda v: v[0])[1] if choose == 'most' else max(u, key=lambda v: v[0] * math.exp(-fade * v[1][0]))[1]
        last_goal = (t[1], t[2])
        path, c = [], t[2] * NX + t[1]
        while c != y * NX + x and c >= 0:
            path.append((c % NX, c // NX))
            c = pre[c // NX, c % NX]
        path = path[::-1]
        for i, j in path[:5]:                                                       # 5 cells, 1 to 1.4 m, then it thinks again
            way += CELL * math.hypot(i - x, j - y)
            x, y = i, j
            scan(W, M, x, y, RAYS, reach)
    return (log, frames, W, floor) if keep else log


def at_share(log, s):
    return next((w for w, k in log if k >= s), None)


def one_building(a):
    log = explore(*a)
    return a, [at_share(log, 0.5), at_share(log, 0.9), at_share(log, 0.95), log[-1][0], log[-1][1]]


# ------------------------------------------------------------ the next view of a statue (seen from above, in the plane)
def statue(rng, n=720):
    """A random outline with deep bays: radius 0.55 to 1"""
    a = np.arange(n) * 2 * np.pi / n
    r = np.zeros(n)
    for k in range(2, 8):
        r += rng.normal(0, 1 / k) * np.cos(k * a + rng.uniform(0, 2 * np.pi))
    r = (r - r.min()) / (r.max() - r.min())
    r = 0.35 + 0.65 * r
    return np.c_[r * np.cos(a), r * np.sin(a)], r


@njit(cache=True)
def seen_from(P, cx, cy, steep):
    """which points of the outline does a camera at (cx, cy) see? Not hidden by the statue, and not at a very flat angle"""
    n = len(P)
    out = np.zeros(n, np.bool_)
    for i in range(n):
        px, py = P[i]
        tx, ty = P[(i + 1) % n, 0] - P[i - 1, 0], P[(i + 1) % n, 1] - P[i - 1, 1]
        nx, ny = ty, -tx
        vx, vy = cx - px, cy - py
        c = (nx * vx + ny * vy) / (math.hypot(nx, ny) * math.hypot(vx, vy))
        if c < steep:
            continue
        ok = True
        for j in range(n):
            k = (j + 1) % n
            if min(abs(i - j), n - abs(i - j)) < 3 or min(abs(i - k), n - abs(i - k)) < 3:
                continue
            ax, ay, bx, by = P[j, 0], P[j, 1], P[k, 0], P[k, 1]
            d1 = (px - cx) * (ay - cy) - (py - cy) * (ax - cx)
            d2 = (px - cx) * (by - cy) - (py - cy) * (bx - cx)
            d3 = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
            d4 = (bx - ax) * (py - ay) - (by - ay) * (px - ax)
            if d1 * d2 < 0 and d3 * d4 < 0:
                ok = False
                break
        out[i] = ok
    return out


GRID = 81


@njit(cache=True)
def carve(P, seen, cx, cy, G, size):
    """The robot's own map of the statue. Rays from the camera: cells before the surface are empty (1), the hit is surface (2)"""
    for i in range(len(P)):
        if not seen[i]:
            continue
        d = math.hypot(P[i, 0] - cx, P[i, 1] - cy)
        for s in range(int(d / 0.02)):
            x, y = cx + (P[i, 0] - cx) * s * 0.02 / d, cy + (P[i, 1] - cy) * s * 0.02 / d
            a, b = int((x + 1.4) / 2.8 * size), int((y + 1.4) / 2.8 * size)
            if 0 <= a < size and 0 <= b < size and G[b, a] == 0:
                G[b, a] = 1
        a, b = int((P[i, 0] + 1.4) / 2.8 * size), int((P[i, 1] + 1.4) / 2.8 * size)
        G[b, a] = 2


@njit(cache=True)
def free_rays(P, cx, cy, G, size, a0, a1):
    """rays that pass beside the statue make cells empty, too"""
    n = len(P)
    for k in range(400):
        a = a0 + (a1 - a0) * k / 399
        dx, dy = math.cos(a), math.sin(a)
        hit = False
        for j in range(n):
            q = (j + 1) % n
            ax, ay, bx, by = P[j, 0] - cx, P[j, 1] - cy, P[q, 0] - cx, P[q, 1] - cy
            c1, c2 = dx * ay - dy * ax, dx * by - dy * bx
            if c1 * c2 < 0 and ax * dx + ay * dy > 0:
                hit = True
                break
        if hit:
            continue
        for s in range(300):
            x, y = cx + dx * s * 0.02, cy + dy * s * 0.02
            a_, b_ = int((x + 1.4) / 2.8 * size), int((y + 1.4) / 2.8 * size)
            if 0 <= a_ < size and 0 <= b_ < size and G[b_, a_] == 0:
                G[b_, a_] = 1


@njit(cache=True)
def edge_cells(G, cx, cy, size):
    """How many unknown cells beside an empty cell would a camera here see first? These cells hide the missing surface."""
    seen = np.zeros(G.shape, np.bool_)
    n = 0
    mid = math.atan2(-cy, -cx)
    for k in range(240):
        a = mid - 0.6 + 1.2 * k / 239
        dx, dy = math.cos(a), math.sin(a)
        for s in range(300):
            x, y = cx + dx * s * 0.02, cy + dy * s * 0.02
            i, j = int((x + 1.4) / 2.8 * size), int((y + 1.4) / 2.8 * size)
            if 0 <= i < size and 0 <= j < size:
                if G[j, i] == 2:
                    break
                if G[j, i] == 0:
                    if not seen[j, i]:
                        seen[j, i] = True
                        n += 1
                    break
    return n


VIEWS = [(2.4 * math.cos(a), 2.4 * math.sin(a)) for a in np.arange(24) * 2 * math.pi / 24]


def take_views(P, how, rng, n=8, first=0, keep=False):
    """n pictures from 24 places on a circle, 15 degrees apart. Seen: not hidden by the statue, and not flatter than 15 degrees"""
    S = [seen_from(P, *v, 0.26) for v in VIEWS]                                      # flatter than 15 degrees: not measured
    known, G, used, share, log = np.zeros(len(P), bool), np.zeros((GRID, GRID), np.int64), [], [], []
    v = first
    can = np.any(S, axis=0)
    for i in range(n):
        used.append(v)
        known |= S[v]
        cx, cy = VIEWS[v]
        carve(P, S[v], cx, cy, G, GRID)
        m = math.atan2(-cy, -cx)
        free_rays(P, cx, cy, G, GRID, m - 0.6, m + 0.6)
        share.append(float(known.sum() / can.sum()))
        log.append((v, known.copy(), G.copy()))
        if how == 'small':
            v = (first + 2 * (i + 1)) % 24                                           # 30 degrees further each time
        elif how == 'third':
            v = (first + [0, 8, 16, 4, 12, 20, 2, 10][(i + 1) % 8]) % 24            # 120 degrees, then between
        elif how == 'random':
            v = int(rng.choice([k for k in range(24) if k not in used] or [v]))
        elif how == 'expected':
            v = max((k for k in range(24) if k not in used), key=lambda k: edge_cells(G, *VIEWS[k], GRID))
        else:                                                                        # 'oracle': knows the statue already
            v = max((k for k in range(24) if k not in used), key=lambda k: (S[k] & ~known).sum())
    return (share, used, log, S, can) if keep else share


# ------------------------------------------------------------ the way to a door in a glass wall
# hall 12 m x 8 m; the glass wall stands at x = 11; the laser does not see glass. Landmark: a statue, seen from 1.5 m or nearer.
GROW, START, DOOR, STATUE, SEEN, SEE_SD = 0.004, (1.0, 4.0), (11.0, 4.0), (8.6, 1.9), 1.5, 0.04
SPEED, TOUCH = 0.5, 60.0


def touch(var):
    return 1 - math.erf(0.20 / math.sqrt(2 * var))


def plan_coast(price_of_touch, step=0.25):
    """Dijkstra over place and width of the belief (variance in 60 steps). Price: time, and at the door the chance of a touch"""
    nx, ny, top = 41, 33, 0.06
    bins = 60
    to_bin = lambda v: min(bins - 1, int(math.ceil(v / top * bins - 1e-9)))
    s = (0, 16, 0)
    best, pre, q, n = {s: 0.0}, {}, [(0.0, s)], 0
    moves = [(a, b) for a in (-1, 0, 1, 2) for b in (-2, -1, 0, 1, 2) if math.gcd(a, b) == 1]
    end, goal_price = None, math.inf
    while q:
        d, u = heappop(q)
        if d > best[u]:
            continue
        if d >= goal_price:
            break
        i, j, b = u
        if (i, j) == (40, 16):
            p = d + price_of_touch * touch(max(1e-6, (b) / bins * top))
            if p < goal_price:
                goal_price, end = p, u
            continue
        for a, c in moves:
            k, m = i + a, j + c
            if not (0 <= k < nx and 0 <= m < ny):
                continue
            L = step * math.hypot(a, c)
            x, y = 1 + k * step, m * step
            if math.hypot(x - STATUE[0], y - STATUE[1]) < 0.6:
                continue
            v = b / bins * top + GROW * L
            if math.hypot(x - STATUE[0], y - STATUE[1]) <= SEEN:
                v = 1 / (1 / max(v, 1e-9) + 1 / SEE_SD ** 2)
            t = (k, m, to_bin(v))
            if d + L / SPEED < best.get(t, math.inf) - 1e-9:
                best[t] = d + L / SPEED
                pre[t] = u
                heappush(q, (best[t], t))
    path = [end]
    while path[-1] in pre:
        path.append(pre[path[-1]])
    return [(1 + i * step, j * step) for i, j, _ in path[::-1]], best[end], goal_price


def drive_coast(path, n, rng):
    """n drives: the error across the way is a random walk; near the statue a Kalman filter corrects it. Error at the door in m"""
    P = [np.array(path[0])]
    for a, b in zip(path, path[1:]):
        k = max(1, round(math.dist(a, b) / 0.05))
        P += [np.array(a) + (np.array(b) - a) * i / k for i in range(1, k + 1)]
    e, var, since = np.zeros(n), 0.0, 0.0
    trace = [(0.0, 0.0)]
    way = 0.0
    for a, b in zip(P, P[1:]):
        L = float(np.hypot(*(b - a)))
        way += L
        since += L
        e += rng.normal(0, math.sqrt(GROW * L), n)
        var += GROW * L
        if since >= 0.25 - 1e-9 and math.hypot(b[0] - STATUE[0], b[1] - STATUE[1]) <= SEEN:
            K = var / (var + SEE_SD ** 2)
            e -= K * (e + rng.normal(0, SEE_SD, n))
            var *= 1 - K
            since = 0.0
        trace.append((way, math.sqrt(var)))
    return e, math.sqrt(var), way, trace


if __name__ == '__main__':
    R = json.load(open(OUT)) if os.path.exists(OUT) else {}
    what = sys.argv[1:] or ['buildings', 'views', 'coast']
    if 'buildings' in what:
        # the setting 0.2 per metre was chosen on 30 other buildings (seeds 1000 to 1029)
        N, names = 100, ('near', 'most', 'both')
        with Pool(5) as pool:
            res = dict(pool.map(one_building, [(s, c) for s in range(N) for c in names]))
        T = {c: [res[s, c] for s in range(N)] for c in names}
        A = {c: np.array(T[c], float) for c in T}
        B = R['buildings'] = {'n': N, 'columns': ['way to 50%', 'way to 90%', 'way to 95%', 'way to the end', 'share known at the end']}
        for c in A:
            B[c] = dict(mean=np.round(np.nanmean(A[c], 0), 3).tolist(), median=np.round(np.nanmedian(A[c], 0), 3).tolist(),
                        p10=np.round(np.nanpercentile(A[c], 10, 0), 2).tolist(), p90=np.round(np.nanpercentile(A[c], 90, 0), 2).tolist())
        for c in ('most', 'both'):
            B[c + '_shorter_than_near'] = [int((A[c][:, k] < A['near'][:, k]).sum()) for k in (1, 3)]
        d = A['near'][:, 3] - A['near'][:, 2]
        B['last_5_percent'] = dict(mean=round(float(d.mean()), 1), share=round(float((d / A['near'][:, 3]).mean()), 3))
        d = A['near'][:, 3] - A['near'][:, 1]
        B['last_10_percent'] = dict(mean=round(float(d.mean()), 1), share=round(float((d / A['near'][:, 3]).mean()), 3))
        B['floor_known_at_the_end'] = {c: dict(least=round(float(A[c][:, 4].min()), 5), not_complete=int((A[c][:, 4] < 1).sum())) for c in A}
        B['raw'] = {c: np.round(A[c], 3).tolist() for c in A}
        print(json.dumps({k: v for k, v in B.items() if k != 'raw'}, indent=0))
    if 'views' in what:
        N, V = 300, {h: [] for h in ('small', 'random', 'third', 'expected', 'oracle')}
        for s in range(N):
            rng = np.random.default_rng(1000 + s)
            P, _ = statue(rng)
            f = int(rng.integers(24))
            for h in V:
                V[h].append(take_views(P, h, rng, first=f, n={'small': 12, 'random': 24}.get(h, 8)))      # long enough that all reach 95%
        R['views'] = {'n': N}
        for h in V:
            to = [next((i + 1 for i, x in enumerate(q) if x >= 0.95), None) for q in V[h]]
            assert None not in to, h
            a = np.array(V[h])[:, :8]
            R['views'][h] = dict(mean=np.round(100 * a.mean(0), 1).tolist(), p10=np.round(100 * np.percentile(a, 10, 0), 1).tolist(),
                                 to_95=round(float(np.mean(to)), 2), to_95_most=max(to),
                                 not_in_8=int(sum(q[-1] < 0.95 for q in a)))
        print(json.dumps(R['views'], indent=0))
    if 'coast' in what:
        rng = np.random.default_rng(3)
        C = R['coast'] = {}
        for name, path in (('straight', [START, DOOR]), ('planned', plan_coast(TOUCH)[0])):
            e, sd, way, _ = drive_coast(path, 20000, rng)
            C[name] = dict(way=round(way, 2), time=round(way / SPEED, 1), sd_cm=round(100 * sd, 1), sd_simulated=round(100 * float(e.std()), 1),
                           touch=round(100 * touch(sd * sd), 2), touch_simulated=round(100 * float((abs(e) > 0.20).mean()), 2),
                           price=round(way / SPEED + TOUCH * touch(sd * sd), 1), path=[list(p) for p in path])
        for t in (2, 5, 20, 600):
            p, time_, price = plan_coast(t)
            e, sd, way, _ = drive_coast(p, 20000, rng)
            C[f'touch costs {t}'] = dict(way=round(way, 2), touch=round(100 * touch(sd * sd), 2), nearest=round(min(math.dist(q, STATUE) for q in p), 2))
        print(json.dumps(C, indent=0))
    json.dump(R, open(OUT, 'w'))
