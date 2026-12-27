"""C8: pictures of the Go deeper slides.
    .venv/bin/python C8/C8_figures_deeper.py [name ...]        without names: all"""
import os
import sys

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from C8_draw import *  # noqa: E402,F403

todo = sys.argv[1:]
do = lambda n: not todo or n in todo
M = NUM['museum']

if do('G1_deadline'):
    c = card(1240, 620)
    ax = Axes(c, 130, 80, 1060, 420, 8, 40, 0, 100, 32)
    D = {int(k): v for k, v in NUM['wet']['deadline'].items()}
    ax.frame((10, 14, 20, 25, 30, 40), (0, 50, 100), 'steps that are left', 'best chance to arrive dry and in time', yf=lambda v: f'{v}%')
    ks = sorted(D)
    ax.line(ks, [D[k] for k in ks], THINK, 6)
    for a, z, col in ((10, 13.5, ACT), (13.5, 21.5, GRN), (21.5, 40, SENSE)):       # the best first step changes at 14 and at 22 steps
        x0, x1, y0, y1 = ax(a, 0)[0], ax(z, 0)[0], ax(0, 100)[1], ax(0, 0)[1]
        c.rrect(x0, y0, x1 - x0, y1 - y0, 1, fill=col, a=0.10)
    for k in (10, 14, 20, 30):
        X, Y = ax(k, D[k])
        c.circ(X, Y, 13, fill=THINK, stroke=WHITE, w=3)
        c.text(X + 20, Y + 38, f'{D[k]:.0f}%', 36, INK, True)
    for x, a, b, col in ((11.75, 'above', 'the stairs', ACT), (17.5, 'below', 'the stairs', GRN), (31, 'first one step away', 'from the stairs', SENSE)):
        c.text(ax(x, 0)[0], ax(0, 88 if x < 20 else 34)[1], a, 32, col, True, al='c')
        c.text(ax(x, 0)[0], ax(0, 79 if x < 20 else 25)[1], b, 32, col, True, al='c')
    save(c, 'G1_deadline')

if do('G2_lines'):
    c = card(1240, 640)
    L = NUM['lines']['first'][2]                    # up to three looks
    ax = Axes(c, 120, 70, 1060, 440, 0, 100, 0, 400, 32)
    ax.frame((0, 20, 50, 80, 100), (0, 100, 200, 300), 'belief: north', 'price of each plan', xf=lambda v: f'{v}%', yf=lambda v: f'{v} s')
    b = np.linspace(0, 1, 201)
    for a, z in L:
        y = a + (z - a) * b
        k = y <= 312
        ax.line(100 * b[k], y[k], GRY, 3, 0.75)
    env = np.min([a + (z - a) * b for a, z in L], 0)
    ax.line(100 * b, env, THINK, 9)
    c.text(*ax(50, 372), 'grey: one plan each', 34, GRY, True, al='c')
    c.text(*ax(50, 332), 'violet: the cheapest plan at each belief', 34, THINK, True, al='c')
    save(c, 'G2_lines')

if do('G3_wald'):
    c = card(1240, 620)
    W = NUM['wald']
    for i, k in enumerate(('2', '3', '4', '5')):
        y = 78 + i * 130
        q = W[k]
        c.text(230, y + 62, f"{q['wrong']:.1f}%", 40, INK, True, al='r')
        c.rrect(260, y, 34 * q['mean_looks'], 48, 6, fill=THINK)
        c.text(260 + 34 * q['mean_looks'] + 14, y + 38, f"{q['mean_looks']:.1f}", 36, THINK, True)
        c.rrect(260, y + 54, 34 * q['fixed_looks'], 48, 6, fill=mix(GRY, WHITE, 0.3))
        c.text(260 + 34 * q['fixed_looks'] + 14, y + 92, str(q['fixed_looks']), 36, GRY, True)
    c.text(230, 50, 'mistakes', 32, INK, al='r')
    c.rrect(780, 60, 34, 34, 4, fill=THINK)
    c.text(826, 88, 'stops by itself (average)', 32, INK)
    c.rrect(780, 114, 34, 34, 4, fill=mix(GRY, WHITE, 0.3))
    c.text(826, 142, 'number fixed before', 32, INK)
    save(c, 'G3_wald')

if do('G4_gain'):
    c = card(1240, 640)
    ax = Axes(c, 120, 70, 1060, 440, 0, 100, 0, 1.05, 32)
    ax.frame((0, 20, 50, 80, 100), (0, 0.5, 1), 'belief: north, before the look', 'expected information (bits)', xf=lambda v: f'{v}%', yf=lambda v: f'{v:g}')
    b = np.linspace(0.001, 0.999, 199)
    ax.line(100 * b, [H((q, 1 - q)) for q in b], GRY, 4, dash=[12, 10])
    for e, col in ((0.95, SENSE), (0.8, THINK), (0.6, ACT)):
        ax.line(100 * b, [gain(float(q), e) for q in b], col, 7)
        c.text(*ax(50, gain(.5, e) + 0.03), f'{100 * e:.0f}%', 36, col, True, al='c')
    c.text(*ax(15, 0.72), 'all that is missing', 34, GRY, True, al='r')
    save(c, 'G4_gain')

