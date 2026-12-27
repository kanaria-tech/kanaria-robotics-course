import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from A4_shared_gear_shapes import *
import json

do = do_(sys.argv[1:])
ease = lambda x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, x)))
JP = ROOT + '/A4/A4_part2_chart_data.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}


def spring(c, p, q, n=7, w=20, col=AMB, lw=8, lead=0.12):
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    L = np.hypot(*d)
    u = d / L
    v = np.array([-u[1], u[0]])
    a = p + d * lead
    b = q - d * lead
    P = [p, a]
    for i in range(n):
        P.append(a + (b - a) * (i + 0.5) / n + v * w * (1 if i % 2 else -1))
    c.line([tuple(x) for x in P + [b, q]], col, lw)


def ground(c, x0, x1, y, col=GRY):
    c.line([(x0, y), (x1, y)], col, 6)
    [c.line([(x, y + 4), (x - 16, y + 20)], col, 3) for x in range(int(x0) + 24, int(x1) + 1, 30)]


def prev(fr, ks, n='b'):
    cv2.imwrite(f'/tmp/robotics/A4/{n}.jpg', np.vstack([np.hstack([fr[k] for k in ks[i : i + 2]]) for i in range(0, len(ks), 2)])[..., ::-1][::2, ::2])


# ---- a foot that meets the floor too early: three joints

