import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from room import *

do = do_(sys.argv[1:])


def sat(c, p, col=INK, s=1.0, lab=None):
    x, y = p
    c.rrect(x - 13 * s, y - 13 * s, 26 * s, 26 * s, 5, fill=col)
    [c.rrect(x + sg * (34 * s) - 19 * s, y - 9 * s, 38 * s, 18 * s, 3, fill=THINK) for sg in (-1, 1)]
    if lab:
        c.text(x, y - 26 * s, lab, 29, INK, True, 'c')


# FIGURE A3_part1_topic8_circles.gif
#        A3, part 1, "Satellites send the time, the phone calculates the place" | topic A3.8 Absolute position
#        only this one: python3 A3/A3_part1_animations_gnss_and_uwb.py gnss
if do('gnss'):
    W, H = 1240, 640
    S = [np.array(v, float) for v in ((170, 330), (560, 130), (700, 490))]
    Rv = np.array((430, 380.0))
    d0 = [np.hypot(*(s - Rv)) for s in S]
    e01 = S[1] - S[0]  # the second place where the first two circles cross: the mirror image of Rv
    mir = S[0] + 2 * ((Rv - S[0]) @ e01) / (e01 @ e01) * e01 - (Rv - S[0])
    print('gnss: second crossing', mir.round(2), 'distances', [round(float(np.hypot(*(s - mir))), 1) for s in S[:2]], [round(float(v), 1) for v in d0[:2]])
    fr = []
    seq = []

    def sc(r, t1, t2, pts, clock, q=1, tri=False):
        c = Cv(W, H)
        panel(c, 0, 840, H, 'A flat world with three satellites')
        k = c.c
        k.save()
        k.rectangle(3, 70, 834, 566)
        k.clip()
        for s, rr, col in zip(S, r, (SENSE, ACT, THINK)):
            if rr > 0:
                c.circ(*s, rr, stroke=col, w=5)
        for s, rr in zip(S, r):
            if rr > 0:
                sat(c, s)
        for p in pts:
            c.circ(*p, 15, fill=AMB, stroke=INK, w=4)
        k.restore()
        c.rrect(861, 1, 378, H - 2, 18, fill=LT)
        for i, t in enumerate(t1):
            c.text(882, 60 + 44 * i, t, 36, INK, True)
        for i, t in enumerate(t2):
            c.text(882, 230 + 38 * i, t, 30, GRY)
        c.text(882, 500, 'clock error', 30, GRY)
        c.text(882, 566, clock[0], 52, clock[1], True)
        return c.arr()

    g0 = ('0 ns', GRN)
    hold = lambda a, n: fr.extend([a] * n)
    E = 62
    ns = lambda e: (f'+{e/E*100:.0f} ns', ACT)
    last = sc(
        d0, ['All circles meet.', 'Position and', 'time are known.'], ['The receiver changed its', 'clock until the circles', 'met in one point.'], [Rv], g0
    )
    for i in range(12):
        hold(
            sc(
                [d0[0] * ease((i + 1) / 12), 0, 0],
                ['One distance:', 'somewhere on', 'this circle'],
                ['The signal needed a', 'certain time. Time × speed', 'of light = distance.'],
                [],
                g0,
            ),
            1,
        )
    hold(fr[-1], 12)
    for i in range(12):
        hold(
            sc(
                [d0[0], d0[1] * ease((i + 1) / 12), 0],
                ['Two distances:', 'two possible', 'places'],
                ['Both circles cross', 'two times.'],
                [Rv, mir] if i == 11 else [],
                g0,
            ),
            1,
        )
    hold(fr[-1], 14)
    for i in range(12):
        hold(
            sc(
                [d0[0], d0[1], d0[2] * ease((i + 1) / 12)],
                ['Three distances:', 'one place'],
                ['This works if all clocks', 'are right. The one in the', 'receiver is not.'],
                [Rv] if i == 11 else [],
                g0,
            ),
            1,
        )
    hold(fr[-1], 16)
    for i in range(10):
        e = E * ease((i + 1) / 10)
        hold(
            sc(
                [d + e for d in d0],
                ['The clock is ahead:', 'all distances', 'are too long'],
                ['100 ns ahead = 30 m too', 'far, the same amount for', 'every satellite.'],
                [],
                ns(e),
            ),
            1,
        )
    hold(fr[-1], 18)
    for i in range(14):
        e = E * (1 - ease((i + 1) / 14))
        hold(
            sc(
                [d + e for d in d0],
                ['Turn the clock', 'back until all', 'circles meet'],
                ['The clock is one unknown', 'more, so we need one', 'satellite more.'],
                [Rv] if i == 13 else [],
                ns(e) if e > 0.5 else g0,
            ),
            1,
        )
    write_gif([last] * 22 + fr, GIF + 'A3_part1_topic8_circles.gif', 12, 64, dither='none')

