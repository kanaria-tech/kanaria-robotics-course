"""A robot looks for a fridge in a home that it does not know: does it help to know which things stand near a fridge?

    python3 C4/C4_part2_search_with_words.py     a few test runs
The long measurement: python3 C4/C4_part2_numbers.py explore
The two pictures: C4_part2_figures.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_shared_slam_2d import *
from scipy import ndimage as nd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

CELL = 0.125
BOX = (-0.25, -0.25, 24.25, 9.75)
LOW, UP = [0, 4.6, 9.2, 13.8, 18.4, 24], [0, 5.2, 10, 14.6, 19.2, 24]
DOORS = [2.2, 6.6, 11.6, 16.2, 20.2, 3.0, 7.4, 12.4, 16.8, 21.8]
# room -> things (name, width, depth, place along the wall: -1 left corner .. 1 right corner, likeness to a fridge 0..1)
ROOMS = dict(
    kitchen=[('fridge', 0.7, 0.8, 0.9, 1.0), ('stove', 0.9, 0.7, -0.5, 0.85)],
    dining=[('dining table', 1.8, 0.9, 0.0, 0.62)],
    bedroom=[('bed', 1.3, 1.9, -0.7, 0.10)],
    bedroom2=[('bed ', 1.3, 1.9, 0.7, 0.10)],
    bath=[('bath', 0.8, 1.7, -0.8, 0.10)],
    dressing=[('wardrobe', 1.5, 0.7, -0.5, 0.10)],
    office=[('desk', 1.6, 0.8, 0.5, 0.15)],
    living=[('sofa', 2.0, 0.8, 0.2, 0.33)],
    laundry=[('laundry', 0.8, 0.8, -0.6, 0.40)],
    winter=[('plant', 0.5, 0.5, 0.6, 0.22)],
)


def home(order, fridge_in=None):
    """walls and things. order: names of the rooms, five below the corridor, five above. fridge_in: put the fridge into this room instead"""
    w = lambda x0, y0, x1, y1: rect(min(x0, x1) - 0.05, min(y0, y1) - 0.05, max(x0, x1) + 0.05, max(y0, y1) + 0.05)
    seg = rect(0, 0, 24, 9.5)
    for X, dr, y in ((LOW, DOORS[:5], 4.0), (UP, DOORS[5:], 5.5)):
        q = 0
        for d in dr:
            seg += w(q, y, d - 0.5, y)
            q = d + 0.5
        seg += w(q, y, 24, y)
        for x in X[1:-1]:
            seg += w(x, 0, x, 4.0) if y < 5 else w(x, 5.5, x, 9.5)
    T = {}
    for k, name in enumerate(order):
        X, low = (LOW, True) if k < 5 else (UP, False)
        x0, x1 = X[k % 5], X[k % 5 + 1]
        L = [t for t in ROOMS[name] if t[0] != 'fridge' or fridge_in is None]
        if fridge_in == name:
            L = L + [('fridge', 0.7, 0.8, 0.9 if L[0][3] <= 0 else -0.9, 1.0)]
        for n, a, b, s, v in L:
            half = (x1 - x0) / 2 - a / 2 - 0.12
            T[n] = ((x0 + x1) / 2 + s * half, b / 2 + 0.1 if low else 9.4 - b / 2, a, b, v)
    for x, y, a, b, _ in T.values():
        seg += rbox(x, y, a, b, 0)
    return seg, T


NX, NY = int(round((BOX[2] - BOX[0]) / CELL)), int(round((BOX[3] - BOX[1]) / CELL))
GX, GY = np.meshgrid(BOX[0] + (np.arange(NX) + 0.5) * CELL, BOX[1] + (np.arange(NY) + 0.5) * CELL)
IDX = np.arange(NX * NY).reshape(NY, NX)
ANG = np.radians(np.arange(-180, 180, 2.0))


def distances(ok, d, s):
    """shortest way from cell s to every cell, a little more expensive near walls"""
    c = CELL * (1 + 0.6 * np.maximum(0, 0.5 - d))
    I, J, V = [], [], []
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        a = np.s_[: NY - dy, max(0, -dx) : NX - max(0, dx)]
        b = np.s_[dy:, max(0, dx) : NX - max(0, -dx)]
        m = ok[a] & ok[b]
        I.append(IDX[a][m])
        J.append(IDX[b][m])
        V.append((c[a][m] + c[b][m]) / 2 * math.hypot(dx, dy))
    n = NX * NY
    G = csr_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), (n, n))
    return dijkstra(G, directed=False, indices=int(IDX[s[1], s[0]]), return_predecessors=True)


def search(seg, T, words, st=(8.5, 4.75, 0.0), far=0.035, keep=False, steps=500):
    """words False: always to the nearest unknown place. words True: to the place whose surroundings fit best to 'fridge'.
    Returns the metres driven until the fridge is seen (None: never) and the film of the run"""
    G = Grid(CELL, BOX)
    V, C = np.zeros((NY, NX)), np.zeros((NY, NX))
    p, L, film, seen, goal, way = np.array(st, float), 0.0, [], {}, None, []
    for _ in range(steps):
        z = cast(p, ANG, seg, 4.0)
        G.add(p, z, ANG, 4.0)
        E = pts(z, ANG, p)
        now = []
        for n, (x, y, a, b, v) in T.items():
            if ((np.abs(E[:, 0] - x) < a / 2 + 0.12) & (np.abs(E[:, 1] - y) < b / 2 + 0.12)).sum() >= 3:
                seen[n] = 1
                now.append(v)
        val = max(now) if now else 0.30
        free, occ = G.L < -0.2, G.L > 0.2
        d = nd.distance_transform_edt(~occ) * CELL
        zz = np.where(np.isfinite(z), z, 4.0)
        s = np.arange(0, 4.0, 0.08)
        m = s[None] < zz[:, None]
        i = ((p[0] + s[None] * np.cos(ANG + p[2])[:, None])[m] - BOX[0]) / CELL
        j = ((p[1] + s[None] * np.sin(ANG + p[2])[:, None])[m] - BOX[1]) / CELL
        vis = np.zeros((NY, NX), bool)
        vis[np.clip(j.astype(int), 0, NY - 1), np.clip(i.astype(int), 0, NX - 1)] = True
        c = np.where(vis, np.exp(-np.hypot(GX - p[0], GY - p[1]) / 2.5), 0)
        V = np.where(c > 0, (V * C + val * c) / (C + c + 1e-9), V)
        C = np.where(c > 0, np.minimum(C + c, 1.2), C)
        if keep:
            film.append((p.copy(), G.L.copy(), V.copy(), L, goal, list(way), dict(seen)))
        if 'fridge' in seen:
            return L, film, seen
        edge = free & nd.binary_dilation(np.abs(G.L) < 0.2) & (d > 0.25)
        lab, n = nd.label(edge, np.ones((3, 3)))
        si, sj = int((p[0] - BOX[0]) / CELL), int((p[1] - BOX[1]) / CELL)
        ok = free & (d > 0.22)
        ok[sj, si] = True
        D, pr = distances(ok, d, (si, sj))
        D = D.reshape(NY, NX)
        best = None
        for m in range(1, n + 1):
            jj, ii = np.where(lab == m)
            if len(jj) < 4 or not np.isfinite(D[jj, ii]).any():
                continue
            k = np.argmin(D[jj, ii])
            k2 = np.argmin(np.hypot(ii - ii.mean(), jj - jj.mean()))
            k = k2 if np.isfinite(D[jj[k2], ii[k2]]) else k
            cost = D[jj[k], ii[k]] if not words else -V[jj, ii].mean() + far * D[jj[k], ii[k]]
            if best is None or cost < best[0]:
                best = (cost, ii[k], jj[k])
        if best is None:
            return None, film, seen
        q = int(IDX[best[2], best[1]])
        goal = (GX[0, best[1]], GY[best[2], 0])
        way = [q]
        while pr[way[-1]] >= 0:
            way.append(int(pr[way[-1]]))
        way = [(GX[0, w % NX], GY[w // NX, 0]) for w in way[::-1]]
        k = min(4, len(way) - 1)
        if k <= 0:
            G.L[lab == lab[best[2], best[1]]] = -4  # it stands there and still sees nothing new
            G.L[nd.binary_dilation(lab == lab[best[2], best[1]], iterations=2) & (np.abs(G.L) < 0.2)] = -0.25
            continue
        L += sum(math.dist(a, b) for a, b in zip(way[:k], way[1 : k + 1]))
        p = np.array([*way[k], math.atan2(way[k][1] - way[k - 1][1], way[k][0] - way[k - 1][0])])
    return None, film, seen


def shortest(seg, T, st):
    """the shortest way to a place from which the fridge can be seen, with a finished map of the home"""
    occ = np.zeros((NY, NX), bool)
    for a, b in seg:
        for t in np.linspace(0, 1, max(2, int(math.dist(a, b) / 0.04))):
            occ[int((a[1] + (b[1] - a[1]) * t - BOX[1]) / CELL), int((a[0] + (b[0] - a[0]) * t - BOX[0]) / CELL)] = True
    d = nd.distance_transform_edt(~occ) * CELL
    x, y, a, b, _ = T['fridge']
    D, _ = distances(d > 0.22, np.full_like(d, 1.0), (int((st[0] - BOX[0]) / CELL), int((st[1] - BOX[1]) / CELL)))
    D = D.reshape(NY, NX)
    for k in np.argsort(D, axis=None):
        j, i = divmod(int(k), NX)
        if not np.isfinite(D[j, i]):
            return None
        if math.hypot(GX[0, i] - x, GY[j, 0] - y) > 4.5:
            continue
        z = cast((GX[0, i], GY[j, 0], 0), ANG, seg, 4.0)
        E = pts(z, ANG, (GX[0, i], GY[j, 0], 0))
        if ((np.abs(E[:, 0] - x) < a / 2 + 0.12) & (np.abs(E[:, 1] - y) < b / 2 + 0.12)).sum() >= 3:
            return float(D[j, i])


def random_home(r, strange=False):
    """kitchen and dining room are neighbours, everything else is mixed. strange: the fridge stands in any other room"""
    rest = [k for k in ROOMS if k not in ('kitchen', 'dining')]
    order = list(r.permutation(rest))
    row, k = int(r.integers(2)), int(r.integers(4))
    pair = ['kitchen', 'dining'] if r.random() < 0.5 else ['dining', 'kitchen']
    a, b = order[:3], order[3:]
    mixed = a[:k] + pair + a[k:]
    order = mixed + b if row == 0 else b + mixed
    return home(order, str(r.choice(rest)) if strange else None)


def compare(seed):
    r = np.random.default_rng(seed)
    out = []
    for strange in (False, True):
        seg, T = random_home(r, strange)
        st = (float(r.uniform(1, 23)), 4.75, float(r.choice([0, pi])))
        out += [search(seg, T, False, st)[0], search(seg, T, True, st)[0], shortest(seg, T, st)]
    return out


def many(n=200):
    from multiprocessing import Pool

    with Pool(2) as p:
        R = np.array(p.map(compare, range(n)), float)
    J = {}
    m = lambda v: [round(float(x), 1) for x in (np.nanmedian(v), *np.nanpercentile(v, [5, 95]))]
    for name, c in (('normal homes', R[:, :3]), ('strange homes', R[:, 3:])):
        a, b, s = c.T
        J[name] = dict(
            nearest=m(a), words=m(b), mean=[round(float(np.nanmean(a)), 1), round(float(np.nanmean(b)), 1)], shortest=m(s), not_found=[int(np.isnan(a).sum()), int(np.isnan(b).sum())],
            both_found=int((np.isfinite(a) & np.isfinite(b)).sum()), mean_both=[round(float(np.mean(x[np.isfinite(a) & np.isfinite(b)])), 1) for x in (a, b)],
            # more than half a metre of difference
            words_shorter=int((b < a - 0.5).sum()), words_longer=int((b > a + 0.5).sum()), spl=[round(float(np.nanmean(np.where(np.isnan(x), 0, np.minimum(1, s / np.maximum(x, 0.01))))), 2) for x in (a, b)], runs=n,
        )
        J[name]['all'] = [[round(float(x), 1), round(float(y), 1)] for x, y in zip(a, b)]
    return J


if __name__ == '__main__':
    import time

    for s in range(4):
        t = time.time()
        print(s, compare(s), f'{time.time() - t:.1f} s')