# FIGURE A4_part2_slide05_topic5_impact.gif
#        A4, part 2, slide 5 "The floor comes too early" | topic A4.5 Joints that feel | book: Figure 7.1 (page 96)
#        only this one: python3 A4/A4_part2_animations_compliance_hydraulics_air.py impact
if do('impact'):
    kc, v0, ml, rot_ = 4e5, 1.0, 0.5, 5e-5 / 0.01
    dt = 1e-6
    T = 0.075
    n = int(T / dt)
    res = []
    for G_, ks in ((100, None), (6, None), (100, 5e3)):
        M = rot_ * G_**2
        Fb = 8.0 * G_
        mm = (M + ml) if ks is None else ml
        c_c = 2 * 0.08 * math.sqrt(kc * mm)
        xl = xm = 0.0
        vl = vm = v0
        F = np.zeros(n)
        XL = np.zeros(n)
        XM = np.zeros(n)
        FS = np.zeros(n)
        for i in range(n):
            t = i * dt
            f = max(0, kc * xl + c_c * vl) if xl > 0 else 0.0
            br = Fb if t > 0.003 and vm > 0 else 0.0
            if ks is None:
                a = (-f - br) / (M + ml)
                vl += a * dt
                xl += vl * dt
                vm = vl
                xm = xl
                if vl < -0.0 and t > 0.003 and br == 0 and xl <= 0:
                    vl = 0
                    xl = 0
            else:
                fs = ks * (xm - xl) + 60 * (vm - vl)
                al = (-f + fs) / ml
                am = (-fs - br) / M
                vl += al * dt
                xl += vl * dt
                vm += am * dt
                vm = max(vm, 0)
                xm += vm * dt
                FS[i] = fs
            F[i], XL[i], XM[i] = f, xl, xm
        res.append((F, XL, XM, M, FS))
        print(
            'gear',
            G_,
            'spring',
            ks,
            'felt mass',
            round(M, 2),
            'peak',
            round(F.max()),
            'at ms',
            round(F.argmax() * dt * 1e3, 2),
            'at end',
            round(F[-1]),
            'motor travel mm',
            round(XM[-1] * 1e3, 1),
            'spring max',
            round(FS.max()),
        )
    J['impact'] = dict(
        t=[round(k * 0.0005 * 1e3, 2) for k in range(121)], **{k: [round(float(r[0][int(j * 0.0005 / dt)]), 1) for j in range(121)] for k, r in zip('abc', res)}
    )
    J['peaks'] = [round(float(r[0].max())) for r in res]
    W, H = 1240, 660
    fr = []
    N = 88
    names = [('Gear 100 : 1', 'stiff joint', ACT), ('Gear 6 : 1', 'stiff joint', SENSE), ('Gear 100 : 1', 'spring in the joint', THINK)]
    T2 = 0.060
    for k in range(N):
        t = -0.012 + (T2 + 0.012) * k / (N - 1)
        c = Cv(W, H)
        for i, (nm, sub, col) in enumerate(names):
            F, XL, XM, M, FS = res[i]
            x0 = i * 418
            panel(c, x0, 404, 392, nm, sub)
            q = min(max(int(t / dt), 0), n - 1)
            f = F[q] if t > 0 else 0
            fmax = F[: q + 1].max() if t > 0 else 0
            xl = XL[q] * 1e3 * 3.2 if t > 0 else t * 1e3 * 2.6
            xm = XM[q] * 1e3 * 1.75 if t > 0 else t * 1e3 * 2.6
            X = x0 + 140
            yg = 352
            ground(c, x0 + 26, x0 + 250, yg)
            yf = yg - 30 + min(xl, 9)
            s = 26 + 9.5 * math.sqrt(M) if i != 1 else 26
            ym = yg - 172 + (xm if i == 2 else min(xl, 9))
            s = {0: 46, 1: 20, 2: 46}[i]
            if i == 2:
                spring(c, (X, ym + s - 4), (X, yf - 22), 6, 18, AMB, 8)
            else:
                c.line([(X, ym), (X, yf)], INK, 18)
            c.rrect(X - s * 1.5, ym - s, s * 3, s * 2, 10, fill=col)
            c.circ(X, yf, 28, fill=INK)
            c.text(X + s * 1.5 + 12, ym + 10, f'{M:.0f} kg' if M > 1 else f'{M:.1f} kg', 33, col, True)
            if f > 30:
                c.arrow(x0 + 350, yg - 14, x0 + 350, yg - 44 - min(130, f / 30), (0.85, 0.2, 0.12), 12, 30)
            c.text(x0 + 390, yg + 30, f'{fmax:,.0f} N', 38, INK, True, 'r') if t > 0 else None
        # curves
        c.rrect(1, 408, 1238, 250, 18, fill=LT)
        XX = lambda t_: 240 + 970 * t_ / T2
        YY = lambda f_: 622 - 172 * f_ / 5000
        [(c.line([(240, YY(v)), (1210, YY(v))], LINE, 2), c.text(226, YY(v) + 10, f'{v:,}', 27, GRY, False, 'r')) for v in (0, 2500, 5000)]
        c.text(24, 446, 'Force', 32, INK, True)
        c.text(24, 480, 'newtons', 27, GRY)
        c.text(1210, 650, '60 ms', 26, GRY, False, 'r')
        if t > 0:
            for i in (0, 2, 1):
                idx = range(0, int(min(t, T2) / dt), 200)
                P = [(XX(j * dt), YY(res[i][0][j])) for j in idx]
                c.line(P, names[i][2], 6) if len(P) > 1 else None
        fr.append(c.arr())
    write_gif([fr[-1]] * 26 + fr, GIF + 'A4_part2_slide05_topic5_impact.gif', 12, 64, dither='none')
    # FIGURE A4_part2_topic5_feet.png
    #        A4, part 2, topic A4.5 "Which foot hits the floor hardest?" | the moment before the hit
    cv2.imwrite(AS + 'A4_part2_topic5_feet.png', fr[1][:396][..., ::-1])
    prev(fr, (10, 24, 40, 87))
# ---- series elastic joint

