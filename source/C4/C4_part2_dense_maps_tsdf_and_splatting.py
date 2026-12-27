import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_shared_drawing_helpers import *
import cv2, json, subprocess
from scipy.ndimage import distance_transform_edt as edt
from C4_part1_pictures_map_types import fpoly

do = do_(sys.argv[1:])


def div(v, a=(228, 87, 46), b=(91, 81, 184)):
    """-1..1 -> violet white orange"""
    v = np.clip(v, -1, 1)[..., None]
    w = np.array([255, 255, 255.0])
    return np.where(v > 0, w * (1 - v) + np.array(a) * v, w * (1 + v) - np.array(b) * v)


if do('gsfit'):
    from C4_shared_museum_scene import Mus

    M = Mus(960, 600, 46, 1)
    a = M.cam((4.3, 3.0, 2.02), 1.45, -0.02).rgb()
    cv2.imwrite('/tmp/robotics/C4/gs_t.png', a[..., ::-1])
    s = cv2.resize(a, (240, 150), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    s.tofile('/tmp/robotics/C4/gs.raw')
    subprocess.run(['gcc', '-O3', '-march=native', '-o', '/tmp/robotics/C4/gs', 'C4/C4_part2_gaussian_splatting.c', '-lm'], check=True)
    print(
        subprocess.run(
            ['nice', '/tmp/robotics/C4/gs', '/tmp/robotics/C4/gs.raw', '240', '150', '/tmp/robotics/C4/gs.bin'], capture_output=True, text=True
        ).stdout
    )


def gsread():
    b = open('/tmp/robotics/C4/gs.bin', 'rb').read()
    o = 0
    R = []
    while o < len(b):
        it, N = np.frombuffer(b, np.int32, 2, o)
        l = np.frombuffer(b, np.float32, 1, o + 8)[0]
        R.append((int(it), int(N), float(l), np.frombuffer(b, np.float32, N * 9, o + 12).reshape(N, 9).copy()))
        o += 12 + N * 36
    return R


def gsrender(p, W, H, k):
    C_ = np.zeros((H, W, 3), np.float32)
    T_ = np.ones((H, W), np.float32)
    for g in p:
        x0_, y0_ = (g[0] + 0.5) * k - 0.5, (g[1] + 0.5) * k - 0.5
        sx, sy = math.exp(g[2]) * k, math.exp(g[3]) * k
        s = 3 * max(sx, sy)
        a0, a1, b0, b1 = max(0, int(x0_ - s)), min(W, int(x0_ + s) + 1), max(0, int(y0_ - s)), min(H, int(y0_ + s) + 1)
        if a1 <= a0 or b1 <= b0:
            continue
        X, Y = np.meshgrid(np.arange(a0, a1) - x0_, np.arange(b0, b1) - y0_)
        c, s_g = math.cos(g[4]), math.sin(g[4])
        e = (c * X + s_g * Y) / sx
        f = (-s_g * X + c * Y) / sy
        w = np.exp(-0.5 * (e * e + f * f)) / (1 + math.exp(-g[8]))
        t = T_[b0:b1, a0:a1]
        C_[b0:b1, a0:a1] += (t * w)[..., None] * g[5:8]
        T_[b0:b1, a0:a1] = t * (1 - w)
    return np.clip((C_ + T_[..., None] * 0.5) * 255, 0, 255).astype(np.uint8)


# FIGURE C4_part2_topic7_blobs.gif
#        C4, part 2 | topic C4.7 Dense and neural maps
#        only this one: python3 C4/C4_part2_dense_maps_tsdf_and_splatting.py gs
if do('gs'):
    R = gsread()
    W, H = 1240, 512
    w, h = 600, 375
    sel = [
        0,
        1,
        2,
        3,
        4,
        6,
        8,
        10,
        12,
        14,
        16,
        18,
        20,
        22,
        24,
        26,
        28,
        30,
        33,
        36,
        40,
        45,
        46,
        47,
        49,
        52,
        56,
        60,
        66,
        70,
        71,
        72,
        74,
        77,
        81,
        86,
        92,
        100,
        110,
        120,
        130,
    ]
    fr = []
    for i in sel:
        it, N, l, p = R[min(i, len(R) - 1)]
        im = gsrender(p, w, h, 2.5)
        c = Cv(W, H)
        panel(c, 0, 616, H, 'What the camera would see', '')
        panel(c, 624, 616, H, 'The soft blobs behind it', '')
        a = c.arr()
        a[62 : 62 + h, 8 : 8 + w] = im
        c = from_arr(a)
        c.c.save()
        c.c.rectangle(632, 62, w, h)
        c.c.clip()
        c.rrect(632, 62, w, h, 2, fill=WHITE)
        for g in p[::-1]:
            k = c.c
            k.save()
            k.translate(632 + (g[0] + 0.5) * 2.5, 62 + (g[1] + 0.5) * 2.5)
            k.rotate(g[4])
            k.scale(math.exp(g[2]) * 2.5 * 1.1, math.exp(g[3]) * 2.5 * 1.1)
            k.new_path()
            k.arc(0, 0, 1, 0, 2 * pi)
            k.restore()
            c.col(tuple(np.clip(g[5:8], 0, 1)), 0.75 / (1 + math.exp(-g[8])) + 0.1)
            k.fill_preserve()
            c.col(INK, 0.35)
            k.set_line_width(1)
            k.stroke()
        c.c.restore()
        c.text(20, H - 22, f'step {it}', 32, GRY)
        c.text(596, H - 22, f'error {100*math.sqrt(l):.1f}%', 34, ACT if l > 0.005 else GRN, True, 'r')
        c.text(1220, H - 22, f'{N:,} blobs', 34, THINK, True, 'r')
        fr += [c.arr()]
    print(R[-1][:3], 100 * math.sqrt(R[-1][2]))
    write_gif(fr, GIF + 'C4_part2_topic7_blobs.gif', 6, 80, dither='none', hold_last=14)

# FIGURE C4_part2_topic7_cubes.gif
#        C4, part 2 | topic C4.7 Dense and neural maps
#        only this one: python3 C4/C4_part2_dense_maps_tsdf_and_splatting.py tsdf
if do('tsdf'):
    seg = rect(0, 0, 6, 4) + rbox(3.9, 1.5, 1.1, 1.1, 0.5) + poly(1.3, 2.9, 0.45, 18)
    cell = 0.05
    box = (-0.3, -0.3, 6.3, 4.3)
    nx, ny = int(6.6 / cell), int(4.6 / cell)
    X_, Y_ = np.meshgrid(box[0] + (np.arange(nx) + 0.5) * cell, box[1] + (np.arange(ny) + 0.5) * cell)
    D = np.zeros((ny, nx))
    Wt = np.zeros((ny, nx))
    mu = 0.20
    r = np.random.default_rng(1)
    fr = []
    err = []
    V = View(17, 64, 820, box)
    n = 36
    ang = np.radians(np.linspace(-38, 38, 110))
    W, H = 1240, 64 + V.h + 18

    def dist(p):
        return min(
            np.linalg.norm(
                np.array(p)
                - np.array(a)
                - np.clip(np.dot(np.array(p) - a, np.array(b) - a) / np.dot(np.array(b) - a, np.array(b) - a), 0, 1) * (np.array(b) - a)
            )
            for a, b in seg
        )

    for k in range(n):
        a = 2 * pi * k / n
        p = (2.5 + 0.55 * c_(a), 1.85 + 0.45 * s_(a), a + 0.5 + 0.0 * k)
        z = cast(p, ang, seg, 8.0)
        zz = z * (1 + r.normal(size=len(z)) * 0.022)
        dx, dy = X_ - p[0], Y_ - p[1]
        rr = np.hypot(dx, dy)
        th = (np.arctan2(dy, dx) - p[2] + pi) % (2 * pi) - pi
        i = np.round((th - ang[0]) / (ang[1] - ang[0])).astype(int)
        ok = (i >= 0) & (i < len(ang))
        zi = zz[np.clip(i, 0, len(ang) - 1)]
        sd = zi - rr
        ok &= (sd > -mu) & (zi == zi)
        f = np.clip(sd / mu, -1, 1)
        D = np.where(ok, (D * Wt + f) / (Wt + 1), D)
        Wt = np.where(ok, np.minimum(Wt + 1, 50), Wt)
        im = div(np.where(Wt > 0, D, 0))
        im[Wt == 0] = (214, 220, 226)
        big_ = cv2.resize(im[::-1].astype(np.uint8), (820, V.h), interpolation=cv2.INTER_CUBIC)
        c = canvas(W, H, [(0, 854, 'Every cube stores: how far is the wall?', ''), (870, 370, 'Zero is the wall', '')])
        q = c.arr()
        q[64 : 64 + V.h, 17 : 17 + 820] = big_
        d2 = np.where(Wt > 0, D, np.nan)
        dd = cv2.resize(np.where(Wt > 0, D, 1.0)[::-1], (820, V.h), interpolation=cv2.INTER_LINEAR)
        ww = cv2.resize((Wt > 0).astype(np.float32)[::-1], (820, V.h))
        edge = (np.abs(dd) < 0.09) & (ww > 0.95) & (np.hypot(*np.gradient(dd)) > 0.004)
        q[64 : 64 + V.h, 17 : 17 + 820][edge] = (23, 33, 43)
        c = from_arr(q)
        fpoly(c, [V(p)] + [V((p[0] + u * c_(p[2] + t), p[1] + u * s_(p[2] + t))) for u, t in zip(z[::4], ang[::4])], SENSE, 0.14)
        bot(c, V, p, 0.16)
        # surface error: zero crossings along x and y
        S = []
        for A_, ax in ((D, 1), (D, 0)):
            a_, b_ = (A_[:, :-1], A_[:, 1:]) if ax else (A_[:-1], A_[1:])
            wa, wb = (Wt[:, :-1], Wt[:, 1:]) if ax else (Wt[:-1], Wt[1:])
            m = (a_ * b_ < 0) & (np.abs(a_) < 0.9) & (np.abs(b_) < 0.9) & (wa > 0) & (wb > 0)
            J_, I_ = np.where(m)
            t = a_[m] / (a_[m] - b_[m])
            S += [(X_[j, i] + (t_ * cell if ax else 0), Y_[j, i] + (0 if ax else t_ * cell)) for j, i, t_ in zip(J_, I_, t)]
        S = [S[i] for i in r.permutation(len(S))[:260]]
        e = np.mean([dist(s) for s in S]) * 100 if S else 9
        err.append(e)
        for t, (col, u, v) in enumerate(
            (((228, 87, 46), 'in front of it', 'up to +20 cm'), ((255, 255, 255), 'zero: the wall', ''), ((91, 81, 184), 'behind it', 'down to −20 cm'))
        ):
            y = 112 + 58 * t
            c.rrect(894, y - 24, 46, 36, 6, fill=tuple(x / 255 for x in col), stroke=INK if t == 1 else None, lw=3)
            c.text(954, y + 4, u, 29, INK, True)
            c.text(1218, y + 4, v, 25, GRY, False, 'r') if 0 else None
        c.text(894, 306, f'{k+1} pictures', 32, INK, True)
        c.text(894, 344, 'error of the wall', 28, GRY)
        c.text(894, 400, f'{e:.1f} cm', 50, GRN if e < 1.5 else ACT, True)
        x0, y0, w_, h_ = 900, H - 40, 310, 150
        c.line([(x0, y0 - h_), (x0, y0), (x0 + w_, y0)], LINE, 3)
        g = lambda i, v: (x0 + w_ * i / (n - 1), y0 - h_ * min(1, v / 4))
        c.line([g(i, v) for i, v in enumerate(err)] + ([g(k, e)] if k == 0 else []), ACT, 5)
        c.circ(*g(k, e), 7, fill=ACT)
        fr.append(c.arr())
    print('error', [round(e, 2) for e in err][::5], err[-1])
    write_gif(fr, GIF + 'C4_part2_topic7_cubes.gif', 7, 200, dither='none', hold_last=14)

# FIGURE C4_part2_topic7_free_space.gif
#        C4, part 2 | topic C4.7 Dense and neural maps
#        only this one: python3 C4/C4_part2_dense_maps_tsdf_and_splatting.py esdf
if do('esdf'):
    from C4_part1_animations_localisation import true_grid, ccol

    G = true_grid(0.05)
    occ = G.L > 0
    d = edt(~occ) * 0.05
    T = path()
    W, H = 1240, 640
    V = View(17, 64, 852)
    seen = G.L < -0.2
    fr = []
    c = canvas(W, H, [(0, 884, 'Every square stores: how far to the nearest thing?', ''), (900, 340, 'One look-up', '')])
    a = c.arr()
    i0, i1, j0, j1 = crop(G)
    u = np.clip(d / 2.0, 0, 1)[..., None]
    st = np.array([[228, 87, 46], [246, 190, 110], [214, 236, 237], [60, 160, 165], [11, 95, 110]], float)
    q = np.clip(d / 2.2, 0, 1) * 3.999
    k = q.astype(int)
    t = (q - k)[..., None]
    im = st[k] * (1 - t) + st[k + 1] * t
    iso = (np.abs((d / 0.5) % 1 - 0.5) > 0.46) & (d > 0.2)
    im[iso] = im[iso] * 0.8
    im[~(seen | occ)] = (214, 220, 226)
    im[occ] = (23, 33, 43)
    im = im[::-1][j0:j1, i0:i1].astype(np.uint8)
    a[64 : 64 + V.h, 17 : 17 + 852] = cv2.resize(im, (852, V.h), interpolation=cv2.INTER_AREA)
    N = 60
    for k in range(N):
        p = T[int(k / N * (len(T) - 1))].copy()
        p[1] += 0.55 * s_(6 * pi * k / N)
        p[0] += 0.35 * s_(4 * pi * k / N)
        i, j = int((p[0] - G.b[0]) / 0.05), int((p[1] - G.b[1]) / 0.05)
        v = d[j, i]
        c = from_arr(a.copy())
        x, y = V(p)
        c.circ(x, y, v * V.k, fill=WHITE, a=0.35)
        c.circ(x, y, v * V.k, stroke=INK, w=4)
        bot(c, V, p, 0.22)
        c.text(924, 116, 'nearest thing', 28, GRY)
        c.text(924, 180, f'{v:.2f} m', 58, ACT if v < 0.5 else GRN, True)
        [c.text(924, 250 + 38 * q, t, 29, INK) for q, t in enumerate(('This circle is free.', 'No search, no list', 'of obstacles: read', 'one number.'))]
        [c.text(924, 430 + 38 * q, t, 29, GRY) for q, t in enumerate(('The slope of the', 'colours shows the', 'way out.'))]
        fr.append(c.arr())
    write_gif(fr, GIF + 'C4_part2_topic7_free_space.gif', 10, 128, dither='none')
