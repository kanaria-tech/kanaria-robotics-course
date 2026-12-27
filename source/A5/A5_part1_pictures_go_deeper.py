import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
_args = sys.argv[1:]
sys.argv = [sys.argv[0], 'none']
from A5_part1_animations_2d import *  # Rob, com, spring and the drawing helpers

do = do_(_args)
DARK = (0.72, 0.46, 0.05)
mix = lambda a, b, t: tuple(p * (1 - t) + q * t for p, q in zip(a, b))


def put(c, n):
    cv2.imwrite(AS + n, c.arr()[..., ::-1])
    print(n)


def btext(c, x, y, t, sz, col, bold=True, al='l'):
    """text on a small plate, so that lines behind it do not disturb"""
    w = Cv(8, 8).text(0, 0, t, sz, col, bold)
    x0 = x - (w / 2 if al == 'c' else w if al == 'r' else 0)
    c.rrect(x0 - 5, y - 0.80 * sz, w + 10, 1.06 * sz, 4, fill=LT)
    c.text(x0, y, t, sz, col, bold)


def dim(c, a, b, t, off=(0, 0), col=INK, sz=32, al='c'):
    """dimension line with small end marks"""
    a, b = np.array(a, float), np.array(b, float)
    v = (b - a) / np.hypot(*(b - a))
    n = np.array((-v[1], v[0])) * 9
    c.line([tuple(a), tuple(b)], col, 3)
    [c.line([tuple(p - n), tuple(p + n)], col, 3) for p in (a, b)]
    m = (a + b) / 2 + np.array(off)
    c.text(m[0], m[1], t, sz, col, True, al)


# FIGURE A5_part1_G1_forces.png
#        A5, part 1, slide 87 "All forces on one picture" | Go deeper
#        only this one: python3 A5/A5_part1_pictures_go_deeper.py forces
if do('forces'):
    W, H = 1240, 760
    c = Cv(W, H)
    c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
    th = math.radians(10)
    s = 560
    d = np.array((c_(th), s_(th)))  # down the slope = forwards
    n = np.array((s_(th), -c_(th)))  # away from the slope
    O = np.array((560.0, 585.0))  # ground under the middle
    Pt = lambda x, z: tuple(O + d * x * s + n * z * s)
    poly(c, [Pt(-0.70, 0), Pt(0.95, 0), (Pt(0.95, 0)[0], 740), (Pt(-0.70, 0)[0], 740)], LINE)
    c.line([Pt(-0.70, 0), Pt(0.95, 0)], GRY, 6)
    Hc = 0.3012
    kc = c.c
    kc.save()
    kc.translate(*O)
    kc.rotate(th)
    c.rrect(-0.012 * s, -0.86 * s, 0.024 * s, 0.72 * s, 3, fill=mix(GRY, WHITE, 0.3))
    c.rrect(-0.09 * s, -0.88 * s, 0.18 * s, 0.16 * s, 6, fill=mix(ACT, WHITE, 0.45))
    c.rrect(-0.20 * s, -0.155 * s, 0.40 * s, 0.10 * s, 8, fill=mix(SENSE, WHITE, 0.35))
    for w in (-0.15, 0.15):
        c.circ(w * s, -0.06 * s, 0.06 * s, fill=INK)
        c.circ(w * s, -0.06 * s, 0.022 * s, fill=AMB)
    kc.restore()
    C0 = Pt(0, Hc)
    com(c, C0, 22)
    F, B = Pt(0.15, 0), Pt(-0.15, 0)
    # normal forces
    L1, L2 = 150, 66
    c.arrow(F[0], F[1], *(np.array(F) + n * L1), GRN, 8, 24)
    c.arrow(B[0], B[1], *(np.array(B) + n * L2), GRN, 8, 24)
    c.text(*(np.array(F) + n * 100 + (22, 24)), 'N front', 32, GRN, True)
    c.text(*(np.array(B) + n * L2 + (-46, 0)), 'N back', 32, GRN, True, 'r')
    # friction (up the slope)
    c.arrow(F[0], F[1] + 7, *(np.array(F) - d * 120 + (0, 7)), DARK, 7, 22)
    c.text(*(np.array(F) + (60, 98)), 'friction: the braking force', 30, DARK, True)
    c.arrow(C0[0], C0[1] + 24, C0[0], C0[1] + 170, INK, 8, 24)
    c.text(C0[0] - 36, C0[1] + 50, 'm g', 34, INK, True, 'r')
    e = np.array(C0) + d * 24
    c.arrow(*e, *(e + d * 200), ACT, 8, 24)
    c.text(*(e + d * 210 + (6, 0)), 'm a', 34, ACT, True)
    c.text(*(e + d * 210 + (6, 34)), '(seen from on board)', 27, ACT)
    # lengths
    dim(c, Pt(-0.55, 0.0), Pt(-0.55, Hc), 'h = 0.30 m', (-16, 6), INK, 32, 'r')
    c.line([Pt(-0.55, Hc), Pt(-0.04, Hc)], GRY, 2, 1, [6, 8])
    dim(c, Pt(0, -0.10), Pt(0.15, -0.10), 'b = 0.15 m', (6, 44), INK, 32)
    c.text(24, 50, 'Brakes while it drives down a slope', 35, INK, True)
    c.text(24, 90, 'slope drawn: 10 degrees', 29, GRY)
    put(c, 'A5_part1_G1_forces.png')