# FIGURE A4_part2_slide08_topic5_sea.gif
#        A4, part 2, slide 8 "Put a spring in the joint, on purpose" | topic A4.5 Joints that feel
#        only this one: python3 A4/A4_part2_animations_compliance_hydraulics_air.py sea
if do('sea'):
    W, H = 1240, 640
    fr = []
    N = 100
    k_s = 40.0  # Nm per radian. Angles are counted downwards
    for k in range(N):
        u = k / N
        push = ease((u - 0.30) / 0.25) * (1 - ease((u - 0.72) / 0.18))
        thl = -0.52 + 0.52 * ease(u / 0.25) if u < 0.90 else -0.52 * ease((u - 0.90) / 0.10)
        thm = thl + 0.42 * push
        T = k_s * 0.42 * push
        c = Cv(W, H)
        panel(c, 0, 790, 640, 'A spring between gear and arm', 'the arm lies on the block, the motor turns on')
        panel(c, 806, 434, 640, 'Two angle sensors', 'counted downwards')
        o = (190, 400)
        L = 440
        e = (o[0] + L * c_(thl), o[1] + L * s_(thl))
        c.rrect(566, 432, 170, 150, 8, fill=(0.70, 0.75, 0.79))
        c.text(651, 520, 'block', 34, INK, True, 'c')
        c.line([(40, 584), (760, 584)], GRY, 6)
        c.line([o, e], INK, 34)
        c.circ(*e, 30, fill=INK)
        if push > 0.05:
            c.arrow(e[0], e[1] - 60 - 90 * push, e[0], e[1] - 40, ACT, 13, 34)
            c.text(e[0] - 24, e[1] - 86, 'pushes', 34, ACT, True, 'r')
        # hub of the arm, motor disc, two springs
        c.circ(*o, 116, fill=INK)
        c.circ(*o, 100, fill=(0.80, 0.84, 0.87))
        c.circ(*o, 60, fill=ACT)
        for sg in (-1, 1):
            a0, a1 = thl + sg * 1.45, thm + sg * 0.42
            pA = (o[0] + 104 * c_(a0), o[1] + 104 * s_(a0))
            pB = (o[0] + 66 * c_(a1), o[1] + 66 * s_(a1))
            spring(c, pB, pA, 5, 13, AMB, 7, 0.10)
            c.circ(*pA, 12, fill=INK, stroke=WHITE, w=3)
            c.circ(*pB, 12, fill=ACT, stroke=WHITE, w=3)
        c.line([o, (o[0] + 54 * c_(thm), o[1] + 54 * s_(thm))], WHITE, 10)
        c.circ(*o, 14, fill=WHITE)
        c.text(o[0], 556, 'motor and gear', 32, ACT, True, 'c')
        for j, (nm, th, col) in enumerate((('motor side', thm, ACT), ('arm side', thl, INK))):
            y = 178 + j * 138
            cc = (886, y)
            c.circ(*cc, 52, fill=WHITE, stroke=col, w=7)
            c.line([cc, (cc[0] + 40 * c_(th), cc[1] + 40 * s_(th))], col, 9)
            c.text(960, y - 8, nm, 33, col, True)
            v = math.degrees(th)
            c.text(960, y + 32, f'{0.0 if abs(v) < 0.05 else v:.0f}°'.replace('-', '−'), 38, INK)
        d = math.degrees(thm - thl)
        c.rrect(830, 414, 386, 3, 1, fill=LINE)
        c.text(830, 462, f'the spring is bent by {d:.0f}°', 33, INK, True)
        c.rrect(830, 484, 386, 30, 6, fill=WHITE)
        c.rrect(830, 484, max(2, 386 * push * 0.9), 30, 6, fill=AMB)
        c.text(830, 574, f'torque: {T:.0f} Nm', 42, ACT if T > 0.5 else GRY, True)
        fr.append(c.arr())
    k0 = 62
    write_gif([fr[k0]] * 16 + fr[k0:] + fr[:k0], GIF + 'A4_part2_slide08_topic5_sea.gif', 14, 64, dither='none')
    prev(fr, (0, 24, 42, 62))
# ---- hydraulic lever

