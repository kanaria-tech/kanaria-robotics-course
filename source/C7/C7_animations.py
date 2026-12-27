"""Animations of lecture C7.   .venv/bin/python C7/C7_animations.py [name ...]
Every movement is calculated with the planner and the body of C7_exercise_without_webots.py."""
from C7_draw import *

which = sys.argv[1:]
do = lambda n: not which or n in which
N = data('C7_numbers')


def between(log, t):
    """state of robot and trolley at any time, and the plan of that moment"""
    i = min(int(t / 0.1), len(log) - 2)
    u = min(1.0, t / 0.1 - i)
    a, b = log[i], log[i + 1]
    r = [a[n] * (1 - u) + b[n] * u for n in range(1, 6)]
    tr = tuple(p * (1 - u) + q * u for p, q in zip(a[8], b[8])) if a[8] and b[8] else None
    return r, tr, a


def clock(c, t, x=1200, y=750, extra=''):
    c.text(x, y, f'{t:.1f} s{extra}', 36, INK, True, 'r')


def run_frames(log, fps=15, speed=1.6, slippery=False, plan=True, W_=W, trail=True, until=None, note=None):
    out, T = [], (until or log[-1][0])
    for f in range(int(T / speed * fps) + 1):
        t = min(f * speed / fps, T)
        r, tr, q = between(log, t)
        c = Cv(W, 776)
        k = Cafe(c, names=False, slippery=slippery)
        if trail:
            k.way([(p[1], p[2]) for p in log if p[0] <= t] + [r[:2]], ACT, 6, 0.8)
        if plan:
            k.dots(q[7][1:], THINK, 8)
        if tr:
            k.trolley(*tr)
        k.waiter(*r[:3])
        clock(c, t)
        if note:
            note(c, t)
        out.append(c.arr())
    return out


# FIGURE C7_opening_run.gif   the robot plans ten times per second and passes the trolley
if do('run'):
    res, log = logged(luck=5, trolley='crosses')
    print('run', res)
    write_gif(run_frames(log), GIF + 'C7_opening_run.gif', 15, 90, hold_last=18, hold_first=4)

# FIGURE C7_topic2_soup_swings.gif   the same push, sudden and gently rising
if do('soup'):
    from C7_exercise_without_webots import DAMP, FAST, LENGTH
    T1 = 2 * math.pi / FAST
    kinds = [('Sudden push', lambda t: 1.0 if t >= 0.5 else 0.0, RED), ('Push grows for 0.5 s', lambda t: float(np.clip((t - 0.5) / T1, 0, 1)), GRN)]
    H_, tr = 0.001, []
    for _, g, _ in kinds:
        p = q = x = v = 0.0
        o = []
        for i in range(3000):
            a = g(i * H_)
            q += H_ * (-FAST**2 * p - 2 * DAMP * FAST * q - a)
            p += H_ * q
            v += H_ * a
            x += H_ * v
            o.append((math.degrees(math.atan(-p / LENGTH)), x, a))
        tr.append(np.array(o))
        print('soup: largest', round(tr[-1][:, 0].max(), 1))
    fr = []
    for f in range(0, 75):
        i = min(int(f * 0.04 * 1000), 2999)
        c = Cv(W, 690)
        for j, (t1, _, col) in enumerate(kinds):
            X0 = j * 630
            panel(c, X0, 0, 610, 690, t1, '', col, 40)
            ang, _, a = tr[j][i]
            cx, cy, R0 = X0 + 305, 130, 150
            th = math.radians(ang)
            g = c.c
            g.save()
            g.new_sub_path(); g.arc(cx, cy, R0, 0, math.pi); g.close_path(); g.clip()
            c.line([(cx - 300, cy + 40 - 300 * math.tan(th)), (cx + 300, cy + 40 + 300 * math.tan(th)), (cx + 300, 560), (cx - 300, 560)], SOUP, 1, 1, None, True, SOUP)
            g.restore()
            g.new_sub_path(); g.arc(cx, cy, R0, 0, math.pi); c.col(INK); g.set_line_width(10); g.stroke()
            if a > 0.02:
                c.arrow(cx - 190, 330, cx - 190 + 40 + 120 * a, 330, ACT, 11, 32)
            x, y, w, h = X0 + 70, 400, 510, 200
            s = scale(x, y, w, h, 0, 3, -2, 12)
            axes(c, x, y, w, h, '', '', [(q / 3, f'{q} s') for q in range(4)], [((q + 2) / 14, str(q)) for q in (0, 5, 10)], 30)
            c.line([s(0, 5.82), s(3, 5.82)], GRY, 3, 1, [8, 10])
            if i > 20:
                c.line([s(q * H_, tr[j][q, 0]) for q in range(0, i, 12)], col, 6)
            if f > 32:
                c.text(X0 + 560, 385, f'up to {tr[j][:, 0].max():.0f}°', 38, col, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'C7_topic2_soup_swings.gif', 20, 90, hold_last=30, hold_first=4)