# FIGURE A5_part1_G1_edges.png
#        A5, part 1, slide 89 "Every direction: the nearest edge decides" | Go deeper
#        only this one: python3 A5/A5_part1_pictures_go_deeper.py edges
if do('edges'):
    W, H = 1240, 640
    c = Cv(W, H)
    for i, (t, ft) in enumerate((('Four wheels, 30 × 30 cm', [(0.15, 0.15), (0.15, -0.15), (-0.15, -0.15), (-0.15, 0.15)]), ('Three wheels, same circle', [(0.2121 * c_(a), 0.2121 * s_(a)) for a in (0, -2 * pi / 3, 2 * pi / 3)]))):
        x0 = i * 630
        panel(c, x0, 610, H, t, 'seen from above, driving direction: right')
        o = (x0 + 250, 350)
        s = 900
        O = lambda p: (o[0] + p[0] * s, o[1] - p[1] * s)
        pts = [O(p) for p in ft]
        poly(c, pts, GRN, 0.18)
        c.line(pts, GRN, 5, 1, close=True)
        [c.circ(*p, 17, fill=INK) for p in pts]
        com(c, O((0, 0)), 18)
        # tipping limit for each direction: distance to the edge in that direction / h * g
        N_ = len(ft)
        Hc = 0.3012
        lim = {}
        for a in np.radians(np.arange(0, 360, 1)):
            u = np.array((c_(a), s_(a)))
            best = 9
            for j in range(N_):
                p, q = np.array(ft[j]), np.array(ft[(j + 1) % N_])
                e = q - p
                nn = np.array((e[1], -e[0])) / np.hypot(*e)
                if nn @ p < 0:
                    nn = -nn
                if nn @ u > 1e-6:
                    best = min(best, (nn @ p) / (nn @ u))
            lim[round(math.degrees(a))] = best / Hc * G9
        print(t, 'weakest', round(min(lim.values()), 2), 'at', min(lim, key=lim.get), '| strongest', round(max(lim.values()), 2), '| forwards', round(lim[0], 2), 'sideways', round(lim[90], 2), 'backwards', round(lim[180], 2))
        m = lambda a: np.array((c_(math.radians(a)), s_(math.radians(a)))) * lim[a] / G9 * Hc
        for a in ((0, 45, 90) if i == 0 else (0, 60, 90)):
            p = O(m(a))
            c.arrow(*O((0, 0)), *p, ACT, 6, 20)
            tx, ty, al = {0: (24, 10, 'l'), 45: (22, -8, 'l'), 60: (18, -8, 'l'), 90: (0, -20, 'c')}[a]
            c.text(p[0] + tx + (0 if i or a else 0), p[1] + ty, f'{lim[a]:.1f}', 34, ACT, True, al)
        c.text(x0 + 24, 606, f'weakest direction: {min(lim.values()):.1f} m/s²', 34, INK, True)
    put(c, 'A5_part1_G1_edges.png')