if do('G7_samples'):
    c = card(1240, 620)
    ax = Axes(c, 130, 80, 1060, 410, 7, 150000, 0, 235, 32, logx=True)
    ax.frame((10, 100, 1000, 10000, 100000), (0, 100, 200), 'simulated evenings before each decision', 'price of the evening', yf=lambda v: f'{v} s')
    S = {int(k): v['price'] for k, v in NUM['search'].items()}
    ax.line((7, 150000), (57.69, 57.69), THINK, 5, dash=[14, 11])
    c.text(*ax(8, 32), 'exact: 57.7 s', 36, THINK, True)
    ks = sorted(S)
    ax.line(ks, [S[k] for k in ks], ACT, 6)
    for k in ks:
        X, Y = ax(k, S[k])
        c.circ(X, Y, 13, fill=ACT, stroke=WHITE, w=3)
        c.text(X + (26 if k == ks[0] else 10), Y + (8 if k == ks[0] else -24), f'{S[k]:.0f} s', 36, INK, True)
    save(c, 'G7_samples')

if do('G9_views'):
    c = card(1240, 660)
    V = EXP['views']
    ax = Axes(c, 130, 70, 700, 460, 1, 8, 0, 100, 32)
    ax.frame(range(1, 9), (0, 50, 95), 'pictures', 'outline that is seen', yf=lambda v: f'{v}%')
    st = (('oracle', 'knows the statue already', GRY), ('third', 'a third of the round further', GRN), ('expected', 'where most is unknown', THINK), ('random', 'random', AMB), ('small', '30° further each time', REDA))
    for i, (n, t, col) in enumerate(st):
        ax.line(range(1, 9), V[n]['mean'], col, 6, dash=[12, 10] if n == 'oracle' else None)
        y = 130 + i * 92
        c.line([(862, y - 10), (908, y - 10)], col, 7, dash=[12, 10] if n == 'oracle' else None)
        c.text(920, y, t, 27, INK)
        c.text(920, y + 34, f"{V[n]['mean'][2]:.0f}% after three", 27, GRY)
    save(c, 'G9_views')

if do('G10_width'):
    from C8_explore import drive_coast  # noqa: E402
    c = card(1240, 620)
    C = EXP['coast']
    ax = Axes(c, 130, 80, 1060, 410, 0, 10.4, 0, 22, 32)
    ax.frame((0, 2, 4, 6, 8, 10), (0, 10, 20), 'way driven (m)', 'usual error across the way (cm)')
    for n, col, t, p in (('straight', REDA, 'straight', (4.2, 16.5)), ('planned', GRN, 'past the statue', (8.2, 2.6))):
        tr = drive_coast([tuple(q) for q in C[n]['path']], 10, np.random.default_rng(1))[3]
        ax.line([a for a, _ in tr], [100 * s for _, s in tr], col, 7)
        c.text(*ax(*p), t, 36, col, True, al='r')
    ax.line((0, 10.4), (20, 20), GRY, 3, dash=[10, 9])
    c.text(*ax(0.1, 20.6), 'room on each side of the door: 20 cm', 32, GRY, True)
    save(c, 'G10_width')

if do('G11_risk'):
    c = card(1240, 640)
    Q = M['risk']
    ax = Axes(c, 130, 80, 1060, 440, 0.6, 5.4, 0, 680, 32)
    ax.frame((1, 2, 3, 4, 5), (0, 200, 400, 600), 'stops at a lead of', 'price of the evening (s)')
    for n, col, t, at in (('cvar95', REDA, 'mean of the worst 5%', (3.05, 330)), ('q95', AMB, 'not passed on 95%', (0.75, 400)), ('mean', THINK, 'average', (1.15, 160))):
        v = [Q[str(k)][n] for k in range(1, 6)]
        ax.line(range(1, 6), v, col, 6)
        ax.dots(range(1, 6), v, 12, col)
        c.text(*ax(*at), t, 36, col if n != 'q95' else (0.72, 0.46, 0.05), True)
    save(c, 'G11_risk')

if do('G12_equal'):
    c = card(1240, 620)
    S = NUM['sure']['equal_answers']
    ax = Axes(c, 130, 80, 1060, 410, 0.6, 8.4, 50, 100, 32)
    ax.frame(range(1, 9), (50, 60, 70, 80, 90, 100), 'number of equal answers from the same place', 'belief: north', yf=lambda v: f'{v}%')
    for n, col in (('simple', REDA), ('knows', GRN)):
        v = [S[str(k)][n] for k in range(1, 9)]
        ax.line(range(1, 9), v, col, 6)
        ax.dots(range(1, 9), v, 12, col)
    c.text(*ax(3.2, 93.8), 'counts every look as new', 36, REDA, True)
    c.text(*ax(4.6, 71), 'knows about the reflection', 36, GRN, True)
    for k in (2, 8):
        X, Y = ax(k, S[str(k)]['knows'])
        c.text(X, Y + 48, f"{S[str(k)]['knows']:.1f}%", 34, INK, True, al='c')
    save(c, 'G12_equal')