# FIGURE C7_topic3_improve.gif   the whole way of 9 seconds after 0 to 8 rounds of improving
if do('improve'):
    w = N['improving']['whole way']
    fr = []
    for r in range(9):
        for f in range(9 if r else 14):
            u = min(1.0, (f + 1) / 6) if r else 1.0
            a, b = w['places'][max(r - 1, 0)], w['places'][r]
            q = [(p[0] * (1 - u) + s[0] * u, p[1] * (1 - u) + s[1] * u) for p, s in zip(a, b)]
            c = Cv(W, 776)
            k = Cafe(c, names=False)
            if r:
                k.way(w['places'][0], GRY, 4, 0.6, [4, 14])
            k.way(q, THINK, 5, 0.6)
            k.dots(q, THINK, 9)
            k.waiter(*START)
            v = w['points'][r if u >= 1 else max(r - 1, 0)]
            c.text(1206, 690, f'after {r} rounds' if r != 1 else 'after 1 round', 40, INK, True, 'r')
            c.text(1206, 740, f'{v:.1f} points', 40, THINK, True, 'r')
            fr.append(c.arr())
    write_gif(fr, GIF + 'C7_topic3_improve.gif', 10, 90, hold_last=16)

# FIGURE C7_topic4_mind.gif   the colleague stops now and then: the plan changes its side twice (luck 43)
if do('mind'):
    res, log = logged(luck=43, trolley='hesitates')
    print('mind', res)
    write_gif(run_frames(log), GIF + 'C7_topic4_mind.gif', 15, 90, hold_last=18, hold_first=4)


def pair_of(name, runs, fps=15, speed=1.6, slippery=False):
    """two runs side by side with the same trolley. runs: [(heading, colour, result, log)]"""
    T = max(r[3][-1][0] for r in runs)
    fr = []
    for f in range(int(T / speed * fps) + 2):            # + 2: the last picture shows how both trips ended
        t = f * speed / fps
        c = Cv(W, 560)
        for j, (head, col, res, log) in enumerate(runs):
            X0 = j * 630
            k = Cafe(c, x0=X0 + 10, y0=72, scale=73.5, names=False, slippery=slippery)
            tt = min(t, log[-1][0])
            r, tr, q = between(log, tt)
            k.way([(p[1], p[2]) for p in log if p[0] <= tt] + [r[:2]], ACT, 5, 0.85)
            if t < log[-1][0]:
                k.dots(q[7][1:], THINK, 5)
            if tr:
                k.trolley(*tr)
            k.waiter(*r[:3])
            c.text(X0 + 6, 44, head, 38, col, True)
            if t >= log[-1][0]:
                good = res['end'] == 'served'
                c.text(X0 + 6, 520, (f"served after {res['time']:.1f} s" if good else res['end']), 38, GRN if good else RED, True)
            else:
                c.text(X0 + 6, 520, f'{tt:.1f} s', 38, INK)
        fr.append(c.arr())
    write_gif(fr, GIF + name, fps, 90, hold_last=22, hold_first=4)


# FIGURE C7_topic5_slippery.gif   the same trolley, the same slippery floor, two assumed grips
if do('slip'):
    for luck in range(1, 40):
        a, la = logged(luck=luck, trolley='crosses', floor='slippery')
        b, lb = logged(luck=luck, trolley='crosses', floor='slippery', grip=0.05)
        if a['end'].startswith('touched the tr') and b['end'] == 'served' and b['time'] < 13:
            print('slip: luck', luck, a, b)
            pair_of('C7_topic5_slippery.gif', [('assumes: grip 0.6', RED, a, la), ('assumes: grip 0.05', GRN, b, lb)], slippery=True)
            break

# FIGURE C7_topic6_two_ways.gif   the simple robot waits, the planning robot changes its way
if do('two'):
    a, la = logged(luck=43, trolley='hesitates', method='simple')
    b, lb = logged(luck=43, trolley='hesitates')
    print('two', a, b)
    pair_of('C7_topic6_two_ways.gif', [('simple: waits', SENSE, a, la), ('plans again and again', THINK, b, lb)], speed=2.0)