# FIGURE A5_part1_G2_foot.png
#        A5, part 1, slide 93 "Feet: friction cone and flat soles" | Go deeper
#        only this one: python3 A5/A5_part1_pictures_go_deeper.py foot
if do('foot'):
    W, H = 1240, 640
    c = Cv(W, H)
    panel(c, 0, 610, H, 'Point foot: the friction cone', 'the force must stay inside')
    panel(c, 630, 610, H, 'Flat foot: five limits', 'seen from above, 20 × 10 cm')
    mu = 0.6
    o = (300, 520)
    L = 330
    a = math.atan(mu)
    poly(c, [o, (o[0] - L * s_(a), o[1] - L * c_(a)), (o[0] + L * s_(a), o[1] - L * c_(a))], GRN, 0.20)
    k = c.c
    k.save()
    k.translate(o[0], o[1] - L * c_(a))
    k.scale(1, 0.22)
    c.circ(0, 0, L * s_(a), fill=GRN, a=0.25)
    k.restore()
    k.new_path()
    [c.line([o, (o[0] + q * L * s_(a), o[1] - L * c_(a))], GRN, 5) for q in (-1, 1)]
    c.line([(60, o[1]), (560, o[1])], GRY, 7)
    c.arrow(*o, o[0] + 80, o[1] - 250, INK, 8, 24)
    c.text(o[0] + 60, o[1] - 262, 'holds', 32, INK, True, 'c')
    c.arrow(*o, o[0] + 215, o[1] - 175, ACT, 8, 24)
    c.text(o[0] + 232, o[1] - 184, 'slips', 32, ACT, True, 'c')
    c.circ(*o, 20, fill=THINK)
    c.text(300, 590, f'friction 0.6: half angle {math.degrees(a):.0f}°', 32, INK, True, 'c')
    x0, y0, s = 935, 330, 2000
    c.rrect(x0 - 0.1 * s, y0 - 0.05 * s, 0.2 * s, 0.1 * s, 10, fill=THINK, a=0.22)
    c.rrect(x0 - 0.1 * s, y0 - 0.05 * s, 0.2 * s, 0.1 * s, 10, stroke=THINK, lw=5)
    c.circ(x0 + 0.055 * s, y0 - 0.014 * s, 14, fill=ACT)
    c.text(x0 + 62, y0 + 0.030 * s, 'centre of pressure', 28, ACT, True, 'c')
    arc(c, (x0 - 118, y0), 46, -2.4, 1.9, DARK, 6)
    c.arrow(x0 - 118 + 46 * c_(1.9), y0 - 46 * s_(1.9), x0 - 118 + 46 * c_(2.4) , y0 - 46 * s_(2.4), DARK, 6, 20)
    c.text(660, 500, '1  it presses, never pulls', 29, INK)
    c.text(660, 536, '2, 3  centre of pressure inside the foot', 29, INK)
    c.text(660, 572, '4  force inside the friction cone', 29, INK)
    c.text(660, 608, '5  turning moment limited by friction', 29, INK)
    put(c, 'A5_part1_G2_foot.png')