# FIGURE A3_part1_slide43_topic8_dopfig.png
#        A3, part 1, "It matters where the satellites stand" | topic A3.8 Absolute position
#        only this one: python3 A3/A3_part1_animations_gnss_and_uwb.py dopfig
if do('dopfig'):
    W, H = 1100, 470
    c = Cv(W, H)
    for i, (t1, t2, a, b, col) in enumerate(
        (
            ('Satellites far apart', 'small area: good', (-0.75, -0.75), (0.8, -0.75), GRN),
            ('Satellites close together', 'long area: bad', (-0.24, -0.97), (0.10, -0.99), ACT),
        )
    ):
        x = i * 560
        panel(c, x, 540, H, t1, t2, INK)
        o = np.array((x + 270, 300))
        k = c.c
        k.save()
        k.rectangle(x + 4, 96, 532, 370)
        k.clip()
        M = []
        yy, xx = np.mgrid[0:H, 0:W]
        for v, cc in ((a, SENSE), (b, THINK)):
            v = np.array(v) / np.hypot(*v)
            R = 900
            s = o + v * R
            c.circ(*s, R, stroke=cc, w=44, a=0.30) if 0 else None
            k.new_sub_path()
            k.arc(s[0], s[1], R, 0, 2 * pi)
            c.col(cc, 0.28)
            k.set_line_width(44)
            k.stroke()
            M.append(np.abs(np.hypot(xx - s[0], yy - s[1]) - R) < 22)
        both = (M[0] & M[1] & (xx > x + 4) & (xx < x + 536) & (yy > 96) & (yy < 466)).astype(np.uint8)
        cn = max(cv2.findContours(both, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0]
        poly(c, [tuple(p) for p in cn], col, 0.85)
        k.restore()
        c.circ(*o, 9, fill=INK)
    a = c.arr()
    cv2.imwrite(AS + 'A3_part1_slide43_topic8_dopfig.png', a[..., ::-1])

# FIGURE A3_part1_slide45_topic8_uwb.gif
#        A3, part 1, "Indoors: hang your own satellites on the walls" | topic A3.8 Absolute position
#        only this one: python3 A3/A3_part1_animations_gnss_and_uwb.py uwb
if do('uwb'):
    W, H = 1240, 640
    fr = []
    N = 140
    r = np.random.default_rng(3)
    A = [(0, 0), (8, 0), (8, 5), (0, 5)]
    est = []
    for f in range(N):
        c = Cv(W, H)
        panel(c, 0, 560, H, 'Question and answer', 'no common clock needed')
        u = (f % 70) / 70
        xa, xb = 90, 470
        c.line([(xa, 150), (xa, 470)], LINE, 5)
        c.line([(xb, 150), (xb, 470)], LINE, 5)
        c.text(xa - 40, 132, 'robot', 30, SENSE, True)
        c.text(xb + 44, 132, 'anchor', 30, THINK, True, 'r')
        y = lambda t: 160 + 300 * t
        tt = min(1, u / 0.8)
        P = [(xa, y(0.05)), (xb, y(0.28)), (xb, y(0.70)), (xa, y(0.93))]

        def part(p, q, t0, t1, col):
            z = np.clip((tt - t0) / (t1 - t0), 0, 1)
            if z > 0:
                e = (p[0] + (q[0] - p[0]) * z, p[1] + (q[1] - p[1]) * z)
                c.line([p, e], col, 6)
                c.circ(*e, 11, fill=col)

        part(P[0], P[1], 0.05, 0.28, SENSE)
        part(P[2], P[3], 0.70, 0.93, THINK)
        if tt > 0.28:
            c.line([(xb + 22, P[1][1]), (xb + 22, min(y(tt), P[2][1]))], THINK, 12)
        if tt > 0.70:
            c.text(xb - 14, y(0.5) + 10, 'reply time', 30, THINK, True, 'r')
        c.line([(xa - 26, P[0][1]), (xa - 26, min(y(tt), P[3][1]))], SENSE, 12)
        c.text(xa + 16, y(0.56) + 36, 'round time', 30, SENSE, True) if tt >= 0.93 else None
        c.text(24, 540, 'flight time =', 32, INK, True)
        c.text(24, 584, '(round time − reply time) / 2', 34, ACT, True)
        c.text(24, 622, '10 cm of distance = 0.33 ns', 28, GRY)
        panel(c, 580, 660, H, 'Four anchors on the walls', 'hall of 8 × 5 m')
        X = lambda p: (660 + p[0] * 62, 560 - p[1] * 78)
        c.line([X(p) for p in A] + [X(A[0])], INK, 6)
        a = 2 * pi * f / N
        p = np.array([4 + 2.7 * s_(a), 2.5 + 1.45 * s_(2 * a)])
        trk = [X((4 + 2.7 * s_(2 * pi * j / N), 2.5 + 1.45 * s_(4 * pi * j / N))) for j in range(N + 1)]
        c.line(trk, LINE, 5)
        for q in A:
            c.line([X(q), X(p)], THINK, 2.5, 0.45)
            c.rrect(X(q)[0] - 15, X(q)[1] - 15, 30, 30, 6, fill=THINK)
        est.append(None)
        rr = np.random.default_rng(f)
        d = [np.hypot(*(p - np.array(q))) + rr.normal() * 0.10 for q in A]
        Q = p.copy()
        for _ in range(8):
            J = np.array([(Q - np.array(q)) / np.hypot(*(Q - np.array(q))) for q in A])
            e = np.array([d[i] - np.hypot(*(Q - np.array(q))) for i, q in enumerate(A)])
            Q = Q + np.linalg.lstsq(J, e, rcond=None)[0]
        est[-1] = Q
        for j, q in enumerate(est[-46:]):
            c.circ(*X(q), 5, fill=ACT, a=0.25 + 0.6 * j / 46)
        c.circ(*X(p), 13, fill=SENSE)
        fr.append(c.arr())
    pa = np.array([[4 + 2.7 * s_(2 * pi * j / N), 2.5 + 1.45 * s_(4 * pi * j / N)] for j in range(N)])
    print('uwb mean error m', np.hypot(*(np.array(est) - pa).T).mean().round(3))
    fr = fr[62:] + fr[:62]
    write_gif(fr, GIF + 'A3_part1_slide45_topic8_uwb.gif', 18, 64, dither='none')
# ---- satellites around the Earth, true to scale

# FIGURE A3_part1_slide39_topic8_opener.gif
#        A3, part 1, "Where on Earth am I?" | topic A3.8 Absolute position
#        only this one: python3 A3/A3_part1_animations_gnss_and_uwb.py earth
if do('earth'):
    N = 120
    S = 900
    fr = []
    Re = 1.0
    a = 26560 / 6371
    inc = math.radians(55)
    sc = S / 2 / (a * 1.06)
    t0 = np.radians(20)
    V = rx(math.radians(-62))
    sats = [(pl, k) for pl in range(6) for k in range(4)]

    def orb(pl, u):
        om = pl * pi / 3
        return rz(om) @ rx(inc) @ np.array([a * c_(u), a * s_(u), 0])

    lat = [[np.array([c_(la) * c_(lo), c_(la) * s_(lo), s_(la)]) for lo in np.linspace(0, 2 * pi, 72)] for la in np.radians([-60, -30, 0, 30, 60])]
    for f in range(N):
        c = Cv(S, S, DK)
        th = 2 * pi * f / N
        vw = lambda p: (V @ rz(0.3) @ p)
        P = lambda q: (S / 2 + q[0] * sc, S / 2 - q[1] * sc)

        def vis(q):
            return q[2] > 0 or np.hypot(q[0], q[1]) > 1.02

        for pl in range(6):
            pts = [vw(orb(pl, u)) for u in np.linspace(0, 2 * pi, 121)]
            for i in range(120):
                if vis(pts[i]) and vis(pts[i + 1]):
                    c.line([P(pts[i]), P(pts[i + 1])], (0.55, 0.62, 0.70), 2, 0.55 if pts[i][2] > 0 else 0.25)
        SS = [(vw(orb(pl, th / 2 * 0 + (k * pi / 2) + pl * pi / 12 + (pi / 2) * f / N * 1.0)), pl) for pl, k in sats]

        def ds(q, pl):
            x, y = P(q)
            r = 9 if q[2] > 0 else 6
            c.circ(x, y, r, fill=AMB if q[2] > 0 else (0.62, 0.50, 0.30))

        [ds(q, pl) for q, pl in SS if q[2] <= 0 and vis(q)]
        c.circ(S / 2, S / 2, sc, fill=(0.07, 0.36, 0.42))
        G = [
            [np.array([c_(la) * c_(lo), c_(la) * s_(lo), s_(la)]) for la in np.linspace(-pi / 2, pi / 2, 37)]
            for lo in np.arange(12) * pi / 6 + (pi / 6) * 2 * f / N * 0 + (pi / 6) * f / N
        ]
        for L in lat + G:
            q = [vw(p) for p in L]
            for i in range(len(q) - 1):
                if q[i][2] > 0 and q[i + 1][2] > 0:
                    c.line([P(q[i]), P(q[i + 1])], (0.45, 0.80, 0.82), 2, 0.8)
        [ds(q, pl) for q, pl in SS if q[2] > 0]
        fr.append(c.arr())
    write_gif(fr, GIF + 'A3_part1_slide39_topic8_opener.gif', 15, 48, dither='none')
