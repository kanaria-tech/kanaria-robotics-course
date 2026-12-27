"""All animations of D5.

    .venv/bin/python D5/D5_animations.py             all
    .venv/bin/python D5/D5_animations.py year sum    only these

Everything that moves is calculated: with the runs of the exercise (D5_exercise_many_years.json), with D5_world.py, which trains the same
network, or with the numbers of D5_numbers.py."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D5_draw import *  # noqa: E402,F403
from D5_numbers import BLUE, FIRST, RED, own, learn  # noqa: E402

A_ = sys.argv[1:]
do = lambda n: not A_ or n in A_
glide = lambda k, n: ease(min(1, max(0, k / n)))


def one(nets, s):
    """robot s alone"""
    n = nets.copy()
    n.W, n.b, n.v, n.c = nets.W[s:s + 1].copy(), nets.b[s:s + 1].copy(), nets.v[s:s + 1].copy(), nets.c[s:s + 1].copy()
    return n


def answer(n, p, s=0):
    return float(n.place(np.asarray(p)[None])[s, 0])


# FIGURE D5_opening_year.gif      slide "One year at work in ten seconds"
if do('year'):
    W, H, fps = 1240, 700, 10
    Y, V = RUN['blue_alarm']['year_of_seed_1'], RUN['blue_alarm']['versions_of_seed_1']
    learned = [v['week'] for v in V]
    fr = []
    d = random.Random(3)
    for r in Y:
        w = r['week']
        col = 'blue' if 13 <= w <= 26 or (w > 26 and d.random() < .5) else 'red'
        place = d.uniform(70, 250)
        good = d.random() * 100 > r['missed']
        at = place + (d.uniform(-4, 4) if good else d.choice((-1, 1)) * 55)
        for k in range(5 if w in learned else 3 if w in (12, 16, 27) else 2):
            c = card(W, H)
            c.text(40, 60, f'week {w}', 46, INK, True)
            t, tc = ('red cups, as on the first day', GRY) if w < 13 else ('blue cups arrive', ACT) if w == 13 else ('only blue cups', INK) if w <= 26 else ('red and blue cups', GRY)
            c.text(240, 58, t, 34, tc, True)
            scene(c, 40, 296, 1.9, place, col, at, ok=good, h=1.35, seed=w)
            c.rrect(720, 96, 480, 230, 12, fill=WHITE)
            c.text(746, 144, 'missed this week', 30, GRY)
            c.text(746, 212, f'{r["missed"]}', 64, ACT if r['missed'] > 15 else INK, True)
            c.text(850, 208, 'of 100 cups', 32, GRY)
            c.text(746, 292, f'version {r["version"] + (1 if w in learned and k > 2 else 0)}', 36, THINK, True)
            if w in learned:
                c.text(940, 292, 'alarm!' if k < 2 else 'it learns', 36, ACT if k < 2 else THINK, True)
            c.line([(746 - 10 + 220, 366), (746 - 19 + 220, 382), (746 - 1 + 220, 382)], THINK, 1, close=True, fill=THINK)
            c.text(980, 384, 'has learned again', 28, THINK)
            A = Axes(c, 90, 400, 1110, 220, .4, 40.6, 0, 100)
            A.frame([1, 10, 20, 30, 40], [0, 50, 100], 'week', 'missed, of 100 cups')
            for q in Y[:w]:
                X, y = A(q['week'], q['missed'])
                c.rrect(X - 10, min(y, 617), 20, max(3, 620 - y), 3, fill=ACT if q['missed'] > 15 else GRY)
                if q['week'] in learned:
                    c.line([(X, y - 26), (X - 9, y - 10), (X + 9, y - 10)], THINK, 1, close=True, fill=THINK)
            fr.append(c.arr())
    gif(fr, 'opening_year', fps, 96, hold_last=16)

# FIGURE D5_topic2_sum.gif        slide "Add up the weeks"
if do('sum'):
    W, H, fps = 1240, 700, 8
    D_ = [r['missed'] for r in RUN['few_never']['year_of_seed_7' if 'year_of_seed_7' in RUN['few_never'] else 'year_of_seed_1']][:22]
    d = random.Random(21)
    M = [2, 1, 3, 12, 2, 2, 1, 2, 13, 3, 1, 2, 7, 8, 5, 9, 6, 14, 7, 8]              # drawn below, see check
    b = lambda n, p: sum(d.random() < p for _ in range(n))
    M = [b(100, .02 if i not in (3, 8) else .11) if i < 12 else b(100, .067) for i in range(20)]
    print('missed', M)
    S, L = 0, []
    for m in M:
        S = max(0, S + min(m, 6) - 4)
        L.append(S)
    print('sum', L, 'rings in week', next(i + 1 for i, s in enumerate(L) if s > 4))
    ring = next(i for i, s in enumerate(L) if s > 4)
    fr = []
    for w in range(ring + 1):
        for k in range(4 if w >= 11 else 3):
            c = card(W, H)
            A = Axes(c, 100, 80, 760, 230, .4, 20.6, 0, 24, 27)
            c.rrect(100, A(0, 24)[1], 760, 0.1, 0)
            A.frame([], [0, 10, 20], '', 'missed in the week, of 100 cups')
            c.line([A(.4, 15), A(20.6, 15)], GRY, 3, 1, [12, 8])
            c.text(872, A(0, 15)[1] + 10, 'limit 15: silent', 30, GRY, True)
            B = Axes(c, 100, 400, 760, 200, .4, 20.6, 0, 7, 27)
            B.frame([1, 5, 10, 15, 20], [0, 2, 4, 6], 'week', 'the sum')
            c.line([B(.4, 4), B(20.6, 4)], ACT, 3, 1, [12, 8])
            c.text(872, B(0, 4)[1] + 10, 'alarm above 4', 30, ACT, True)
            for i in range(w + 1):
                X, Y_ = A(i + 1, M[i])
                c.rrect(X - 14, min(Y_, 307), 28, max(3, 310 - Y_), 3, fill=GRY if i < 12 else ACT)
                a, z = (L[i - 1] if i else 0), L[i]
                v = z if i < w else a + (z - a) * glide(k + 1, 3)
                X, Y_ = B(i + 1, v)
                c.rrect(X - 14, min(Y_, 597), 28, max(3, 600 - Y_), 3, fill=THINK if v <= 4 else ACT)
            m = M[w]
            c.text(890, 420, f'week {w + 1}', 34, INK, True)
            c.text(890, 554, f'{m} missed' + (', counts as 6' if m > 6 else ''), 31, INK)
            c.text(890, 598, f'minus 4: {min(m, 6) - 4:+d}'.replace('-', '−'), 31, THINK, True)
            if w >= 12:
                c.text(A(12.5, 0)[0] + 6, 110, 'from here on 5 of 100 cups are blue', 29, ACT, True)
            if w == ring:
                c.text(890, 650, 'It rings.', 38, ACT, True)
            fr.append(c.arr())
    gif(fr, 'topic2_sum', fps, 64, hold_last=16)

# FIGURE D5_topic4_forget.gif     slide "Forgetting takes seconds"
if do('forget'):
    W, H, fps = 1240, 700, 10
    n = one(FIRST, 0)
    new = {k: v[:1] for k, v in own(40, 1, blue=1.).items()}
    marks = [0, 1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 40, 60, 80, 100, 150, 200, 300, 400, 600, 800, 1000, 1500, 2000, 3000, 4000, 6000, 8000]
    dice, at, L = np.random.default_rng(5), 0, []
    Pr, Pb = K.picture_of(110, CUPS['red'], rnd=random.Random(3)) if False else K.picture_of(110, CUPS['red'], 1.0, random.Random(3)), K.picture_of(210, CUPS['blue'], 1.0, random.Random(4))
    for m in marks:
        if m > at:
            learn(n, new, None, m - at, dice)
            at = m
        L.append((m, float(n.share(RED)[0]), float(n.share(BLUE)[0]), answer(n, Pr), answer(n, Pb)))
    for q in L:
        print([round(v) for v in q])
    fr = []
    lim = lambda v: max(-5, min(325, v))
    for i, (m, r, b_, hr, hb) in enumerate(L):
        for k in range(4 if i < 9 else 3):
            s = glide(k + 1, 3)
            p = L[i - 1] if i else L[0]
            c = card(W, H)
            c.text(40, 58, f'after {m:,} steps with blue cups', 40, THINK, True)
            for j, (nm, pl, a0, a1, y) in enumerate((('red', 110, p[3], hr, 300), ('blue', 210, p[4], hb, 580))):
                a = lim(a0) + (lim(a1) - lim(a0)) * s
                scene(c, 40, y, 1.7, pl, nm, a, h=1.3, seed=3 + j)
            A = Axes(c, 700, 130, 500, 440, 0, len(L) - 1, 0, 100)
            A.frame([], [0, 25, 50, 75, 100], '', 'grasped, of 100 cups')
            for x, t in ((0, '0'), (8, '10'), (15, '100'), (22, '1,000'), (28, '8,000')):
                c.text(A(x, 0)[0], 606, t, 27, GRY, al='c')
            c.text(950, 650, 'steps (one step: one picture)', 30, INK, al='c')
            xs = list(range(i + 1))
            if i:
                A.line(xs, [q[1] for q in L[:i + 1]], RED_, 6)
                A.line(xs, [q[2] for q in L[:i + 1]], BLUE_, 6)
            c.circ(*A(i, r), 11, fill=RED_, stroke=WHITE, w=3)
            c.circ(*A(i, b_), 11, fill=BLUE_, stroke=WHITE, w=3)
            fr.append(c.arr())
    gif(fr, 'topic4_forget', fps, 96, hold_last=16)

# FIGURE D5_topic5_shadow.gif     slide "Shadow mode: both answer, one moves"
if do('shadow'):
    W, H, fps = 1240, 700, 10
    from D5_numbers import SCHOOL
    first = {k: v[:1] for k, v in SCHOOL.items()}
    old = one(FIRST, 0)
    new = learn(one(FIRST, 0), {k: v[:1] for k, v in own(40, 1, blue=1.).items()}, first, 8000, np.random.default_rng(8))
    d = random.Random(3)
    T = {'both': 0, 'new': 0, 'old': 0, 'none': 0}
    fr, h0 = [], 160.
    for q in range(20):
        col = 'blue' if d.random() < .4 else 'red'
        place = d.uniform(60, 260)
        p = K.picture_of(place, CUPS[col], 1.0, d)
        a, b_ = answer(old, p), answer(new, p)
        ga, gb = abs(a - place) <= 10, abs(b_ - place) <= 10
        N_ = dict(T)
        N_['both' if ga and gb else 'new' if gb else 'old' if ga else 'none'] += 1
        for k in range(6 if q < 6 else 4):
            c = card(W, H)
            done = k >= (4 if q < 6 else 2)
            mm, x0, y = 2.2, 40, 330
            c.text(40, 58, f'cup {q + 1}', 42, INK, True)
            table(c, x0, y, mm)
            cup(c, x0 + place * mm, y, mm, CUPS[col], mh=1.7)
            row(c, x0, y + 20, 20 * mm, np.clip(np.array(p) + np.repeat(np.array(K.COUNTER), 16), 0, 1), h=34)
            aa, bb = max(0, min(320, a)), max(0, min(320, b_))
            hx = h0 + (aa - h0) * glide(k + 1, 3)
            hand(c, x0 + hx * mm, y, mm, (GRN if ga else ACT) if done else INK, up=(0 if ga else 78) if done else 90, mh=1.7)
            Xb = x0 + bb * mm
            c.line([(Xb - 50 * mm, y - 6), (Xb - 50 * mm, y - 166), (Xb + 50 * mm, y - 166), (Xb + 50 * mm, y - 6)], THINK, 4, .9, [10, 8])
            c.text(40, 460, 'solid hand: the old version, it moves', 30, INK, True)
            c.text(40, 504, 'dashed hand: the new version, it only calculates', 30, THINK, True)
            z = N_ if done else T
            c.rrect(800, 84, 400, 440, 12, fill=WHITE)
            for i, (kk, t, cc) in enumerate((('both', 'both right', GRY), ('new', 'only the new one', GRN), ('old', 'only the old one', ACT), ('none', 'neither', GRY))):
                on = done and N_[kk] != T[kk]
                c.text(826, 146 + i * 104, t, 32, cc if cc != GRY else INK, True)
                c.text(1176, 152 + i * 104, f'{z[kk]}', 52, cc if cc != GRY else INK, True, 'r')
                if on:
                    c.rrect(812, 96 + i * 104, 376, 80, 8, stroke=cc, lw=4)
            c.text(40, 600, 'A person measures where the cups stood. Only the cups where the two', 30, INK)
            c.text(40, 640, 'versions differ can say which one is better.', 30, INK)
            fr.append(c.arr())
        T, h0 = N_, aa
    print(T)
    gif(fr, 'topic5_shadow', fps, 96, hold_last=14)

# FIGURE D5_topic6_steps.gif      slide "All at once, or in steps"
if do('steps'):
    W, H, fps = 1240, 700, 5
    d = random.Random(2)
    ids = list(range(1000))
    order = ids[:]
    d.shuffle(order)
    rare = set(d.sample(ids, 20))
    groups = (10, 50, 200, 1000)
    first = next(i for i, g in enumerate(groups) if rare & set(order[:g]))
    print('noticed in step', first + 1, 'robots', len(rare & set(order[:groups[first]])), '(typical: step 2, 1 robot)')
    fr = []
    for week in range(0, first + 3):
        for k in range(6 if week else 3):
            c = card(W, H)
            c.text(40, 54, f'week {week}' if week else 'before', 40, INK, True)
            for j, t in enumerate(('all at once', 'in steps: 10, 50, 200, then all')):
                x0 = 40 + j * 610
                c.text(x0, 116, t, 34, INK, True)
                last = 0 if j == 0 else first                                   # the step in which it is noticed
                g = 0 if not week else 1000 if j == 0 else groups[min(week - 1, first)]
                sent, back = set(order[:g]), week - 1 > last
                found = week - 1 == last and k >= 3 or back
                for i in ids:
                    x, y = x0 + 8 + (i % 40) * 14.2, 150 + (i // 40) * 14.2
                    if i in rare and i in sent and found:
                        c.rrect(x - 7, y - 7, 14, 14, 2, fill=mix(WHITE, ACT, .45) if back else ACT, stroke=ACT, lw=2)
                    else:
                        c.circ(x, y, 5, fill=THINK if i in sent and not back else mix(WHITE, GRY, .4))
                hurt = len(rare & sent) if found else 0
                if back:
                    c.text(x0, 556, 'the old version is back', 32, GRN, True)
                elif g:
                    c.text(x0, 556, f'new version in {g:,}', 32, THINK, True)
                c.text(x0, 604, (f'{hurt} stood still' if back else f'{hurt} stand' + ('s' if hurt == 1 else '') + ' still') if week else '', 36, ACT if hurt else GRY, True)
            c.text(40, 666, 'violet: new version      orange square: stands still, because its counter is made of glass', 29, GRY)
            fr.append(c.arr())
    gif(fr, 'topic6_steps', fps, 64, hold_last=8)