# FIGURE A5_part1_G3_step.png
#        A5, part 1, slide 94 "A step, for pushed and for driven wheels" | Go deeper
#        only this one: python3 A5/A5_part1_pictures_go_deeper.py step
if do('step'):
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
    r, h = 230, 76
    g0 = 545
    ex = 860
    xs = ex - math.sqrt(r * r - (r - h) ** 2)
    M = (xs, g0 - r)
    c.rrect(60, g0, 1110, 44, 2, fill=GRY)
    c.rrect(ex, g0 - h, 310, h + 6, 2, fill=GRY)
    c.circ(*M, r, fill=WHITE, stroke=INK, w=20)
    E_ = (ex, g0 - h)
    c.line([M, E_], INK, 4, 1, [10, 9])
    c.circ(*M, 14, fill=AMB)
    c.circ(*E_, 13, fill=ACT)
    c.arrow(*M, M[0], M[1] + 150, INK, 9, 26)
    c.text(M[0] - 18, M[1] + 120, 'W', 40, INK, True, 'r')
    c.arrow(M[0] - 210, M[1], M[0] - 14, M[1], ACT, 9, 26)
    c.text(M[0] - 130, M[1] - 20, 'F', 40, ACT, True, 'c')
    c.line([M, (ex, M[1])], SENSE, 5)
    c.line([(ex, M[1]), E_], ACT, 5)
    c.text((M[0] + ex) / 2, M[1] - 18, 'arm of W', 32, SENSE, True, 'c')
    c.line([(ex + 6, (M[1] + E_[1]) / 2), (M[0] + r + 26, M[1] - 40)], ACT, 2)
    c.text(M[0] + r + 32, M[1] - 32, 'arm of F:  r − h', 32, ACT, True)
    dim(c, (ex + 230, g0), (ex + 230, g0 - h), 'h', (34, 12), INK, 38)
    c.text(M[0] - 90, M[1] + 70, 'r', 40, INK, True, 'c') if 0 else None
    c.text((M[0] + ex) / 2 - 6, (M[1] + E_[1]) / 2 + 40, 'r', 38, INK, True, 'c')
    c.text(24, 50, 'The wheel turns about the corner of the step', 35, INK, True)
    c.text(24, 90, 'lever of the weight against lever of the push', 29, GRY)
    put(c, 'A5_part1_G3_step.png')

# FIGURE A5_part1_G4_curvature.png
#        A5, part 1, slide 96 "From a bent piece to the second moment of area" | Go deeper
#        only this one: python3 A5/A5_part1_pictures_go_deeper.py curv
if do('curv'):
    W, H = 1240, 640
    c = Cv(W, H)
    panel(c, 0, 610, H, 'A short piece of the beam', 'bent to a circle with radius R')
    panel(c, 630, 610, H, 'Bending moment along the arm', 'load F at the free end')
    o = (305, 690)
    R0, hh, a = 390, 120, 0.42
    for q0, q1, col in ((0, hh / 2, ACT), (-hh / 2, 0, (0.18, 0.44, 0.86))):
        q = np.linspace(-a, a, 50)
        up = [(o[0] + (R0 + q1) * s_(v), o[1] - (R0 + q1) * c_(v)) for v in q]
        dn = [(o[0] + (R0 + q0) * s_(v), o[1] - (R0 + q0) * c_(v)) for v in q]
        poly(c, up + dn[::-1], col, 0.30)
    q = np.linspace(-a, a, 50)
    c.line([(o[0] + R0 * s_(v), o[1] - R0 * c_(v)) for v in q], INK, 4, 1, [12, 10])
    yy = 40
    c.line([(o[0] + (R0 + yy) * s_(v), o[1] - (R0 + yy) * c_(v)) for v in q], ACT, 6)
    b = 0.0
    kc = c.c
    kc.save()
    kc.rectangle(0, 0, 610, 632)
    kc.clip()
    [c.line([(o[0], o[1]), (o[0] + v * R0 * s_(a), o[1] - R0 * c_(a))], GRY, 3) for v in (-1, 1)]
    kc.restore()
    c.text(o[0] + 74, 560, 'R', 38, INK, True)
    dim(c, (o[0], o[1] - R0), (o[0], o[1] - R0 - yy), '', (0, 0), INK)
    c.text(o[0] + 18, o[1] - R0 - 10, 'y', 36, INK, True)
    c.text(o[0], 170, 'longer by the part y / R', 32, ACT, True, 'c')
    btext(c, o[0], 470, 'middle: same length', 30, INK, True, 'c')
    x0 = 700
    c.rrect(x0 - 30, 150, 34, 120, 5, fill=INK)
    c.line([(x0, 210), (x0 + 440, 210)], SENSE, 22)
    c.arrow(x0 + 440, 222, x0 + 440, 300, ACT, 9, 26)
    c.text(x0 + 460, 280, 'F', 38, ACT, True)
    poly(c, [(x0, 540), (x0, 360), (x0 + 440, 540)], THINK, 0.25)
    c.line([(x0, 540), (x0, 360), (x0 + 440, 540)], THINK, 5, close=True)
    c.text(x0 + 16, 350, 'M = F L at the wall', 32, THINK, True)
    c.text(x0 + 436, 580, 'zero at the load', 30, THINK, True, 'r')
    put(c, 'A5_part1_G4_curvature.png')

