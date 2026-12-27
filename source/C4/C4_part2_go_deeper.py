"""Pictures of the slides "Go deeper" of lecture C4, part 2 (C4.G11 to C4.G25). Numbers: C4_part2_measured.json

    python3 C4/C4_part2_go_deeper.py            all of them
    python3 C4/C4_part2_go_deeper.py matrix     only this one"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_shared_drawing_helpers import *
import C4_part2_numbers as NU
import cv2

do = do_(sys.argv[1:])


def save(name, c):
    a = c if isinstance(c, np.ndarray) else c.arr()
    cv2.imwrite(AS + name, a[..., ::-1])
    print(name, a.shape[1], 'x', a.shape[0])


def ellipse(c, x, y, a, b, ang, fill=None, stroke=INK, w=4, al=0.35):
    """half axes a, b in pixels, turned by ang (radians, counter-clockwise)"""
    P = [(x + a * c_(t) * c_(ang) - b * s_(t) * s_(ang), y - a * c_(t) * s_(ang) - b * s_(t) * c_(ang)) for t in np.linspace(0, 2 * pi, 80)]
    if fill:
        c.line(P, fill, 1, al, close=True, fill=fill)
    c.line(P, stroke, w, 1, close=True)


# FIGURE C4_part2_G11_matrix.png
#        C4.G11, "Take the points out first" | the matrix of the animation in C4.5: six cameras, twelve points, 46 directions
if do('matrix'):
    I, K = np.meshgrid(range(6), range(12), indexing='ij')
    u, z = NU.project(NU.CAMS[I.ravel()], NU.LM[K.ravel()])
    k = (np.abs(u) < 0.95) & (z > 0.2)
    i, j = I.ravel()[k], K.ravel()[k]
    H = np.zeros((18, 18), bool)  # blocks: 6 cameras, 12 points
    for a, b in zip(i, j):
        H[a, a] = H[6 + b, 6 + b] = H[a, 6 + b] = H[6 + b, a] = True
    S = (H[:6, 6:].astype(int) @ H[6:, :6].astype(int)) > 0
    print('filled blocks', H.sum(), 'of', H.size, '| small matrix', S.sum(), 'of', S.size)
    W, HH = 1240, 640
    c = canvas(W, HH, [(0, 716, 'The whole system: 6 cameras, 12 points', ''), (732, 508, 'Without the points', '')])
    s, x0, y0 = 28, 150, 96
    for a in range(18):
        for b in range(18):
            col = SENSE if a < 6 and b < 6 else THINK if a >= 6 and b >= 6 else ACT
            c.rrect(x0 + s * b, y0 + s * a, s - 3, s - 3, 3, fill=col if H[a, b] else (0.89, 0.91, 0.93))
    c.text(x0 - 14, y0 + 3 * s + 8, 'cameras', 28, SENSE, True, 'r')
    c.text(x0 - 14, y0 + 12 * s + 8, 'points', 28, THINK, True, 'r')
    s2, x1, y1 = 56, 830, 150
    for a in range(6):
        for b in range(6):
            c.rrect(x1 + s2 * b, y1 + s2 * a, s2 - 5, s2 - 5, 5, fill=SENSE if S[a, b] else (0.89, 0.91, 0.93))
    c.text(x1 + 3 * s2 - 3, y1 + 6 * s2 + 46, 'cameras only', 30, SENSE, True, 'c')
    c.text(x1 + 3 * s2 - 3, y1 + 6 * s2 + 88, 'small, but almost full', 28, GRY, False, 'c')
    save('C4_part2_G11_matrix.png', c)

# FIGURE C4_part2_G13_graph.png
#        C4.G13, "One graph for eyes and inner ear" | keyframes, landmarks, sums of the inertial sensor
if do('graph'):
    W, H = 1240, 560
    c = canvas(W, H, [(0, W, 'The last five keyframes', '')])
    X = [190 + 215 * i for i in range(5)]
    L = [(270, 116), (470, 96), (690, 120), (900, 98), (1090, 122)]
    see = [(0, 0), (0, 1), (1, 0), (1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (3, 2), (3, 3), (3, 4), (4, 3), (4, 4)]
    y1, y2 = 300, 430
    for a, b in see:
        p, q = (X[a], y1), L[b]
        c.line([p, q], SENSE, 3, 0.8)
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        c.rrect(m[0] - 7, m[1] - 7, 14, 14, 2, fill=SENSE)
    for i in range(4):
        c.line([(X[i], y1), (X[i + 1], y1)], THINK, 5)
        c.line([(X[i], y2), (X[i] + 107, y1)], THINK, 4)
        c.line([(X[i], y2), (X[i + 1], y2)], GRY, 4)
        c.rrect(X[i] + 95, y1 - 13, 26, 26, 3, fill=THINK)
        c.rrect(X[i] + 98, y2 - 9, 18, 18, 3, fill=GRY)
    c.line([(60, y1), (X[0], y1)], INK, 4)
    c.rrect(46, y1 - 13, 26, 26, 3, fill=INK)
    for i, x in enumerate(X):
        c.circ(x, y1, 34, fill=WHITE, stroke=INK, w=4)
        c.text(x, y1 + 10, f'{i+1}', 32, INK, True, 'c')
        c.circ(x, y2, 24, fill=WHITE, stroke=GRY, w=4)
        c.text(x, y2 + 9, 'b', 28, GRY, True, 'c')
    for p in L:
        c.circ(*p, 17, fill=WHITE, stroke=SENSE, w=4)
    y = 520
    for x, col, t in ((40, SENSE, 'a corner in a picture'), (380, THINK, 'sum of the inertial sensor'), (760, INK, 'what is known of older pictures')):
        c.rrect(x, y - 19, 20, 20, 3, fill=col)
        c.text(x + 32, y, t, 28, INK)
    save('C4_part2_G13_graph.png', c)

# FIGURE C4_part2_G17_ellipses.png
#        C4.G17, "What the matrix says, and what is true" | 300 matched pairs of scans in each place
if do('ellipses'):
    r = np.random.default_rng(0)
    W, H = 1240, 560
    names = (('hall', 'Hall'), ('corridor', 'Smooth corridor'), ('corridor with pillars', 'Corridor with pillars'))
    c = canvas(W, H, [(416 * i, 408, t, '') for i, (_, t) in enumerate(names)])
    for i, (name, _) in enumerate(names):
        k, bar, unit = (60, 1, '1 cm') if name == 'hall' else (4.6, 10, '10 cm')  # pixels for one centimetre; the hall is drawn larger
        seg, p = NU.PLACES[name]
        E, S2 = [], []
        for _ in range(300):
            a = np.array([p[0] + r.uniform(-1, 1), p[1] + r.uniform(-0.15, 0.15), r.normal() * 0.03])
            b = comp(a, (0.3, 0, 0))
            A = pts(cast(a, NU.A240, seg, 5.0) + r.normal(size=240) * 0.02, NU.A240)
            B = pts(cast(b, NU.A240, seg, 5.0) + r.normal(size=240) * 0.02, NU.A240)
            z = rel(a, b)
            q = r.uniform(-0.3, 0.3)
            e = icp(B, A, z + [q, 0, 0], 40, dmax=0.6) - z
            E.append(e[:2] * 100)
            N = NU.normals(A)
            S2.append(np.sqrt(np.diag(np.linalg.inv(N.T @ N))) * 2 * 2.0)  # two standard deviations along x and y, 2 cm of noise
        E = np.array(E)
        x, y = 416 * i + 204, 290
        for e in E:
            c.circ(x + np.clip(e[0], -40, 40) * k, y - np.clip(e[1], -30, 30) * k, 4, fill=ACT, a=0.45)
        s = np.median(S2, 0)
        ellipse(c, x, y, s[0] * k, s[1] * k, 0.0, stroke=INK, w=3)
        print(name, 'matrix says 2 sigma', np.round(s, 2), 'measured 2 sigma', np.round(2 * E.std(0), 2))
        c.text(x, 470, f'matrix: ± {s[0]:.1f} cm', 30, INK, True, 'c')
        c.text(x, 512, f'measured: ± {2 * E.std(0)[0]:.1f} cm', 30, ACT, True, 'c')
        c.line([(416 * i + 40, 120), (416 * i + 40 + bar * k, 120)], GRY, 4)
        c.text(416 * i + 40 + bar * k + 12, 130, unit, 27, GRY)
    save('C4_part2_G17_ellipses.png', c)

# FIGURE C4_part2_G24_frames.png
#        C4.G24, "The same uncertainty, two frames" | robot looks along y of the map: 20 cm along its way, 5 cm to the side
if do('frames'):
    W, H = 1240, 560
    c = canvas(W, H, [(0, 612, 'Written in the frame of the robot', ''), (628, 612, 'Written in the frame of the map', '')])
    for i in (0, 1):
        x, y = 628 * i + 330, 300
        ellipse(c, x, y, 40, 160, 0, fill=ACT, stroke=ACT)
        c.circ(x, y, 26, fill=INK)
        c.circ(x, y - 13, 8, fill=ACT)
        ox, oy = (x, y) if i == 0 else (628 + 90, 470)
        a = pi / 2 if i == 0 else 0
        for t, n in ((a, 'x'), (a + pi / 2, 'y')):
            L = 120
            e = (ox + L * c_(t), oy - L * s_(t))
            c.arrow(ox, oy, *e, SENSE if n == 'x' else THINK, 5, 18)
            c.text(e[0] + (16 if i or n == 'x' else -34), e[1] + (-6 if n == 'y' or i == 0 else 34), n, 32, SENSE if n == 'x' else THINK, True)
        c.text(628 * i + 30, 536, 'x: 20 cm    y: 5 cm' if i == 0 else 'x: 5 cm    y: 20 cm', 32, INK, True)
    save('C4_part2_G24_frames.png', c)
