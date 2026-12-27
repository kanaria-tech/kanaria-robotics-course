import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import json

do = do_(sys.argv[1:])


def mix(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


def bar(c, x, y, w, h, col, a=1):
    c.rrect(x, y, max(w, 0.5), h, min(6, h / 2, max(w, 0.5) / 2), fill=col, a=a)


def wob(c, x, y, th, s=1.0, col=SENSE):
    """balancing robot side view, wheel centre at x,y; th leans to the right"""
    k = c.c
    k.save()
    k.translate(x, y)
    c.circ(0, 0, 36 * s, fill=INK)
    [c.line([(0, 0), (29 * s * c_(x * 0.03 + a), 29 * s * s_(x * 0.03 + a))], AMB, 5 * s) for a in (0, 2.094, 4.189)]
    c.circ(0, 0, 8 * s, fill=WHITE)
    k.rotate(th)
    c.rrect(-34 * s, -52 * s, 68 * s, 46 * s, 8, fill=col)
    c.line([(-8 * s, -50 * s), (-8 * s, -240 * s)], GRY, 9 * s)
    c.line([(8 * s, -50 * s), (8 * s, -240 * s)], GRY, 9 * s)
    c.rrect(-20 * s, -160 * s, 40 * s, 62 * s, 5, fill=THINK)
    c.rrect(-9 * s, -140 * s, 18 * s, 20 * s, 3, fill=AMB)
    c.rrect(-62 * s, -252 * s, 124 * s, 12 * s, 4, fill=INK)
    c.rrect(-17 * s, -290 * s, 34 * s, 38 * s, 5, fill=WHITE, stroke=GRY, lw=3)
    k.restore()


# ---- always slow against mostly fast (computed with the same model as the exercise)

# FIGURE D4_part1_topic4_late.gif
#        D4, part 1, slide "Fast is not the same as punctual" | topic D4.4 Real-time behaviour
#        only this one: python3 D4/D4_part1_animations_real_time.py late
if do('late'):
    import D4_part1_balancing_robot as bal

    J = json.load(open((ROOT + '/D4/D4_part1_balancing_robot.json')))
    N_ = bal.Net([np.array(w) for w in J['W']], [np.array(b) for b in J['b']])
    T = 9.2
    ps = [(1.6, 1.7), (4.2, -1.7), (6.6, 1.7)]
    bal.ref = lambda t: 0.0

    class Lg(list):
        pass

    def go(comp, spike):
        L = Lg()
        r = np.random.default_rng(2)
        PZ = [0.6, 1.95, 2.7, 3.4, 4.19, 5.3, 6.1, 6.63, 7.6, 8.4, 9.9] if spike else [99]
        bal.pauses = lambda e, T_, seed=1: list(PZ) + [99]
        q = bal.sim(N_, T=T, period=max(0.01, comp), comp=comp, spike=spike, push=ps, log=L)
        return q, np.array(L)

    a, A = go(0.015, 0.0)
    b, B = go(0.002, 0.12)
    print('constant 15 ms', a, 'fast with pauses', b)
    W, H = 1240, 820
    fr = []
    dt = A[1, 0] - A[0, 0]
    every = 3
    n = len(A)
    PZ = [0.6, 1.95, 2.7, 3.4, 4.19, 5.3, 6.1, 6.63, 7.6, 8.4]
    gx = B[-1]
    for f in range(0, n, every):
        t = A[f, 0]
        c = Cv(W, H)
        for j, (L, nm, sub, col, dead) in enumerate(
            ((A, 'Always 15 ms', 'average 15 ms, worst 15 ms', SENSE, None), (B, 'Mostly 2 ms', 'average 3.3 ms, worst 122 ms', ACT, b['fell']))
        ):
            x0 = j * 630
            c.rrect(x0 + 1, 1, 608, H - 2, 18, fill=LT)
            c.text(x0 + 24, 52, nm, 42, col, True)
            c.text(x0 + 24, 92, sub, 31, GRY)
            q = L[min(f, len(L) - 1)]
            th = q[1]
            x = x0 + 305 + np.clip(q[2], -1.1, 1.1) * 190
            if dead and t >= dead:
                u = min(1, (t - dead) / 0.25)
                sg = np.sign(q[1])
                th = sg * (abs(q[1]) + (1.53 - abs(q[1])) * u * u)
                x = x + (x0 + (400 if sg < 0 else 200) - x) * ease(u)
            c.line([(x0 + 24, 520), (x0 + 586, 520)], INK, 4)
            wob(c, x, 484, th, 1.18)
            for tp, dv in ps:
                if -0.05 < t - tp < 0.45:
                    s = np.sign(dv)
                    yy = 170
                    c.arrow(x - s * 190, yy, x - s * 78, yy, ACT, 14, 34)
                    c.text(x - s * 150, yy - 34, 'push', 30, ACT, True, 'c')
            if dead and t >= dead:
                c.text(x0 + 586, 52, 'fell', 44, ACT, True, 'r')
            elif t > 7.6:
                c.text(x0 + 586, 52, 'stands', 44, GRN, True, 'r')
            # answers of the computer as marks
            X = lambda v: x0 + 24 + 562 * v / T
            c.text(x0 + 24, 584, 'answers of the computer (one line for several)', 27, GRY)
            c.line([(X(0), 668), (X(T), 668)], LINE, 3)
            if j == 0:
                k = np.arange(0, min(t, T), 0.06)
                [c.line([(X(v), 630), (X(v), 668)], SENSE, 3) for v in k]
            else:
                for v in np.arange(0, min(t, dead or T), 0.06):
                    if not any(z <= v < z + 0.12 for z in PZ):
                        c.line([(X(v), 630), (X(v), 668)], SENSE, 3)
                for z in PZ:
                    if z < min(t, dead or T):
                        bar(c, X(z), 630, max(5, X(z + 0.12) - X(z)), 38, ACT)
            for tp, dv in ps:
                if t >= tp:
                    c.line([(X(tp), 678), (X(tp), 712)], INK, 5)
                    c.text(X(tp), 744, 'push', 28, INK, al='c')
            if j == 1:
                c.text(x0 + 24, 794, 'orange: the computer was busy, 0.12 s', 29, ACT)
            else:
                c.text(x0 + 24, 794, 'an answer every 15 ms, without a gap', 29, SENSE)
        fr.append(c.arr())
    print(len(fr))
    write_gif(fr, GIF + 'D4_part1_topic4_late.gif', 16, 80, dither='none', hold_last=30)
# ---- measured loop of 1 kHz

# FIGURE D4_part1_topic4_timer.gif
#        D4, part 1, slide "One thousand appointments per second, measured" | topic D4.4 Real-time behaviour
#        only this one: python3 D4/D4_part1_animations_real_time.py jit
if do('jit'):
    W, H = 1240, 700
    a = np.load((ROOT + '/D4/intermediate/jit_normal.npy'))
    b = np.load((ROOT + '/D4/intermediate/jit_fifo.npy'))
    fr = []
    X = lambda v: 90 + np.clip(np.log10(np.maximum(v, 10) / 10) / 3.1, 0, 1) * 1100
    r = np.random.default_rng(0)
    steps = np.unique(np.r_[np.geomspace(20, 60000, 58).astype(int)])
    ed = np.geomspace(10, 12600, 75)
    for k in steps:
        c = Cv(W, H)
        for j, (d, nm, col) in enumerate(((a, 'Ordinary program', ACT), (b, 'The same program with high priority', SENSE))):
            y0 = j * 352
            c.rrect(1, y0 + 1, W - 2, 346, 18, fill=LT)
            c.text(28, y0 + 48, nm, 36, col, True)
            v = d[:k]
            h = np.histogram(v, ed)[0]
            base = y0 + 282
            lm = np.log10(60001)
            c.rrect(X(1000), y0 + 66, 1212 - X(1000), 216, 4, fill=mix(LT, ACT, 0.13))
            c.text(X(1000) + 12, y0 + 100, 'too late', 30, ACT, True)
            for i, q in enumerate(h):
                if q:
                    bar(c, X(ed[i]) + 1, base - np.log10(q + 1) / lm * 180, max(3, X(ed[i + 1]) - X(ed[i]) - 3), np.log10(q + 1) / lm * 180, col)
            c.line([(80, base), (1212, base)], INK, 3)
            for v_, l in ((10, '0.01 ms'), (100, '0.1 ms'), (1000, '1 ms'), (10000, '10 ms')):
                c.line([(X(v_), base), (X(v_), base + 9)], INK, 3)
                c.text(X(v_), base + 38, l, 28, GRY, al='c')
            c.text(1212, y0 + 48, f'{k:,} loops,  {int((v>1000).sum()):,} too late,  worst {v.max()/1000:.1f} ms', 33, INK, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part1_topic4_timer.gif', 10, 64, dither='none', hold_last=30)


# ---- one processor, three tasks: one after the other against priorities. exact simulation in steps of 0.05 ms
def simulate(tasks, T, prio, dt=0.05):
    """tasks: (name, period, work). returns per step the running task, and finished jobs (task, release, end)"""
    q = []
    run = []
    done = []
    n = int(round(T / dt))
    cur = None
    for i in range(n):
        t = i * dt
        for k, (nm, P, Cw) in enumerate(tasks):
            if abs((t + 1e-9) % P) < dt / 2:
                q.append([k, t, Cw])
        if prio:
            q.sort(key=lambda z: (z[0], z[1]))
            cur = q[0] if q else None
        elif cur is None or cur[2] <= 1e-9:
            cur = min(q, key=lambda z: z[1]) if q else None
        run.append(cur[0] if cur else -1)
        if cur:
            cur[2] -= dt
            if cur[2] <= 1e-9:
                done.append((cur[0], cur[1], t + dt))
                q.remove(cur)
                cur = None
    return run, done


TK = [('Wheels', 5, 1.0), ('Balance', 10, 2.0), ('Camera', 40, 14.0)]

# FIGURE D4_part1_topic4_three_jobs.gif
#        D4, part 1, slide "The urgent one may interrupt" | topic D4.4 Real-time behaviour
#        only this one: python3 D4/D4_part1_animations_real_time.py sched
if do('sched'):
    W, H = 1240, 800
    T = 80
    A = simulate(TK, T, False)
    B = simulate(TK, T, True)
    fr = []
    X = lambda t: 210 + t / T * 1000
    COL = [ACT, AMB, SENSE]
    for nm, (r_, d) in (('one after the other', A), ('priorities', B)):
        print(
            nm,
            [
                (TK[k][0], max(e - s for q, s, e in d if q == k), sum(e - s > TK[k][1] + 1e-6 for q, s, e in d if q == k), sum(q == k for q, _, _ in d))
                for k in range(3)
            ],
            'busy',
            sum(x >= 0 for x in r_) / len(r_),
        )
    for t in list(np.linspace(0, T, 81)):
        c = Cv(W, H)
        for j, (nm, (run, d)) in enumerate((('One after the other', A), ('The urgent one may interrupt', B))):
            y0 = j * 402
            c.rrect(1, y0 + 1, W - 2, 396, 18, fill=LT)
            c.text(28, y0 + 50, nm, 38, INK, True)
            late = sum(1 for k, s, e in d if e <= t + 1e-6 and e - s > TK[k][1] + 1e-6)
            c.text(1212, y0 + 50, f'{late} deadlines missed', 36, ACT if late else GRN, True, 'r')
            for k in range(3):
                y = y0 + 90 + k * 92
                c.text(28, y + 38, TK[k][0], 34, COL[k], True)
                c.text(28, y + 68, f'every {TK[k][1]} ms', 28, GRY)
                c.line([(X(0), y + 62), (X(T), y + 62)], LINE, 3)
                for s in np.arange(0, min(t, T - 0.1) + 0.01, TK[k][1]):
                    c.line([(X(s), y + 2), (X(s), y + 62)], GRY, 2, 0.6)
                i = 0
                n = int(round(t / 0.05))
                while i < min(n, len(run)):
                    if run[i] == k:
                        e = i
                        while e < min(n, len(run)) and run[e] == k:
                            e += 1
                        bar(c, X(i * 0.05), y + 14, X(e * 0.05) - X(i * 0.05) - 1, 46, COL[k])
                        i = e
                    else:
                        i += 1
                for q, s, e in d:
                    if q == k and e <= t + 1e-6 and e - s > TK[k][1] + 1e-6:
                        x = X(e)
                        c.line([(x - 10, y - 4), (x + 10, y + 16)], ACT, 5)
                        c.line([(x - 10, y + 16), (x + 10, y - 4)], ACT, 5)
            c.line([(X(t), y0 + 84), (X(t), y0 + 356)], INK, 3, 0.6)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part1_topic4_three_jobs.gif', 10, 64, dither='none', hold_last=30)
# ---- priority inversion

# FIGURE D4_part1_topic4_key.gif
#        D4, part 1, slide "The key that restarted a spacecraft" | topic D4.4 Real-time behaviour
#        only this one: python3 D4/D4_part1_animations_real_time.py inv
if do('inv'):
    W, H = 1240, 860
    fr = []
    COL = [ACT, AMB, SENSE]
    NM = [('Bus task', 'high priority'), ('Radio task', 'middle'), ('Weather task', 'low priority')]
    T = 60

    def inv(inherit):
        # weather holds the lock from t=4, needs 8 units of work with the lock; bus task arrives at 8 and needs the lock; radio arrives 10, works 34
        run = []
        wl = 8
        wr = 34
        wb = 6
        lock = False
        state = []
        end = None
        for t in range(T):
            want = [t >= 8 and wb > 0, t >= 10 and wr > 0, (t >= 2 and wl > 0)]
            blocked = want[0] and want[2] and t >= 4  # bus waits for the lock of the weather task
            if t < 4 and want[2]:
                run.append(2)
                state.append(False)
                continue
            if want[0] and not blocked:
                run.append(0)
                wb -= 1
                state.append(False)
            elif inherit and blocked:
                run.append(2)
                wl -= 1
                state.append(True)
            elif want[1]:
                run.append(1)
                wr -= 1
                state.append(blocked)
            elif want[2]:
                run.append(2)
                wl -= 1
                state.append(blocked)
            else:
                run.append(-1)
                state.append(False)
            if wb == 0 and end is None:
                end = t + 1
        return run, state, end

    A, B = inv(False), inv(True)
    print('bus finished without', A[2], 'with', B[2])
    X = lambda t: 270 + t / T * 940
    DL = 36
    for t in range(T + 1):
        c = Cv(W, H)
        for j, (nm, (run, bl, end)) in enumerate((('As launched', A), ('After the repair: whoever holds the key borrows the priority', B))):
            y0 = j * 432
            c.rrect(1, y0 + 1, W - 2, 424, 18, fill=LT)
            c.text(28, y0 + 50, nm, 36, INK, True)
            for k in range(3):
                y = y0 + 82 + k * 96
                c.text(28, y + 36, NM[k][0], 33, COL[k], True)
                c.text(28, y + 66, NM[k][1], 28, GRY)
                c.line([(X(0), y + 62), (X(T), y + 62)], LINE, 3)
                for i in range(min(t, T if j else DL)):
                    if run[i] == k:
                        k_ = c.c
                        k_.rectangle(X(i), y + 12, X(i + 1) - X(i) + 0.6, 48)
                        c.col(COL[k])
                        k_.fill()
                    if k == 0 and bl[i]:
                        k_ = c.c
                        k_.rectangle(X(i), y + 30, X(i + 1) - X(i) + 0.6, 12)
                        c.col(COL[0], 0.35)
                        k_.fill()
            if t > 10:
                c.text(X(9), y0 + 82 + 22, 'waits for the key', 28, ACT) if (bl[min(t, T) - 1] and j == 0) or (j == 0) else None
            c.line([(X(DL), y0 + 74), (X(DL), y0 + 372)], INK, 4, 0.8, [4, 10])
            c.text(X(DL), y0 + 406, 'latest time', 29, INK, True, 'c')
            if j == 0 and t >= DL:
                c.text(X(DL) + 18, y0 + 134, 'watchdog: restart', 36, ACT, True)
            if j == 1 and t >= end:
                c.text(1212, y0 + 126, 'finished in time', 34, GRN, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part1_topic4_key.gif', 10, 64, dither='none', hold_last=30)