# FIGURE A4_part2_slide12_topic6_hyd.gif
#        A4, part 2, slide 12 "Oil: a lever made of liquid" | topic A4.6 Oil, air and rubber
#        only this one: python3 A4/A4_part2_animations_compliance_hydraulics_air.py hyd
if do('hyd'):
    W, H = 1240, 640
    fr = []
    N = 72
    OIL = (0.93, 0.70, 0.25)
    for k in range(N):
        s = 0.5 - 0.5 * c_(2 * pi * k / N)
        c = Cv(W, H)
        panel(c, 0, 1240, 640, 'The same pressure everywhere', 'oil can hardly be squeezed: what goes down on the left comes up on the right')
        x1, w1, x2, w2 = 190, 70, 640, 420
        yb = 560
        y1 = 312 + 170 * s
        y2 = 345 - 170 * s * (70 / 420)
        c.rrect(x1, y1, w1, yb - y1, 1, fill=OIL)
        c.rrect(x2, y2, w2, yb - y2, 1, fill=OIL)
        c.rrect(x1, yb - 46, x2 + w2 - x1, 46, 1, fill=OIL)
        for a, b in (
            ((x1, 215), (x1, yb)),
            ((x1, yb), (x2 + w2, yb)),
            ((x2 + w2, yb), (x2 + w2, 215)),
            ((x2, 215), (x2, yb - 46)),
            ((x2, yb - 46), (x1 + w1, yb - 46)),
            ((x1 + w1, yb - 46), (x1 + w1, 215)),
        ):
            c.line([a, b], INK, 9)
        c.rrect(x1 + 4, y1 - 26, w1 - 8, 26, 2, fill=GRY)
        c.line([(x1 + w1 / 2, y1 - 26), (x1 + w1 / 2, y1 - 100)], GRY, 16)
        c.rrect(x2 + 4, y2 - 30, w2 - 8, 30, 2, fill=GRY)
        c.arrow(x1 + w1 / 2, y1 - 190, x1 + w1 / 2, y1 - 108, ACT, 12, 30)
        c.text(x1 + w1 / 2 - 52, y1 - 140, '100 N', 36, ACT, True, 'r')
        # load
        c.rrect(x2 + 90, y2 - 30 - 96, w2 - 180, 96, 8, fill=SENSE)
        c.text(x2 + w2 / 2, y2 - 68, '600 N', 44, WHITE, True, 'c')
        for i in range(5):
            c.arrow(x2 + 60 + i * 75, y2 + 66, x2 + 60 + i * 75, y2 + 22, WHITE, 6, 18)
        c.arrow(x1 + w1 / 2, y1 + 22, x1 + w1 / 2, y1 + 64, WHITE, 6, 18) if y1 + 80 < yb else None
        c.text(270, 300, 'small area', 31, GRY, True)
        c.text(270, 336, 'long way', 31, GRY)
        c.text(1080, 300, '6 times', 31, GRY, True)
        c.text(1080, 336, 'the area', 31, GRY)
        c.text(1080, 378, 'one sixth', 31, GRY, True)
        c.text(1080, 414, 'of the way', 31, GRY)
        fr.append(c.arr())
    write_gif(fr[N // 2 :] + fr[: N // 2], GIF + 'A4_part2_slide12_topic6_hyd.gif', 14, 64, dither='none')
    prev(fr, (0, 12, 24, 36))
# ---- oil and air under a weight

# FIGURE A4_part2_slide14_topic6_air.gif
#        A4, part 2, slide 14 "Air: quick, cheap and springy" | topic A4.6 Oil, air and rubber | book: Figure 7.4 (page 100)
#        only this one: python3 A4/A4_part2_animations_compliance_hydraulics_air.py air
if do('air'):
    W, H = 1240, 640
    fr = []
    N = 110
    dt = 1e-4
    A_ = 3.14e-4
    p0 = 6e5
    L0 = 0.10
    m0 = 0.0
    # vertical cylinder at 6 bar above atmosphere holding 188 N; extra weights of 60 N at t1 and t2, air with the exponent 1.2.
    # The damping (160 N s/m) is chosen so that the swinging has nearly ended before the next weight comes
    TE, t1, t2 = 3.4, 0.35, 1.85
    xs = []
    x = 0.0
    v = 0.0
    t = 0.0
    n = int(TE / dt)
    m = 18.0
    for i in range(n):
        t = i * dt
        W_ = 188.4 + (60 if t > t1 else 0) + (60 if t > t2 else 0)
        mm = W_ / 9.81
        P = (p0 + 1e5) * (L0 / (L0 + x)) ** 1.2 - 1e5
        a = (P * A_ - W_ - 160 * v) / mm
        v += a * dt
        x += v * dt
        xs.append(x)
    xs = np.array(xs)
    rest = [L0 * (1 - ((188.4 / A_ + 1e5) / ((188.4 + 60 * q) / A_ + 1e5)) ** (1 / 1.2)) * 1e3 for q in (1, 2)]  # mm, at rest
    print('air sinks mm', (-xs[int((t2 - 0.01) / dt)] * 1e3).round(1), (-xs[-1] * 1e3).round(1), 'at rest', np.round(rest, 1), 'bounce to', (-xs.min() * 1e3).round(1))
    J['air'] = [round(float(-xs[int((t2 - 0.01) / dt)] * 1e3), 1), round(float(-xs[-1] * 1e3), 1)]
    for k in range(N):
        t = TE * k / N
        x = xs[int(t / dt)]
        c = Cv(W, H)
        for j, (nm, sub, col) in enumerate((('Oil', 'hardly moves', (0.93, 0.70, 0.25)), ('Air', 'gives way and swings', (0.70, 0.86, 0.90)))):
            x0 = j * 418
            panel(c, x0, 404, 640, nm, sub)
            h = 200 * (1 + (x / L0 if j else 0))
            yb = 606
            X = x0 + 202
            w = 150
            c.rrect(X - w / 2, yb - h, w, h, 1, fill=col)
            c.line([(X - w / 2, yb - 262), (X - w / 2, yb), (X + w / 2, yb), (X + w / 2, yb - 262)], INK, 9)
            c.rrect(X - w / 2 + 4, yb - h - 24, w - 8, 24, 2, fill=GRY)
            c.line([(X, yb - h - 24), (X, yb - h - 86)], GRY, 18)
            c.rrect(X - 88, yb - h - 100, 176, 16, 4, fill=GRY)
            if j:
                rng = np.random.default_rng(3)
                [c.circ(X - w / 2 + 14 + rng.random() * (w - 28), yb - 12 - rng.random() * (h - 24), 5, fill=SENSE) for _ in range(46)]
            nw = (1 if t > t1 else 0) + (1 if t > t2 else 0)
            for q in range(3):
                yy = yb - h - 102 - 46 * (q + 1)
                on = q < 1 + nw
                dy = 0
                if q > 0:
                    t0 = (t1, t2)[q - 1]
                    if t < t0:
                        dy = -(t0 - t) * 700
                        on = t > t0 - 0.06
                if on:
                    c.rrect(X - 70, yy + dy, 140, 43, 8, fill=INK if q == 0 else ACT)
                    c.text(X, yy + dy + 32, '188 N' if q == 0 else '+60 N', 30, WHITE, True, 'c')
        panel(c, 836, 404, 640, 'Height of the piston', 'over 3.4 seconds')
        XX = lambda t_: 864 + 350 * t_ / TE
        YY = lambda mm_: 220 + mm_ * 7.2
        [(c.line([(864, YY(v_)), (1214, YY(v_))], LINE, 2)) for v_ in (0,)]
        [(c.line([(864, YY(v_)), (1214, YY(v_))], GRY, 3, 1, [10, 9])) for v_ in rest]
        c.text(1214, YY(0) - 14, '0', 27, GRY, False, 'r')
        c.text(1214, YY(rest[0]) - 12, '−18 mm at rest', 27, GRY, True, 'r')
        c.text(864, YY(rest[1]) + 32, '−30 mm at rest', 27, GRY, True)
        tt = np.linspace(0, t, 60)
        c.line([(XX(a), YY(0)) for a in tt], (0.80, 0.55, 0.10), 7) if k else None
        c.line([(XX(a), YY(-xs[int(a / dt)] * 1e3)) for a in tt], SENSE, 7) if k else None
        c.text(870, YY(0) - 22, 'oil', 32, (0.70, 0.47, 0.05), True)
        c.text(870, 596, 'air is a spring', 34, SENSE, True)
        fr.append(c.arr())
    write_gif([fr[-1]] * 22 + fr, GIF + 'A4_part2_slide14_topic6_air.gif', 16, 64, dither='none')
    prev(fr, (10, 22, 60, 109))
# ---- artificial muscle

# FIGURE A4_part2_slide15_topic6_mus.gif
#        A4, part 2, slide 15 "A muscle made of rubber and string" | topic A4.6 Oil, air and rubber
#        only this one: python3 A4/A4_part2_animations_compliance_hydraulics_air.py mus
if do('mus'):
    W, H = 1240, 640
    fr = []
    N = 80
    b = 500.0
    for k in range(N):
        s = ease(0.5 - 0.5 * c_(2 * pi * k / N))
        al = math.radians(22 + 13 * s)
        L = b * c_(al) * 0.80
        D = b * s_(al) * 0.36
        c = Cv(W, H)
        panel(c, 0, 604, 640, 'Air in: thicker and shorter', 'a rubber tube in a braided net')
        panel(c, 620, 620, 640, 'Two muscles move a joint', 'one pulls, the other lets go')
        X = 200
        y0 = 130
        c.rrect(X - 46, y0 - 14, 92, 26, 6, fill=GRY)
        y1 = y0 + 12 + L
        k_ = c.c
        dd = lambda f: D / 2 * min(1, math.sqrt(max(0, min(f, 1 - f)) * 9) * 1.0 + 0.42)
        P = [(X + dd(i / 50), y0 + 12 + L * i / 50) for i in range(51)]
        P += [(X - a + X, yy) for a, yy in reversed(P)]
        poly(c, P, (0.24, 0.30, 0.36))
        for j in range(-9, 22):
            for sg in (1, -1):
                q = []
                for i in range(61):
                    f = i / 60
                    ph = (f * 3.2 + j / 9.0) * pi * sg
                    if c_(ph) >= 0:
                        q.append((X + dd(f) * s_(ph), y0 + 12 + L * f))
                    elif len(q) > 1:
                        c.line(q, (0.72, 0.77, 0.81), 2.5)
                        q = []
                    else:
                        q = []
                c.line(q, (0.72, 0.77, 0.81), 2.5) if len(q) > 1 else None
        c.rrect(X - 46, y1 - 10, 92, 26, 6, fill=GRY)
        c.line([(X, y1 + 14), (X, y1 + 34)], INK, 8)
        c.rrect(X - 64, y1 + 34, 128, 66, 8, fill=ACT)
        c.text(X, y1 + 78, 'load', 34, WHITE, True, 'c')
        c.text(350, 250, 'pressure', 32, GRY, True)
        c.rrect(350, 270, 30, 220, 6, fill=WHITE, stroke=GRY, lw=3)
        c.rrect(353, 487 - 214 * s, 24, 214 * s + 0.1, 4, fill=SENSE)
        c.text(396, 300, '6 bar', 30, GRY)
        c.text(396, 488, '0', 30, GRY)
        c.text(350, 552, f'shorter by {100*(1-c_(al)/c_(math.radians(22))):.0f}%', 36, ACT, True)
        # antagonistic joint
        th = 0.62 * (2 * s - 1)
        o = (1000, 400)
        R = 62
        base = (700, 400)
        c.line([(690, 400), o], (0.70, 0.75, 0.79), 26)
        e = (o[0] + 190 * c_(th), o[1] - 190 * s_(th))
        c.line([o, e], INK, 28)
        c.circ(*e, 24, fill=INK)
        c.circ(*o, R, fill=SENSE)
        c.circ(*o, 14, fill=WHITE)
        for sg, f in ((-1, s), (1, 1 - s)):
            y = o[1] + sg * R
            xl = o[0] - 54 - 118 * 0
            Lm = 210 - 44 * f
            Dm = 34 + 38 * f
            xa = 690
            c.line([(xa, y), (o[0], y)], INK, 5)
            xm = xa + 18 + Lm / 2
            P = [(xm - Lm / 2 + Lm * i / 30, y - Dm / 2 * min(1, 0.45 + math.sqrt(max(0, min(i / 30, 1 - i / 30)) * 6))) for i in range(31)]
            poly(c, P + [(p, 2 * y - q) for p, q in reversed(P)], ACT if f > 0.5 else (0.93, 0.62, 0.50))
            c.rrect(xa + 6, y - 14, 14, 28, 3, fill=GRY)
            c.rrect(xm + Lm / 2 - 2, y - 14, 14, 28, 3, fill=GRY)
        a = np.linspace(pi / 2, pi / 2 - 1, 2)
        c.rrect(676, 310, 14, 180, 2, fill=GRY)
        c.text(644, 590, 'like biceps and triceps in our arm', 33, INK, True)
        fr.append(c.arr())
    write_gif(fr[N // 2 :] + fr[: N // 2], GIF + 'A4_part2_slide15_topic6_mus.gif', 14, 64, dither='none')
    prev(fr, (0, 14, 26, 40))
    # simple theory of the braided muscle, r0 = 10 mm, 6 bar, angle chosen so that F(0) = 1500 N
    c2 = 9 / 11
    s2 = 1 - c2
    a = 3 * c2 / s2
    b_ = 1 / s2
    r0 = 0.01
    J['mus'] = dict(
        e=[i for i in range(0, 41)], **{str(p): [round(max(0, pi * r0 * r0 * p * 1e5 * (a * (1 - i / 100) ** 2 - b_))) for i in range(41)] for p in (2, 4, 6)}
    )
    print(
        'muscle F(0)',
        J['mus']['6'][0],
        'zero at',
        next(i for i, f in enumerate(J['mus']['6']) if f == 0),
        'angle',
        math.degrees(math.acos(math.sqrt(c2))),
        'cylinder 20 mm 6 bar',
        round(6e5 * pi * 0.01**2),
    )
json.dump(J, open(JP, 'w'), default=float)
