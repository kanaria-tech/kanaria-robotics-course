import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

# plain Python copy of the exercise, to tune the numbers without Webots
import math, random, sys

N = 12
RC = 85.0
DT = 0.02
TOP = 6.0
SAFE = 25.0
LIT = 4.0
HOLD = 6
NOISE = 0.4
DOWN = 3.0


def wicks(t, sp):
    a = math.radians(sp) * t
    return [(RC * math.cos(a + 2 * math.pi * i / N), RC * math.sin(a + 2 * math.pi * i / N)) for i in range(N)]


def expert(p, lit, W):
    left = [i for i in range(N) if not lit[i]]
    if not left:
        return (0, 0, min(TOP, SAFE - p[2]))
    c = W[left[0]]
    dx, dy = c[0] - p[0], c[1] - p[1]
    d = math.hypot(dx, dy)
    gz = 0.0 if d < DOWN else SAFE
    if d > 12 and p[2] < SAFE - 8:
        dx = dy = 0
    v = [dx * 0.3, dy * 0.3, (gz - p[2]) * 0.3]
    m = max(abs(q) for q in v[:2])
    k = TOP / max(m, TOP)
    v[0] *= k
    v[1] *= k
    v[2] = max(-TOP, min(TOP, v[2]))
    return tuple(v)


def model(p, lit, W, n, held=0):
    p = list(p)
    lit = list(lit)
    out = []
    for _ in range(n):
        v = expert(p, lit, W)
        out.append(v)
        p = [a + b for a, b in zip(p, v)]
        for i in range(N):
            if not lit[i] and i == lit.index(False):
                held = held + 1 if math.hypot(W[i][0] - p[0], W[i][1] - p[1]) < LIT and p[2] < 3 else 0
                if held >= HOLD:
                    lit[i] = True
                    held = 0
                break
    return out


def dct(x):
    n = len(x)
    return [math.sqrt((1 if k == 0 else 2) / n) * sum(v * math.cos(math.pi * (i + 0.5) * k / n) for i, v in enumerate(x)) for k in range(n)]


def idct(c):
    n = len(c)
    return [sum(math.sqrt((1 if k == 0 else 2) / n) * c[k] * math.cos(math.pi * (i + 0.5) * k / n) for k in range(n)) for i in range(n)]


def run(out='bins', bins=256, chunk=50, largest=6.0, tok=0.0, speed=0.0, step=1.0, limit=60, flowt=0.073, seed=1, use=None):
    r = random.Random(seed)
    t = 0.0
    p = [0.0, 0.0, 40.0]
    lit = [False] * N
    miss = 0
    low = False
    ntok = 0
    looks = 0
    think = 0.0
    held = 0
    got = False
    while not all(lit) and t < limit:
        W = wicks(t, speed)
        ch = model([v + r.gauss(0, NOISE) for v in p], lit, W, chunk, held)
        looks += 1
        if out == 'bins':
            q = lambda v: (min(bins - 1, int((max(-largest, min(largest, v)) + largest) / (2 * largest) * bins)) + 0.5) / bins * 2 * largest - largest
            ch = [tuple(q(v) for v in m) for m in ch]
            n = 3 * len(ch)
        elif out == 'compressed':
            ax = [[round(c / step) for c in dct([m[a] for m in ch])] for a in range(3)]
            n = sum(1 for a in ax for c in a if c) + 3
            ax = [idct([c * step for c in a]) for a in ax]
            ch = list(zip(*ax))
        else:
            ch = [tuple(v + r.gauss(0, 0.05) for v in m) for m in ch]
            n = 0
        s = n * tok if out != 'flow' else flowt * (tok > 0)
        ntok += n
        think += s
        t += s
        for m in ch[: use or len(ch)]:
            p = [a + b for a, b in zip(p, m)]
            p[2] = max(-6, p[2])
            t += DT
            W = wicks(t, speed)
            hit = False
            j = lit.index(False)
            near = math.hypot(W[j][0] - p[0], W[j][1] - p[1]) < LIT and p[2] < 3
            held = held + 1 if near else 0
            if held >= HOLD:
                lit[j] = True
                held = 0
                got = True
            if p[2] < 3 and not low:
                low = True
                got = got
            elif p[2] > 10:
                if low and not got:
                    miss += 1
                low = False
                got = False
            if all(lit) or t >= limit:
                break
    return sum(lit), round(t, 1), miss, looks, ntok, round(think, 1)


def avg(n=6, **k):
    R = [run(seed=i, **k) for i in range(n)]
    return tuple(round(sum(q) / n, 1) for q in zip(*R))


if __name__ == '__main__':
    print('lit, time, misses, looks, tokens, thinking')
    for b in (4, 8, 16, 32, 64, 128, 256, 1024):
        print('bins', b, [avg(bins=b, chunk=c)[:4] for c in (1, 10, 25, 50)])
    print('largest')
    [print(L, avg(largest=L)) for L in (3, 6, 12, 30, 60, 120)]
    for c in (1, 2, 5, 10, 25, 50):
        print(
            'token time .02 chunk',
            c,
            avg(chunk=c, tok=0.02),
            'compressed',
            avg(out='compressed', step=0.5, chunk=c, tok=0.02),
            'flow',
            avg(out='flow', chunk=c, tok=0.02),
        )
    for st in (0.1, 0.2, 0.5, 1, 2, 4):
        print('step', st, avg(out='compressed', step=st, tok=0.02))
    for sp in (2, 4, 6, 8, 12):
        print('turn', sp, [avg(out='flow', chunk=c, tok=0.02, speed=sp)[:4] for c in (1, 5, 10, 25, 50)])
