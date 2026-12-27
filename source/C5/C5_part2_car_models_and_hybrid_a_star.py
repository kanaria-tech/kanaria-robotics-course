"""A car with four wheels, seen from above: its movements, the shortest curves of Dubins and of
Reeds and Shepp, and hybrid A*. Used by C5_part2_numbers_all.py and by the pictures of C5.4.

Pose: (x, y, angle) of the middle of the rear axle, in metres and radians."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import math, heapq, numpy as np
from numba import njit

# the car: wheelbase, width, length, rear axle to the rear end, largest steering angle
L_, WID, LEN, REAR, SMAX = 2.7, 1.85, 4.5, 0.9, math.radians(35)
RMIN = L_ / math.tan(SMAX)  # 3.86 m, the smallest circle of the rear axle
pi = math.pi
# the point of the body that moves farthest when the car drives on its smallest circle: the outer front corner
FAR = math.hypot(RMIN + WID / 2, LEN - REAR) / RMIN  # 1.55 times the way of the rear axle


@njit(cache=True)
def M(a):
    return (a + math.pi) % (2 * math.pi) - math.pi


# ────────────── Reeds and Shepp: all words, with lengths in units of the radius
S_, L__, R__ = 0, 1, -1


@njit(cache=True)
def _pol(x, y):
    return math.hypot(x, y), math.atan2(y, x)


@njit(cache=True)
def _tauomega(u, v, xi, eta, f):
    dl = M(u - v)
    a = math.sin(u) - math.sin(dl)
    b = math.cos(u) - math.cos(dl) - 1
    t1 = math.atan2(eta * a - xi * b, xi * a + eta * b)
    t2 = 2 * (math.cos(dl) - math.cos(v) - math.cos(u)) + 3
    ta = M(t1 + math.pi) if t2 < 0 else M(t1)
    return ta, M(ta - u + v - f)


@njit(cache=True)
def _base(k, x, y, f):
    """family k of base words: ok, five segment lengths. The types are in TYP[k]."""
    z = (False, 0.0, 0.0, 0.0, 0.0, 0.0)
    e = -1e-9
    h = math.pi / 2
    s, c = math.sin(f), math.cos(f)
    if k == 0:  # L S L
        u, t = _pol(x - s, y - 1 + c)
        v = M(f - t)
        return (t >= e and v >= e, t, u, v, 0.0, 0.0)
    if k == 1:  # L S R
        u1, t1 = _pol(x + s, y - 1 - c)
        if u1 * u1 < 4:
            return z
        u = math.sqrt(u1 * u1 - 4)
        t = M(t1 + math.atan2(2.0, u))
        v = M(t - f)
        return (t >= e and v >= e, t, u, v, 0.0, 0.0)
    if k == 2:  # L R- L
        u1, t1 = _pol(x - s, y - 1 + c)
        if u1 > 4:
            return z
        u = -2 * math.asin(0.25 * u1)
        t = M(t1 + 0.5 * u + math.pi)
        v = M(f - t + u)
        return (t >= e and u <= -e, t, u, v, 0.0, 0.0)
    if k == 3:  # L R L- R-
        xi, eta = x + s, y - 1 - c
        rho = 0.25 * (2 + math.hypot(xi, eta))
        if rho > 1:
            return z
        u = math.acos(rho)
        t, v = _tauomega(u, -u, xi, eta, f)
        return (t >= e and v <= -e, t, u, -u, v, 0.0)
    if k == 4:  # L R- L- R
        xi, eta = x + s, y - 1 - c
        rho = (20 - xi * xi - eta * eta) / 16
        if rho < 0 or rho > 1:
            return z
        u = -math.acos(rho)
        if u < -h:
            return z
        t, v = _tauomega(u, u, xi, eta, f)
        return (t >= e and v >= e, t, u, u, v, 0.0)
    if k == 5:  # L R- S- L-
        rho, th = _pol(x - s, y - 1 + c)
        if rho < 2:
            return z
        r = math.sqrt(rho * rho - 4)
        u = 2 - r
        t = M(th + math.atan2(r, -2.0))
        v = M(f - h - t)
        return (t >= e and u <= -e and v <= -e, t, -h, u, v, 0.0)
    if k == 6:  # L R- S- R-
        xi, eta = x + s, y - 1 - c
        rho, th = _pol(-eta, xi)
        if rho < 2:
            return z
        t = th
        u = 2 - rho
        v = M(t + h - f)
        return (t >= e and u <= -e and v <= -e, t, -h, u, v, 0.0)
    # L R- S- L- R
    xi, eta = x + s, y - 1 - c
    rho = math.hypot(xi, eta)
    if rho < 2:
        return z
    u = 4 - math.sqrt(rho * rho - 4)
    if u > -e:
        return z
    t = M(math.atan2((4 - u) * xi - 2 * eta, -2 * xi + (u - 4) * eta))
    v = M(t - f)
    return (t >= e and v >= e, t, -h, u, -h, v)


TYP = np.array([[1, 0, 1, 9, 9], [1, 0, -1, 9, 9], [1, -1, 1, 9, 9], [1, -1, 1, -1, 9], [1, -1, 1, -1, 9], [1, -1, 0, 1, 9], [1, -1, 0, -1, 9], [1, -1, 0, 1, -1]])
NSEG = np.array([3, 3, 3, 4, 4, 4, 4, 5])


@njit(cache=True)
def _end(ty, le, n):
    x = y = t = 0.0
    for i in range(n):
        l = le[i]
        if ty[i] == 0:
            x += l * math.cos(t)
            y += l * math.sin(t)
        else:
            k = ty[i]
            x += k * (math.sin(t + k * l) - math.sin(t))
            y -= k * (math.cos(t + k * l) - math.cos(t))
            t += k * l
    return x, y, t


@njit(cache=True)
def rs_word(x, y, f, r, pr, psw, few=8, pst=0.0, d0=0.0, st0=0.0):
    """cheapest word from (0,0,0) to (x,y,f) in metres. Cost: length, backwards times pr, plus psw metres per change of
    direction, plus pst metres for turning the wheel from straight to full. d0 and st0: how the car arrives, 1 forwards or
    -1 backwards (0: it stands at its start), and the steering from -1 to 1. The first change is priced like all others,
    and before the cheapest word is chosen. few: number of families used (8 = all). Every candidate is driven to its end
    and checked."""
    x, y = x / r, y / r
    f = M(f)
    best = 1e18
    bt = np.zeros(5, np.int64)
    bl = np.zeros(5)
    bn = 0
    ty = np.zeros(5, np.int64)
    le = np.zeros(5)
    xb, yb = x * math.cos(f) + y * math.sin(f), x * math.sin(f) - y * math.cos(f)
    for k in range(few):
        n = NSEG[k]
        for back in range(2):  # the same word driven from the end
            X, Y = (x, y) if back == 0 else (xb, yb)
            for tf in range(2):  # forwards and backwards exchanged
                for rf in range(2):  # left and right exchanged
                    sx = -1.0 if tf else 1.0
                    sy = -1.0 if rf else 1.0
                    g = f * (-1.0 if tf else 1.0) * (-1.0 if rf else 1.0)
                    q = _base(k, sx * X, sy * Y, g)
                    if not q[0]:
                        continue
                    sg = (q[1], q[2], q[3], q[4], q[5])
                    for i in range(n):
                        j = n - 1 - i if back else i
                        ty[j] = TYP[k, i] * (-1 if rf else 1)
                        le[j] = sg[i] * sx
                    ex, ey, et = _end(ty, le, n)
                    if abs(ex - x) + abs(ey - y) + abs(M(et - f)) > 1e-5:
                        continue
                    co = 0.0
                    last, wheel = d0, st0
                    for i in range(n):
                        if abs(le[i]) < 1e-9:
                            continue
                        co += abs(le[i]) * r * (pr if le[i] < 0 else 1.0)
                        if last * le[i] < 0:
                            co += psw
                        if last != 0:
                            co += pst * abs(ty[i] - wheel)  # L is 1, R is -1, S is 0, as in the search
                        last, wheel = le[i], float(ty[i])
                    if co < best - 1e-9:
                        best = co
                        bn = n
                        for i in range(5):
                            bt[i] = ty[i] if i < n else 9
                            bl[i] = le[i] if i < n else 0.0
    return best, bt, bl, bn


@njit(cache=True)
def rs_many(P, r=RMIN):
    return np.array([rs_word(p[0], p[1], p[2], r, 1.0, 0.0)[0] for p in P])


def local(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    c, s = math.cos(a[2]), math.sin(a[2])
    return c * dx + s * dy, -s * dx + c * dy, M(b[2] - a[2])


def rs(a, b, r=RMIN, pr=1.0, psw=0.0, few=8, pst=0.0, d0=0.0, st0=0.0):
    """(cost in metres, word, lengths in radii)"""
    c, t, l, n = rs_word(*local(a, b), r, pr, psw, few, pst, d0, st0)
    return c, ''.join({0: 'S', 1: 'L', -1: 'R'}[int(v)] for v in t[:n]), [float(v) for v in l[:n]]


def follow(word, seg, q=(0, 0, 0), r=RMIN, ds=0.05):
    """poses along a word; seg: signed lengths in units of r; fourth number: 1 forwards, -1 backwards"""
    P = [(*q, 1 if next((l for l in seg if abs(l) > 1e-9), 1) > 0 else -1)]
    x, y, t = q
    for c, l in zip(word, seg):
        if abs(l) < 1e-9:
            continue
        n = max(1, int(math.ceil(abs(l) * r / ds)))
        k = {'L': 1, 'R': -1, 'S': 0}[c] / r
        d = l * r / n
        for _ in range(n):
            if k:
                x += (math.sin(t + k * d) - math.sin(t)) / k
                y -= (math.cos(t + k * d) - math.cos(t)) / k
            else:
                x += d * math.cos(t)
                y += d * math.sin(t)
            t += k * d
            P.append((x, y, t, 1 if l > 0 else -1))
    return P


def dubins(a, b, r=RMIN):
    """shortest curve of a car that only drives forwards: (metres, word, lengths in radii), all six words tried"""
    x, y, p = local(a, b)
    m2 = lambda v: v % (2 * pi)
    D = math.hypot(x, y) / r
    th = math.atan2(y, x)
    al, be = m2(-th), m2(p - th)
    sa, ca, sb, cb = math.sin(al), math.cos(al), math.sin(be), math.cos(be)
    cab = math.cos(al - be)
    C = []
    v = 2 + D * D - 2 * cab + 2 * D * (sa - sb)
    if v >= 0:
        t = math.atan2(cb - ca, D + sa - sb)
        C.append(('LSL', (m2(t - al), math.sqrt(v), m2(be - t))))
    v = 2 + D * D - 2 * cab + 2 * D * (sb - sa)
    if v >= 0:
        t = math.atan2(ca - cb, D - sa + sb)
        C.append(('RSR', (m2(al - t), math.sqrt(v), m2(t - be))))
    v = -2 + D * D + 2 * cab + 2 * D * (sa + sb)
    if v >= 0:
        q = math.sqrt(v)
        t = math.atan2(-ca - cb, D + sa + sb) - math.atan2(-2.0, q)
        C.append(('LSR', (m2(t - al), q, m2(t - be))))
    v = D * D - 2 + 2 * cab - 2 * D * (sa + sb)
    if v >= 0:
        q = math.sqrt(v)
        t = math.atan2(ca + cb, D - sa - sb) - math.atan2(2.0, q)
        C.append(('RSL', (m2(al - t), q, m2(be - t))))
    v = (6 - D * D + 2 * cab + 2 * D * (sa - sb)) / 8
    if abs(v) <= 1:
        q = m2(2 * pi - math.acos(v))
        t = m2(al - math.atan2(ca - cb, D - sa + sb) + q / 2)
        C.append(('RLR', (t, q, m2(al - be - t + q))))
    v = (6 - D * D + 2 * cab + 2 * D * (sb - sa)) / 8
    if abs(v) <= 1:
        q = m2(2 * pi - math.acos(v))
        t = m2(-al - math.atan2(ca - cb, D + sa - sb) + q / 2)
        C.append(('LRL', (t, q, m2(be - al - t + q))))
    o = []
    for w, s in C:
        P = follow(w, s, a, r)
        if math.hypot(P[-1][0] - b[0], P[-1][1] - b[1]) < 1e-3 and abs(M(P[-1][2] - b[2])) < 1e-3:
            o.append((sum(s) * r, w, s))
    return min(o)


# ────────────── the body of the car against the parked cars
def box(x, y, t, pad=0.0):
    c, s = math.cos(t), math.sin(t)
    return [
        (x + c * u - s * v, y + s * u + c * v)
        for u, v in ((-REAR - pad, -WID / 2 - pad), (LEN - REAR + pad, -WID / 2 - pad), (LEN - REAR + pad, WID / 2 + pad), (-REAR - pad, WID / 2 + pad))
    ]


@njit(cache=True)
def hit(x, y, t, pad, W, H, B):
    """does the body, made fatter by pad, touch a wall or one of the boxes B (centre x, y, angle, half length, half width)?"""
    c, s = math.cos(t), math.sin(t)
    m = LEN / 2 - REAR
    cx, cy = x + c * m, y + s * m
    a, b = LEN / 2 + pad, WID / 2 + pad
    ex, ey = abs(c) * a + abs(s) * b, abs(s) * a + abs(c) * b
    if cx - ex < 0 or cy - ey < 0 or cx + ex > W or cy + ey > H:
        return True
    for i in range(len(B)):
        dx, dy = B[i, 0] - cx, B[i, 1] - cy
        A, C = B[i, 3], B[i, 4]
        if dx * dx + dy * dy > (math.hypot(a, b) + math.hypot(A, C)) ** 2:
            continue
        c2, s2 = math.cos(B[i, 2]), math.sin(B[i, 2])
        co, si = abs(c * c2 + s * s2), abs(s * c2 - c * s2)
        if abs(dx * c + dy * s) > a + A * co + C * si:
            continue
        if abs(-dx * s + dy * c) > b + A * si + C * co:
            continue
        if abs(dx * c2 + dy * s2) > A + a * co + b * si:
            continue
        if abs(-dx * s2 + dy * c2) > C + a * si + b * co:
            continue
        return True
    return False


# ────────────── hybrid A*
@njit(cache=True)
def flat(W, H, B, g, Q):
    """shortest way over the free squares for the middle of the rear axle, in 8 directions, never too long:
    times 0.9238, the cosine of 22.5 degrees rounded down (steps in 8 directions are up to 8.24 % longer than the straight
    line), minus the diagonal of one square, rounded up"""
    nx, ny = int(math.ceil(W / Q - 1e-9)), int(math.ceil(H / Q - 1e-9))
    F = np.ones((nx, ny), np.bool_)
    keep = REAR - Q * 0.7072  # the rear axle is at least 0.9 m away from everything
    for a in range(nx):
        for b in range(ny):
            x, y = (a + 0.5) * Q, (b + 0.5) * Q
            for i in range(len(B)):
                dx, dy = x - B[i, 0], y - B[i, 1]
                c, s = math.cos(B[i, 2]), math.sin(B[i, 2])
                u, v = max(0.0, abs(dx * c + dy * s) - B[i, 3]), max(0.0, abs(-dx * s + dy * c) - B[i, 4])
                if math.hypot(u, v) < keep:
                    F[a, b] = False
                    break
    D = np.full((nx, ny), 1e9)
    i0, j0 = int(g[0] / Q), int(g[1] / Q)
    D[i0, j0] = 0
    h = [(0.0, i0, j0)]
    while len(h):
        v, a, b = heapq.heappop(h)
        if v > D[a, b]:
            continue
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                p, q = a + dx, b + dy
                if (dx or dy) and 0 <= p < nx and 0 <= q < ny and F[p, q]:
                    w = v + Q * math.hypot(dx, dy)
                    if w < D[p, q] - 1e-12:
                        D[p, q] = w
                        heapq.heappush(h, (w, p, q))
    return np.maximum(0.0, D * 0.9238 - Q * 1.4143)


@njit(cache=True)
def hybrid(W, H, B, s, g, mode=6, pr=1.5, psw=2.0, pst=0.15, Q=0.4, NA=72, step=0.7, ds=0.1, pad=0.08, few=8, shots=True, maxn=2000000):
    """Hybrid A*. One exact pose per box (Q metres, Q metres, 360/NA degrees). Pieces: five steering angles, forwards and
    backwards, step metres long. mode: 1 straight line, 2 flat map with obstacles, 4 car on an empty square, 6 both.
    Returns cost, goal reached by a last curve?, tables, list of looked-at places."""
    nx, ny = int(math.ceil(W / Q - 1e-9)), int(math.ceil(H / Q - 1e-9))
    G = np.full((nx, ny, NA), 1e18)
    P = np.zeros((nx, ny, NA, 3))
    F = np.full((nx, ny, NA, 3), -1)
    D = np.zeros((nx, ny, NA, 2))
    done = np.zeros((nx, ny, NA), np.bool_)
    E = np.zeros((min(maxn, nx * ny * NA) + 1, 7))
    H2 = flat(W, H, B, g, Q) if mode & 2 else np.zeros((1, 1))
    ne = 0
    kd = 2 * math.pi / NA
    i, j, k = int(s[0] / Q), int(s[1] / Q), int(round(s[2] / kd)) % NA
    G[i, j, k] = 0
    P[i, j, k, 0], P[i, j, k, 1], P[i, j, k, 2] = s[0], s[1], s[2]
    q = [(0.0, 0.0, i, j, k)]  # price plus guess, price, box
    bestc = 1e18  # cheapest finished way
    bg = (-1, -1, -1)
    nn = max(1, int(round(step / ds)))
    cg, sg = math.cos(g[2]), math.sin(g[2])
    while len(q):
        f0, g0, i, j, k = heapq.heappop(q)
        if f0 >= bestc - 1e-9:
            break
        if done[i, j, k] or g0 > G[i, j, k]:  # the box is closed, or a cheaper car has taken the place of this one
            continue
        done[i, j, k] = True
        x, y, t = P[i, j, k]
        d0, st0 = D[i, j, k]
        E[ne] = (x, y, t, d0, st0, g0, f0)
        ne += 1
        if ne >= maxn:
            break
        # the last curve: cheapest curve of Reeds and Shepp to the goal, if nothing is in its way
        ct, sn = math.cos(t), math.sin(t)
        dx, dy = g[0] - x, g[1] - y
        dist = math.hypot(dx, dy)
        if shots and (dist < 10 or ne % 10 == 1):
            co, ty, le, n = rs_word(ct * dx + sn * dy, -sn * dx + ct * dy, g[2] - t, RMIN, pr, psw, few, pst, d0, st0)
            if n and g0 + co < bestc:
                a, b, c = x, y, t
                ok = True
                for m in range(n):
                    mm = int(math.ceil(abs(le[m]) * RMIN / ds))
                    if mm == 0:
                        continue
                    l = le[m] * RMIN / mm
                    kp = ty[m] / RMIN
                    for _ in range(mm):
                        if kp != 0:
                            a += (math.sin(c + kp * l) - math.sin(c)) / kp
                            b -= (math.cos(c + kp * l) - math.cos(c)) / kp
                            c += kp * l
                        else:
                            a += l * math.cos(c)
                            b += l * math.sin(c)
                        if hit(a, b, c, pad, W, H, B):
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    bestc = g0 + co
                    bg = (i, j, k)
        for d in (1.0, -1.0):
            for st in (-1.0, -0.5, 0.0, 0.5, 1.0):
                a, b, c = x, y, t
                kp = math.tan(st * SMAX) / L_
                l = d * step / nn
                ok = True
                for _ in range(nn):
                    if kp != 0:
                        a += (math.sin(c + kp * l) - math.sin(c)) / kp
                        b -= (math.cos(c + kp * l) - math.cos(c)) / kp
                        c += kp * l
                    else:
                        a += l * math.cos(c)
                        b += l * math.sin(c)
                    if hit(a, b, c, pad, W, H, B):
                        ok = False
                        break
                if not ok:
                    continue
                u, v, w = int(a / Q), int(b / Q), int(round(c / kd)) % NA
                if done[u, v, w]:
                    continue
                co = g0 + step * (pr if d < 0 else 1.0) + (psw if d0 * d < 0 else 0.0) + (pst * abs(st - st0) if d0 != 0 else 0.0)
                if co < G[u, v, w] - 1e-9:
                    G[u, v, w] = co
                    P[u, v, w, 0], P[u, v, w, 1], P[u, v, w, 2] = a, b, c
                    F[u, v, w, 0], F[u, v, w, 1], F[u, v, w, 2] = i, j, k
                    D[u, v, w, 0], D[u, v, w, 1] = d, st
                    h = 0.0
                    if mode & 1:
                        h = math.hypot(a - g[0], b - g[1])
                    if mode & 2:
                        h = max(h, H2[u, v])
                    if mode & 4:
                        c1, s1 = math.cos(c), math.sin(c)
                        X, Y = g[0] - a, g[1] - b
                        h = max(h, rs_word(c1 * X + s1 * Y, -s1 * X + c1 * Y, g[2] - c, RMIN, 1.0, 0.0, few)[0])
                    if co + h < bestc:
                        heapq.heappush(q, (co + h, co, u, v, w))
    return bestc, bg, P, F, D, E[:ne]


def solve(world, s, g, mode=6, ds=0.05, **kw):
    """world: (W, H, boxes). Returns poses every ds metres (x, y, angle, 1 or -1, steering -1..1), looked-at places, cost."""
    W, H, B = world
    c, e, P, F, D, E = hybrid(W, H, B, tuple(map(float, s)), tuple(map(float, g)), mode, **kw)
    if e[0] < 0:
        return None, E, None
    pr, psw, pst = kw.get('pr', 1.5), kw.get('psw', 2.0), kw.get('pst', 0.15)
    step = kw.get('step', 0.7)
    k = tuple(int(v) for v in e)
    ch = []
    while k[0] >= 0:
        ch.append((tuple(P[k]), tuple(D[k])))
        k = tuple(int(v) for v in F[k])
    ch = ch[::-1]
    o = [(*s, 0, 0.0)]
    for (a, _), (_, (d, st)) in zip(ch, ch[1:]):
        w = 'S' if st == 0 else ('L' if st > 0 else 'R')
        r = RMIN if st == 0 else L_ / math.tan(abs(st) * SMAX)
        o += [(*q[:4], st) for q in follow(w, [d * step / r], a, r, ds)[1:]]
    a, (d0, st0) = ch[-1]
    # the same choice as in the search: cheapest word for these prices, with the direction and the steering of the last piece
    co, w, l = rs(a, g, RMIN, pr, psw, kw.get('few', 8), pst, d0, st0)
    for z, v in zip(w, l):
        q0 = o[-1][:3]
        o += [(*q[:4], {'L': 1.0, 'R': -1.0, 'S': 0.0}[z]) for q in follow(z, [v], q0, RMIN, ds)[1:]] if abs(v) > 1e-9 else []
    if len(o) > 1:
        o[0] = (*s, o[1][3], o[1][4])
    return o, E, c


def measure(p):
    """metres, metres backwards, changes of direction"""
    a = np.array(p)
    # arc lengths, not chords: the angle tells how much longer the arc is
    ch = np.hypot(np.diff(a[:, 0]), np.diff(a[:, 1]))
    dt = np.abs(np.diff(a[:, 2]))
    l = np.where(dt > 1e-9, ch * (dt / 2) / np.sin(np.maximum(dt / 2, 1e-12)), ch)
    return float(l.sum()), float(l[a[1:, 3] < 0].sum()), int((np.diff(a[1:, 3]) != 0).sum())


# ────────────── car parks
SLOT = 2.75
BOXC = lambda p: (p[0] + math.cos(p[2]) * (LEN / 2 - REAR), p[1] + math.sin(p[2]) * (LEN / 2 - REAR), p[2], LEN / 2, WID / 2)


def lot(w=26.0, h=15.0):
    """the car park of the pictures: 18 places, two of them free. Returns world, parked cars, goal"""
    cars = []
    for i in range(9):
        x = 1.75 + 0.25 + i * SLOT
        if i != 5:
            cars.append((x, 0.55 + REAR, pi / 2))
        if i != 2:
            cars.append((x, h - 0.55 - REAR, -pi / 2))
    return (w, h, np.array([BOXC(c) for c in cars])), cars, (2.0 + 5 * SLOT, 0.55 + REAR, pi / 2)


def random_lot(r, w=26.0, h=15.0, full=0.85):
    """18 places, each full with probability 0.85, cars a little crooked; a random free place as goal; start in the lane"""
    while True:
        cars, freeS = [], []
        for i in range(9):
            for up in (0, 1):
                x = 2.0 + i * SLOT
                p = (x, 0.55 + REAR, pi / 2) if not up else (x, h - 0.55 - REAR, -pi / 2)
                if r.random() < full:
                    cars.append((p[0] + r.uniform(-0.2, 0.2), p[1] + r.uniform(-0.15, 0.15), p[2] + math.radians(r.uniform(-3, 3))))
                else:
                    freeS.append(p)
        if not freeS:
            continue
        g = freeS[r.integers(len(freeS))]
        s = (r.uniform(4, w - 4), r.uniform(6.6, 8.4), (0 if r.random() < 0.5 else pi) + math.radians(r.uniform(-15, 15)))
        B = np.array([BOXC(c) for c in cars])
        if hit(*s, 0.1, w, h, B) or hit(*g, 0.1, w, h, B):
            continue
        return (w, h, B), cars, s, g


def closest(p, world):
    """smallest gap between the body and any parked car or wall along dense poses, with exact polygons"""
    from shapely.geometry import Polygon, LineString
    from shapely import STRtree

    W, H, B = world
    ob = []
    for x, y, t, a, b in B:
        c, s = math.cos(t), math.sin(t)
        ob.append(Polygon([(x + c * u - s * v, y + s * u + c * v) for u, v in ((-a, -b), (a, -b), (a, b), (-a, b))]))
    ob.append(LineString([(0, 0), (W, 0), (W, H), (0, H), (0, 0)]))
    from shapely.ops import unary_union

    U = unary_union(ob)
    return min(Polygon(box(*q[:3])).distance(U) for q in p)


def random_yard(r, w=60.0, h=40.0, n=6):
    """a yard with n buildings in the form of a U: many dead ends. Start left, goal right, any direction"""
    while True:
        B = []
        for _ in range(n):
            x, y, t = r.uniform(12, w - 12), r.uniform(6, h - 6), r.integers(4) * pi / 2 + math.radians(r.uniform(-10, 10))
            a, b = r.uniform(5, 9), r.uniform(4, 7)  # half width, half depth
            for u, v, l, d in ((0, -b, a, 0.4), (-a, 0, 0.4, b), (a, 0, 0.4, b)):
                B.append((x + math.cos(t) * u - math.sin(t) * v, y + math.sin(t) * u + math.cos(t) * v, t, l, d))
        B = np.array(B)
        s = (r.uniform(4, 9), r.uniform(5, h - 5), r.uniform(-pi, pi))
        g = (r.uniform(w - 9, w - 4), r.uniform(5, h - 5), r.uniform(-pi, pi))
        if not hit(*s, 0.1, w, h, B) and not hit(*g, 0.1, w, h, B):
            return (w, h, B), s, g