# FIGURE A5_part1_G6_margin.png
#        A5, part 1, slide 103 "What a safety factor really protects from" | Go deeper
#        only this one: python3 A5/A5_part1_pictures_go_deeper.py margin
if do('margin'):
    from scipy.stats import norm

    W, H = 1240, 600
    c = Cv(W, H)
    ml, ms, ss = 118, 276, 14
    v = np.linspace(-200, 420, 1240)
    # left: load and strength, right: what is left between them
    for x0, lab in ((0, 'Load and strength'), (630, 'Reserve = strength − load')):
        c.rrect(x0 + 1, 1, 608, H - 2, 18, fill=LT)
        c.text(x0 + 22, 48, lab, 33, INK, True)
    X = lambda a: 40 + a * 1.55
    c.line([(30, 490), (590, 490)], GRY, 4)
    [(c.line([(X(a), 490), (X(a), 500)], GRY, 3), c.text(X(a), 532, str(a), 27, GRY, False, 'c')) for a in range(0, 301, 100)]
    c.text(590, 576, 'stress in MPa', 28, INK, True, 'r')
    for m, sd, col, t in ((ml, 30, ACT, 'stress in use'), (ms, ss, GRN, 'strength')):
        p = norm.pdf(v, m, sd) / norm.pdf(m, m, sd)
        pts = [(X(a), 490 - b * 310) for a, b in zip(v, p) if b > 0.002]
        poly(c, pts + [(pts[-1][0], 490), (pts[0][0], 490)], col, 0.25)
        c.line(pts, col, 6)
        c.text(X(m), 160, t, 30, col, True, 'c')
    y = 330
    c.arrow(X(ml) + 6, y, X(ms) - 6, y, INK, 5, 18)
    c.arrow(X(ms) - 6, y, X(ml) + 6, y, INK, 5, 18)
    c.text((X(ml) + X(ms)) / 2, y - 18, f'factor {ms/ml:.1f}', 30, INK, True, 'c')
    X = lambda a: 760 + a * 1.32
    c.line([(650, 490), (1220, 490)], GRY, 4)
    [(c.line([(X(a), 490), (X(a), 500)], GRY, 3), c.text(X(a), 532, str(a).replace('-', '−'), 27, GRY, False, 'c')) for a in (0, 100, 200, 300)]
    c.text(1220, 576, 'MPa', 28, INK, True, 'r')
    top = norm.pdf(0, 0, math.hypot(30, ss))
    for sl, col, dash in ((60, ACT, None), (30, SENSE, None)):
        sd = math.hypot(sl, ss)
        pts = [(X(a), 490 - b / top * 310) for a, b in zip(v, norm.pdf(v, ms - ml, sd)) if X(a) > 655 and X(a) < 1215]
        if sl == 60:
            neg = [q for q in pts if q[0] <= X(0)]
            poly(c, neg + [(X(0), 490), (neg[0][0], 490)], ACT, 0.9)
        c.line(pts, col, 6)
        print('load ±', sl, ': probability that the stress is larger than the strength', norm.sf((ms - ml) / sd))
    c.line([(X(0), 110), (X(0), 490)], INK, 3, 1, [8, 8])
    c.text(X(0) - 10, 130, 'fails', 30, ACT, True, 'r')
    c.text(X(0) + 12, 130, 'holds', 30, GRN, True)
    c.text(X(205), 210, 'load ± 30', 29, SENSE, True)
    c.text(X(238), 372, 'load ± 60', 29, ACT, True)
    put(c, 'A5_part1_G6_margin.png')

