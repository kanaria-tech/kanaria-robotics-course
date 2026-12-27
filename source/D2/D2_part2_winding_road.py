"""A small robot on a winding road (numba). 16 pixels of a camera row -> turn rate. The teacher knows the exact place."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np, numba as nb, math
from scipy import ndimage

th = np.linspace(0, 2 * np.pi, 2001)[:-1]
_r = 1.55 + 0.33 * np.sin(3 * th + 0.4) + 0.16 * np.sin(5 * th + 1.0)
CX, CY = 1.35 * _r * np.cos(th), _r * np.sin(th)


def resample(x, y, n=2000):
    X = np.append(x, x[0])
    Y = np.append(y, y[0])
    s = np.r_[0, np.cumsum(np.hypot(np.diff(X), np.diff(Y)))]
    u = np.linspace(0, s[-1], n + 1)[:-1]
    return np.interp(u, s, X), np.interp(u, s, Y), s[-1]


CX, CY, LEN = resample(CX, CY)
N = len(CX)
HD = np.arctan2(np.roll(CY, -1) - np.roll(CY, 1), np.roll(CX, -1) - np.roll(CX, 1))
W = 0.17  # half width of the road in m
RES = 0.01
X0, Y0 = -3.2, -2.7
GX, GY = 640, 540
V = 0.6
DT = 0.05
_g = np.ones((GY, GX))
_iy, _ix = ((CY - Y0) / RES).astype(int), ((CX - X0) / RES).astype(int)
_g[_iy, _ix] = 0
_d, _i = ndimage.distance_transform_edt(_g, return_indices=True)
DM = (_d * RES).astype(np.float64)
_id = np.zeros((GY, GX), np.int64)
_id[_iy, _ix] = np.arange(N)
NEAR = _id[_i[0], _i[1]]


@nb.njit(cache=True)
def look(x, y, h, DM):  # 16 ground points 0.31 m ahead, 0.74 m wide, as the camera row of the exercise: 1 = road, 0 = grass
    o = np.zeros(16)
    for i in range(16):
        l = (i - 7.5) / 16 * 0.74
        a = 0.31
        px = x + a * math.cos(h) - l * math.sin(h)
        py = y + a * math.sin(h) + l * math.cos(h)
        c = int((px - X0) / RES)
        r = int((py - Y0) / RES)
        d = DM[r, c] if 0 <= c < GX and 0 <= r < GY else 9.0
        o[i] = 1 / (1 + math.exp((d - W) / 0.012))
    return o


@nb.njit(cache=True)
def teacher(x, y, h, NEAR, CX, CY):
    c = min(max(int((x - X0) / RES), 0), GX - 1)
    r = min(max(int((y - Y0) / RES), 0), GY - 1)
    k = (NEAR[r, c] + int(0.30 / LEN * N)) % N
    a = math.atan2(CY[k] - y, CX[k] - x) - h
    a = (a + math.pi) % (2 * math.pi) - math.pi
    return max(-3.5, min(3.5, 2 * V * math.sin(a) / 0.30 if abs(a) < 1.57 else 3.5 * np.sign(a)))


@nb.njit(cache=True)
def knn(o, OB, AC, n, K):  # average of the K most similar pictures
    b = np.full(K, 1e9)
    v = np.zeros(K)
    for i in range(n):
        s = 0.0
        for j in range(16):
            s += (o[j] - OB[i, j]) ** 2
            if s >= b[K - 1]:
                break
        if s < b[K - 1]:
            m = K - 1
            while m > 0 and b[m - 1] > s:
                b[m] = b[m - 1]
                v[m] = v[m - 1]
                m -= 1
            b[m] = s
            v[m] = AC[i]
    return v.sum() / K


@nb.njit(cache=True)
def drive(seed, mode, OB, AC, n, K, T, kick, noise, DM, NEAR, CX, CY, HD, start):
    """mode 0 teacher drives, 1 learner drives. returns track, observations, teacher answers, first time off the road"""
    np.random.seed(seed)
    k = start
    x, y, h = CX[k], CY[k], HD[k]
    tr = np.zeros((T, 5))
    O = np.zeros((T, 16))
    A = np.zeros(T)
    off = -1
    nz = 0.0
    u = 0.0
    for t in range(T):
        if kick > 0 and t % 60 == 40:  # somebody turns the car; then 50 ms pass before the next picture, as in Webots
            h += kick * (1 if np.random.random() < 0.5 else -1) * (0.8 + 0.4 * np.random.random())
            h += u * DT
            x += V * DT * math.cos(h)
            y += V * DT * math.sin(h)
        o = look(x, y, h, DM)
        a = teacher(x, y, h, NEAR, CX, CY)
        O[t] = o
        A[t] = a
        u = a if mode == 0 else knn(o, OB, AC, n, K)
        nz = 0.8 * nz + noise * np.random.normal() if noise > 0 else 0.0
        u = max(-3.5, min(3.5, u + nz))
        h += u * DT
        x += V * DT * math.cos(h)
        y += V * DT * math.sin(h)
        c = int((x - X0) / RES)
        r = int((y - Y0) / RES)
        d = DM[r, c] if 0 <= c < GX and 0 <= r < GY else 9.0
        tr[t] = (x, y, h, d, u)
        if d > W and off < 0:
            off = t
        if d > W + 0.25:
            return tr[: t + 1], O[: t + 1], A[: t + 1], off
    return tr, O, A, off


G = (DM, NEAR, CX, CY, HD)
Z = np.zeros((1, 16)), np.zeros(1), 1


def demo(seed, T, noise=0.0, kick=0.0, start=0):
    return drive(seed, 0, *Z, 1, T, kick, noise, *G, start)


def test(OB, AC, K=3, kick=0.6, n=40, T=400, seed=1000):
    r = [drive(seed + i, 1, OB, AC, len(AC), K, T, kick, 0.0, *G, int(i * N / n))[3] for i in range(n)]
    return sum(q < 0 for q in r), r


LAP = int(LEN / V / DT)
if __name__ == '__main__':
    print('length', round(LEN, 2), 'lap', round(LAP * DT, 1), 's, steps', LAP, 'min radius', round(1 / np.abs(np.gradient(np.unwrap(HD)) / (LEN / N)).max(), 2))
    tr, O, A, off = demo(1, 3 * LAP)
    print('teacher max distance', tr[:, 3].max(), off, 'max turn', np.abs(A).max())
    for k in (0.3, 0.45, 0.6, 0.8):
        print('teacher with kick', k, sum(demo(i, 400, 0.0, k)[3] < 0 for i in range(20)), 'of 20')
    for laps in (1, 3):
        tr, O, A, off = demo(1, laps * LAP)
        for K in (1, 3):
            print('clean demos laps', laps, 'K', K, {k: test(O, A, K, k)[0] for k in (0.0, 0.3, 0.45, 0.6)}, 'of 40')
        tr, O, A, off = demo(1, laps * LAP, 0.5)
        print('disturbed teacher', {k: test(O, A, 3, k)[0] for k in (0.0, 0.3, 0.45, 0.6)}, 'off', off)
    tr, O, A, off = demo(1, LAP)
    OB, AC = O, A
    res = [test(OB, AC)[0]]
    for r in range(8):
        for q in range(2):
            tr, O, A, off = drive(50 + 10 * r + q, 1, OB, AC, len(AC), 3, 200, 0.45, 0.0, *G, int((r * 2 + q) * N / 16))
            OB = np.vstack([OB, O])
            AC = np.r_[AC, A]
        res.append(test(OB, AC)[0])
    print('dagger', res, len(AC))
