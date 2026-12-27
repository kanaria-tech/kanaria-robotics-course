"""Pictures of the Go deeper part of lecture A0 (A0.G1 to A0.G10).
One of them: .venv/bin/python A0/A0_figures_go_deeper.py <name>      All: without a name"""

import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from A0_draw import *

PT = lambda q1, q2: np.c_[20 * np.cos(np.radians(q1)) + 15 * np.cos(np.radians(q1 + q2)), 20 * np.sin(np.radians(q1)) + 15 * np.sin(np.radians(q1 + q2))]

# FIGURE A0_G1_area.png
#        A0, slide "The determinant is the new area of one square" | Go deeper A0.G1
#        only this one: python3 A0/A0_figures_go_deeper.py area
if do('area'):
    c = Cv(W, H)
    for i, (n, m, d) in enumerate((('stretch', ((2, 0), (0, 1)), '2'), ('lean', ((1, 1), (0, 1)), '1'), ('mirror', ((-1, 0), (0, 1)), '−1'), ('flatten', ((1, 1), (0.5, 0.5)), '0'))):
        x, y = (i % 2) * 630, (i // 2) * 400
        o = (x + (330 if n == 'mirror' else 120), y + 320)
        s = Sheet(c, (x, y, 610, 380), o, 150, step=1, numbers=0, axes=False)
        a, b = (m[0][0], m[1][0]), (m[0][1], m[1][1])
        P = [(0, 0), a, (a[0] + b[0], a[1] + b[1]), b]
        c.line([s(p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], GRY, 4, 1, [3, 11], True)
        c.line([s(p) for p in P], THINK, 5, 0.3, None, True, THINK)
        s.arrow((0, 0), a, RED, 12, 34)
        if n != 'flatten':
            s.arrow((0, 0), b, GREEN, 12, 34)
        else:
            c.c.set_dash([])
            s.arrow((0, 0), b, GREEN, 5, 34)
        c.text(x + 22, y + 50, n, 42, INK, True)
        c.text(x + 588, y + 50, 'det = ' + d, 44, THINK, True, 'r')
    save(c, 'A0_G1_area.png')

# FIGURE A0_G1_two_axes.png
#        A0, slide "The same map, seen from other axes" | Go deeper A0.G1
#        only this one: python3 A0/A0_figures_go_deeper.py twoaxes
if do('twoaxes'):
    c = Cv(W, H)
    turn = lambda p: (0.8 * p[0] - 0.6 * p[1], 0.6 * p[0] + 0.8 * p[1])
    for i, (t, a, m) in enumerate((('axes of the paper', 0, ((1.64, 0.48), (0.48, 1.36))), ('axes of the link', math.degrees(math.atan2(0.6, 0.8)), ((2, 0), (0, 1))))):
        x = i * 630
        s = Sheet(c, (x, 0, 610, H), (x + 290, 330), 122, step=1, numbers=0, axes=False, angle=a)
        ring = [(math.cos(q / 45 * math.pi), math.sin(q / 45 * math.pi)) for q in range(91)]
        c.line([s(p) for p in ring], GRY, 5, 1, [3, 11])
        c.line([s(turn((2 * p[0], p[1]))) for p in ring], THINK, 6, 0.25, None, True, THINK)
        c.line([s(turn((2 * p[0], p[1]))) for p in ring], THINK, 6)
        c.c.set_dash([])
        for q, col in ((a, RED), (a + 90, GREEN)):
            s.arrow((0, 0), (math.cos(rad(q)), math.sin(rad(q))), col, 12, 34)
        c.rrect(x + 20, 610, 570, 150, 14, fill=WHITE)
        c.text(x + 305, 54, t, 42, INK, True, 'c')
        table2(c, x + 150, 616, m, 40, dx=140, dy=62)
    save(c, 'A0_G1_two_axes.png')

# FIGURE A0_G2_shortest.png
#        A0, slide "Too few conditions: take the shortest answer" | Go deeper A0.G2
#        only this one: python3 A0/A0_figures_go_deeper.py shortest
if do('shortest'):
    c = Cv(W, H)
    s = Sheet(c, (0, 0, W, H), (150, 640), 88, step=1, x=(0, 10), y=(0, 6), numbers=2, axes=False)
    s.axes(0, (11, 6.6), names=('a', 'b'))
    c.line([s((-1, 5.5)), s((11, -0.5))], THINK, 9)
    c.text(s((5.9, 2.4))[0], s((5.9, 2.4))[1], 'every point here gives a + 2b = 10', 40, THINK, True)
    s.arrow((0, 0), (2, 4), ACT, 13, 38)
    q = s((2, 4))
    u, v = (0.4472, 0.8944), (0.8944, -0.4472)
    k = 0.38
    c.line([s((2 - k * u[0], 4 - k * u[1])), s((2 - k * u[0] + k * v[0], 4 - k * u[1] + k * v[1])), s((2 + k * v[0], 4 + k * v[1]))], GRY, 4)
    for p, t, col, dx, dy in (((2, 4), '(2, 4): shortest, 4.5', ACT, 26, -22), ((0, 5), '(0, 5): 5', INK, 26, -26), ((10, 0), '(10, 0): 10', INK, 6, -40)):
        s.dot(p, 15, col)
        c.text(s(p)[0] + dx, s(p)[1] + dy, t, 42, col, True)
    save(c, 'A0_G2_shortest.png')

# FIGURE A0_G3_again_and_again.gif
#        A0, slide "Use the same machine again and again" | Go deeper A0.G3
#        only this one: python3 A0/A0_figures_go_deeper.py again
if do('again'):
    M = np.array([[2.0, 1.0], [1.0, 2.0]])
    st = [np.array([math.cos(rad(a)), math.sin(rad(a))]) for a in range(0, 360, 30)]
    Ms = lambda u: np.eye(2) + (M - np.eye(2)) * u

    def scene(n, u):
        c = Cv(W, H)
        c.rrect(0, 0, 780, H, 16, fill=LT)
        o, R = (390, 390), 330
        c.line([(o[0] - 370, o[1] + 370), (o[0] + 370, o[1] - 370)], ACT, 5, 1, [5, 14])
        c.line([(o[0] - 200, o[1] - 200), (o[0] + 200, o[1] + 200)], SENSE, 5, 1, [5, 14])
        T = np.linalg.matrix_power(M, n)
        for v in st:
            w = Ms(u) @ T @ v
            w = w / np.hypot(*w)
            hot = abs(abs(v[0]) - 1) < 1e-9 and v[0] > 0
            c.arrow(*o, o[0] + R * w[0], o[1] - R * w[1], THINK if hot else GRY, 11 if hot else 5, 34 if hot else 24)
        c.circ(*o, 11, fill=INK)
        x0 = 820
        c.text(x0, 70, 'The machine', 40, INK, True)
        table2(c, x0, 100, [[2, 1], [1, 2]], 50)
        c.text(x0, 330, f'used {n + (1 if u > 0.99 else 0)} times' if n + (u > 0.99) != 1 else 'used once', 46, THINK, True)
        w = Ms(u) @ T @ np.array([1.0, 0.0])
        c.text(x0, 400, f'violet arrow at {math.degrees(math.atan2(w[1], w[0])):.0f}°', 40, THINK, True)
        c.text(x0, 520, 'along the orange line:', 36, ACT, True)
        c.text(x0, 564, '3 times longer', 36, ACT, True)
        c.text(x0, 632, 'across it:', 36, SENSE, True)
        c.text(x0, 676, 'keeps its length', 36, SENSE, True)
        c.text(x0, 752, 'All arrows drawn equally long', 32, GRY)
        return c.arr()

    fr = [scene(0, 0)] * 16
    for n in range(4):
        fr += [scene(n, u) for u in move(0, 1, 24)] + [scene(n, 1)] * 12
    gif(fr, 'A0_G3_again_and_again.gif', hold=50)

# FIGURE A0_G4_gradient.png
#        A0, slide "All slopes together: the gradient" | Go deeper A0.G4
#        only this one: python3 A0/A0_figures_go_deeper.py gradient
if do('gradient'):
    import matplotlib

    matplotlib.use('Agg')
    import matplotlib.pyplot as plt

    from matplotlib import font_manager

    for q in font_manager.findSystemFonts():
        if 'Carlito' in q:
            font_manager.fontManager.addfont(q)
    plt.rcParams.update({'font.family': 'Carlito', 'font.size': 24})
    q1, q2 = np.meshgrid(np.linspace(-38, 62, 220), np.linspace(70, 128, 200))
    G_ = np.hypot(10 - (20 * np.cos(np.radians(q1)) + 15 * np.cos(np.radians(q1 + q2))), 20 - (20 * np.sin(np.radians(q1)) + 15 * np.sin(np.radians(q1 + q2))))
    fig, ax = plt.subplots(figsize=(12.4, 7.8), dpi=100)
    cs = ax.contourf(q1, q2, G_, levels=np.arange(0, 31, 2), cmap='BuPu', alpha=0.75)
    li = ax.contour(q1, q2, G_, levels=np.arange(2, 31, 2), colors='#5F6E7B', linewidths=1.2)
    ax.clabel(li, fmt='%d cm', fontsize=17)
    w = np.array(search((0, 90), (10, 20), 3))
    ax.plot(w[:, 0], w[:, 1], '-o', color='#17212B', lw=2.5, ms=8, label='the way of the loop, step 3')
    s1, s2 = slopes((0, 90), (10, 20))
    k = 22 / math.hypot(s1, s2)
    ax.annotate('', (0 + s1 * k * 0.8, 90 + s2 * k * 0.8), (0, 90), arrowprops=dict(arrowstyle='-|>', color='#D93B2B', lw=5, mutation_scale=30))
    ax.annotate('', (0 - s1 * k * 0.8, 90 - s2 * k * 0.8), (0, 90), arrowprops=dict(arrowstyle='-|>', color='#2E9E5B', lw=5, mutation_scale=30))
    ax.text(-36, 76.5, 'gradient: steepest way up', color='#D93B2B', fontsize=26, weight='bold', va='center', bbox=dict(fc='white', ec='none'), zorder=20)
    ax.text(-36, 104, 'against it: down', color='#22804A', fontsize=26, weight='bold', va='center', bbox=dict(fc='white', ec='none'), zorder=20)
    ax.plot(22.4, 102.0, 'o', ms=17, mfc='none', mec='#2E9E5B', mew=4)
    ax.set_xlabel('angle of the shoulder (degrees)')
    ax.set_ylabel('angle of the elbow (degrees)')
    ax.legend(loc='lower right', frameon=True, fontsize=22)
    ax.set_aspect('equal')
    fig.tight_layout()
    fig.savefig(AS + 'A0_G4_gradient.png')
    print('A0_G4_gradient.png')

# FIGURE A0_G5_ellipse.png
#        A0, slide "Singular values: the longest and the shortest answer" | Go deeper A0.G5
#        only this one: python3 A0/A0_figures_go_deeper.py ellipse
if do('ellipse'):
    c = Cv(W, H)
    for i, post in enumerate(((37, 53), (37, 5))):
        x = i * 630
        J = 10 * np.array(jacobian(post))
        U, S_, V = np.linalg.svd(J)
        s = Sheet(c, (x, 0, 610, H), (x + 300, 335), 33, step=2, numbers=0, axes=False)
        pts = [s(tuple(J @ np.array([math.cos(t / 60 * math.pi), math.sin(t / 60 * math.pi)]))) for t in range(121)]
        c.line(pts, THINK, 6, 0.25, None, True, THINK)
        c.line(pts, THINK, 7, 1, None, True)
        for j, col in ((0, ACT), (1, SENSE)):
            v = U[:, j] * S_[j]
            if v[1] < 0:
                v = -v
            s.arrow((0, 0), tuple(v), col, 12, 34) if S_[j] > 0.5 else c.circ(*s((0, 0)), 9, fill=col)
        c.rrect(x + 20, 600, 570, 176, 12, fill=WHITE)
        c.text(x + 305, 60, f'elbow at {post[1]}°', 46, INK, True, 'c')
        c.text(x + 40, 650, 'longest', 38, ACT, True)
        c.text(x + 330, 650, f2(S_[0]) + ' mm', 44, ACT, True, 'l')
        c.text(x + 40, 705, 'shortest', 38, SENSE, True)
        c.text(x + 330, 705, f2(S_[1]) + ' mm', 44, SENSE, True)
        c.text(x + 40, 760, 'quotient', 38, GRY, True)
        c.text(x + 330, 760, (f1 if S_[0] / S_[1] < 10 else f0)(S_[0] / S_[1]), 44, INK, True)
    save(c, 'A0_G5_ellipse.png')

# FIGURE A0_G6_line.png
#        A0, slide "Least squares: the best line through too many points" | Go deeper A0.G6
#        only this one: python3 A0/A0_figures_go_deeper.py fit
if do('fit'):
    c = Cv(W, H)
    X, Y = chart(c, (90, 70, 700, 620), (-0.5, 2.5, 0.5), (0, 5, 1), None, None, xf=f1, yf=f0)
    a, b = 1.5, 7 / 6
    c.line([(X(-0.5), Y(b - 0.5 * a)), (X(2.5), Y(b + 2.5 * a))], THINK, 10)
    for x, y in ((0, 1), (1, 3), (2, 4)):
        e = y - (a * x + b)
        sgn = 1 if e > 0 else -1
        h = abs(Y(y) - Y(a * x + b))
        c.rrect(X(x), min(Y(y), Y(a * x + b)), h, h, 0.1, fill=ACT, a=0.35)
        c.line([(X(x), Y(y)), (X(x), Y(a * x + b))], ACT, 8)
        c.circ(X(x), Y(y), 17, fill=INK)
    x0 = 830
    c.text(x0, 120, 'residuals', 40, ACT, True)
    for i, t in enumerate(('1 − 1.17 = −0.17', '3 − 2.67 = 0.33', '4 − 4.17 = −0.17')):
        c.text(x0, 185 + i * 58, t, 42, INK)
    c.text(x0, 400, 'their sum: 0', 42, THINK, True)
    c.text(x0, 460, 'their sum times x: 0', 42, THINK, True)
    c.text(x0, 580, 'squares together:', 38, ACT, True)
    c.text(x0, 632, '0.17, no line has less', 40, INK, True)
    save(c, 'A0_G6_line.png')

# FIGURE A0_G7_cloud.png
#        A0, slide "How errors travel through a formula" | Go deeper A0.G7
#        only this one: python3 A0/A0_figures_go_deeper.py cloud
if do('cloud'):
    c = Cv(W, H)
    e = np.random.default_rng(3).normal(0, 1, (1500, 2))
    J = 10 * np.array(jacobian((37, 53)))
    for i, (sg, k, t) in enumerate(((1, 13.5, 'angles ± 1°'), (10, 1.35, 'angles ± 10°'))):
        x = i * 630
        o = (x + 305, 370)
        c.rrect(x, 0, 610, H, 16, fill=LT)
        c.c.save()
        c.c.rectangle(x, 84, 610, 580)
        c.c.clip()
        p = 10 * PT(37 + sg * e[:, 0], 53 + sg * e[:, 1]) - 10 * np.array(pencil(37, 53))
        for q in p:
            c.circ(o[0] + k * q[0], o[1] - k * q[1], 5, fill=THINK, a=0.4)
        for n in (1, 2):
            el = [n * sg * J @ np.array([math.cos(u / 60 * math.pi), math.sin(u / 60 * math.pi)]) for u in range(121)]
            c.line([(o[0] + k * v[0], o[1] - k * v[1]) for v in el], ACT, 6)
        c.c.restore()
        c.text(x + 305, 58, t, 44, INK, True, 'c')
        c.text(x + 305, 716, ('dots and ellipse agree', 'the cloud is bent')[i], 42, (GRN, RED)[i], True, 'c')
        c.line([(x + 40, 640), (x + 40 + 135, 640)], INK, 6)
        c.text(x + 40, 626, ('1 cm', '10 cm')[i], 36, INK, True)
    save(c, 'A0_G7_cloud.png')

# FIGURE A0_G8_step.png
#        A0, slide "The best small step is not the smallest one" | Go deeper A0.G8
#        only this one: python3 A0/A0_figures_go_deeper.py step
if do('step'):
    c = Cv(W, H)
    X, Y = chart(c, (150, 80, 1040, 560), (-16, 0, 2), (-15, 0, 3), None, None, xf=lambda v: '', yf=lambda v: '')
    sup = lambda n: ''.join({'-': '⁻', '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹'}[q] for q in str(n))
    for v in range(-16, 1, 4):
        c.text(X(v), 684, '10' + sup(v), 36, GRY, False, 'c')
    for v in range(-15, 1, 3):
        c.text(136, Y(v) + 12, '10' + sup(v), 36, GRY, False, 'r')
    t = math.cos(1)
    hs = np.logspace(-15.5, -0.3, 160)
    for fn, col, n in ((lambda h: (math.sin(1 + h) - math.sin(1)) / h, ACT, 'one side'), (lambda h: (math.sin(1 + h) - math.sin(1 - h)) / (2 * h), THINK, 'both sides')):
        pts = [(X(math.log10(h)), Y(min(0, math.log10(max(abs(fn(h) - t), 1e-15))))) for h in hs]
        c.line(pts, col, 6)
    c.text(150, 50, 'error of the slope of sin at 1 (scale in tens)', 38, INK, True)
    c.text(1190, 740, 'step', 38, GRY, False, 'r')
    c.text(X(-13.2), Y(-1), 'digits run out', 40, RED, True)
    c.text(X(-3.6), Y(-2.2), 'one side', 42, ACT, True, 'r')
    c.text(X(-3.9), Y(-8.3), 'both sides', 42, THINK, True, 'r')
    c.text(X(-9.4), Y(-9.6), 'best near 10⁻⁸', 38, ACT, True, 'r')
    c.text(X(-7.2), Y(-12.4), 'best near 10⁻⁵', 38, THINK, True, 'r')
    save(c, 'A0_G8_step.png')

# FIGURE A0_G9_rounds.png
#        A0, slide "The limit of the step, calculated and tried" | Go deeper A0.G9
#        only this one: python3 A0/A0_figures_go_deeper.py rounds
if do('rounds'):
    c = Cv(W, H)
    X, Y = chart(c, (110, 90, 1090, 560), (0, 20, 2), (0, 160, 20), 'STEP', 'rounds until the gap is once below 1 mm', yf=f0)
    vals = [(k / 20, len(search((0, 90), (10, 20), k / 20, 400)) - 1) for k in range(6, 401)]
    vals = [(a, n, gap(search((0, 90), (10, 20), a, 400)[-1], (10, 20)) < 0.1) for a, n in vals]
    last = max(a for a, n, good in vals if good and a < 15)                 # up to here all arrive
    lucky = [(a, n) for a, n, good in vals if good and a > last]             # single steps beyond the limit
    none = [a for a, n, good in vals if not good and a < lucky[0][0]]        # between them none arrives
    assert all(good for a, n, good in vals if a <= last)
    c.rrect(X(none[0]), 90, X(none[-1]) - X(none[0]), 560, 0.1, fill=RED, a=0.10)
    c.line([(X(11.41), 90), (X(11.41), 650)], RED, 5, 1, [8, 14])
    c.line([(X(a), Y(n)) for a, n, good in vals if a <= last], THINK, 8)
    for a, n in lucky:
        if n <= 160:
            c.circ(X(a), Y(n), 9, fill=AMB)
    for a in (0.3, 3, 9, 11.45):
        n = len(search((0, 90), (10, 20), a, 400)) - 1
        c.circ(X(a), Y(n), 14, fill=ACT)
        c.text(X({0.3: 0.7, 3: 4.2, 9: 8.4, 11.45: 11.1}[a]), Y(n) + (14 if a < 1 or a > 11 else -78 if a == 3 else -30), f'step {a}: {n} rounds', 38, ACT, True, 'l' if a < 1 else 'r' if a > 11 else 'c')
        print('  step', a, n)
    for i, t in enumerate((f'{none[0]:g} to {none[-1]:g}:', 'none within', '400 rounds')):
        c.text((X(none[0]) + X(none[-1])) / 2, 330 + 48 * i, t, 38, RED, True, 'c')
    for i, t in enumerate(('above:', 'some, by luck')):
        c.text((X(none[-1]) + X(20)) / 2, 498 + 46 * i, t, 36, DAMB, True, 'c')
    c.text(X(11.41) - 16, 330, 'calculated limit 11.4', 38, RED, True, 'r')
    save(c, 'A0_G9_rounds.png')
    print('  ', len(vals), 'steps from', vals[0][0], 'to', vals[-1][0], '| all arrive up to', last, '| none from', none[0], 'to', none[-1])
    print('   beyond, by luck:', len(lucky), 'of', sum(1 for a, n, good in vals if a > none[-1]), lucky)

# FIGURE A0_G10_powers.png
#        A0, slide "Something that shrinks the faster, the more there is" | Go deeper A0.G10
#        only this one: python3 A0/A0_figures_go_deeper.py powers
if do('powers'):
    c = Cv(W, H)
    X, Y = chart(c, (130, 80, 1070, 580), (0, 5, 1), (0, 1, 0.25), 'time, counted in T', 'what is left', yf=f2)
    c.line([(X(q / 40), Y(math.exp(-q / 40))) for q in range(201)], THINK, 10)
    c.line([(X(0), Y(1)), (X(1), Y(0))], ACT, 6, 1, [6, 14])
    for n, t in ((1, '37%'), (2, '14%'), (3, '5%')):
        c.circ(X(n), Y(math.exp(-n)), 15, fill=ACT)
        c.text(X(n) + 22, Y(math.exp(-n)) - 24, t, 46, ACT, True)
    c.circ(X(math.log(2)), Y(0.5), 15, fill=SENSE)
    c.text(X(math.log(2)) + 26, Y(0.5) - 12, 'half after 0.69 T', 42, SENSE, True)
    c.text(X(2.1), Y(0.88), 'first slope: −1 / T', 42, ACT, True)
    c.line([(X(2.05), Y(0.89)), (X(0.2), Y(0.82))], GRY, 3)
    save(c, 'A0_G10_powers.png')