# FIGURE A5_part1_G10_joint.png
#        A5, part 1, slide 112 "Why preload saves the screw" | Go deeper
#        only this one: python3 A5/A5_part1_pictures_go_deeper.py joint
if do('joint'):
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
    # M4 x 20 mm, 3370 N, screw 92 kN/mm, plates 216 kN/mm
    F0, kb, kp = 3370.0, 92.0, 216.0
    eb, ep = F0 / kb, F0 / kp  # micrometres
    ph = kb / (kb + kp)
    P_ = 2000.0
    sx = 13.0
    X = lambda v: 140 + v * sx
    Y = lambda f: 545 - f * 0.098
    c.arrow(X(0), Y(0), X(0), 110, GRY, 4, 16)
    c.arrow(X(0), Y(0), 1200, Y(0), GRY, 4, 16)
    [(c.text(X(0) - 12, Y(f) + 10, str(f // 1000) + ' kN' if f else '0', 28, GRY, False, 'r'), c.line([(X(0), Y(f)), (1180, Y(f))], LINE, 2) if f else None) for f in (0, 1000, 2000, 3000, 4000)]
    c.line([(X(0), Y(0)), (X(eb), Y(F0))], ACT, 7)
    c.line([(X(eb), Y(F0)), (X(eb + ep), Y(0))], SENSE, 7)
    de = (1 - ph) * P_ / kp
    Fb, Fc = F0 + ph * P_, F0 - (1 - ph) * P_
    c.line([(X(eb), Y(F0)), (X(eb + de), Y(Fb))], ACT, 7, 0.55, [12, 12])
    c.circ(X(eb), Y(F0), 12, fill=INK)
    xx = X(eb + de)
    c.line([(xx, Y(Fb)), (xx, Y(Fc))], INK, 6)
    [c.line([(xx - 12, Y(f)), (xx + 12, Y(f))], INK, 6) for f in (Fb, Fc)]
    btext(c, xx + 22, Y((Fb + Fc) / 2) + 10, 'outside pull 2 kN', 32, INK, True)
    btext(c, xx + 22, Y(Fb) + 4, f'screw: {F0/1000:.1f} → {Fb/1000:.1f} kN', 32, ACT, True)
    btext(c, xx + 122, Y(Fc) + 10, f'plates still pressed: {Fc/1000:.1f} kN', 32, SENSE, True)
    btext(c, X(4), Y(3000) - 8, 'screw gets longer', 32, ACT, True)
    c.text(X(eb) + 30, Y(0) + 40, 'plates get thinner', 32, SENSE, True)
    c.text(1200, 625, 'change of length', 30, INK, True, 'r')
    c.text(24, 50, 'M4 screw, tightened to 3.4 kN', 35, INK, True)
    print('share', round(ph, 2), 'screw', round(Fb), 'plates', round(Fc), 'opens at', round(F0 / (1 - ph)))
    put(c, 'A5_part1_G10_joint.png')
