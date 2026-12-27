"""Ten robots mow a field of 30 strips, with a boss or without one. Every message is simulated.

Rule in both teams: whoever is free takes the nearest free strip. The difference is where the list of the strips lives.
  boss        One computer at the edge has the list. Every robot sends one report in each radio round and gets one order.
  neighbours  Every robot has its own copy of the list. In each round it sends its copy once to all robots in range,
              and they merge it with their own.
A radio round is 0.2 s (five messages per second, as in the exercise). Speed 0.6 m/s. A strip is 0.5 m wide, 9 m long: 15 s.
The radio of the boss reaches the whole field. The neighbours hear each other up to 2.5 m.
Whoever has not been heard of (also not over others) for 3 s counts as broken, and its strip becomes free again.

    python3 E1/E1_part1_mowing_team.py        prints the table and writes E1_part1_mowing_team.json
"""

import json, os, random, sys
from statistics import mean

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N, L, WIDE, LONG, V, DT, SILENT = 10, 30, 0.5, 9.0, 0.6, 0.2, 3.0
FREE, CLAIMED, DONE = 0, 1, 2


def sim(kind, seed=1, loss=0.0, reach=2.5, fail=(), boss_fail=None, plan=False, Tmax=400.0, rec=None):
    """fail: list of (robot, time). plan: the boss has divided the field before, three strips next to each other for everybody. Returns time until the whole field is mown (None: never), strips mown twice, messages"""
    r = random.Random(seed)
    x = [L * WIDE * (i + 0.5) / N + r.uniform(-0.3, 0.3) for i in range(N)]
    y = [0.0] * N  # 0 = lower end, LONG = upper end
    job, way, up = [None] * N, [0.0] * N, [True] * N
    truth = [0.0] * L  # mown part, in metres
    mown = [0] * L  # so many robots have finished this strip
    # list: strip -> [state, who, time of the claim]; heard: robot -> time of the last sign of life
    new = lambda: ([[FREE, None, 0.0] for _ in range(L)], [0.0] * N)
    lists = [new() for _ in range(N)]
    centre = new()
    order = [None] * N  # orders of the boss that have arrived
    sent = bytes_ = 0
    part = [[0.0, 0.0] for _ in range(L)]  # mown from the lower end, from the upper end
    k = 0
    alive = lambda i, t: not any(a == i and t >= b for a, b in fail)

    def nearest(lst, heard, me, t):
        free = [s for s in range(L) if lst[s][0] == FREE or (lst[s][0] == CLAIMED and lst[s][1] != me and t - heard[lst[s][1]] > SILENT)]
        return min(free, key=lambda s: (abs((s + 0.5) * WIDE - x[me]), s)) if free else None

    while k * DT <= Tmax:
        t = k * DT
        boss_ok = kind == 'boss' and (boss_fail is None or t < boss_fail)
        ok = [alive(i, t) for i in range(N)]
        # ---- radio
        if kind == 'boss':
            for i in range(N):
                if not ok[i]:
                    continue
                sent += 1  # report: my place, my job, finished or not
                bytes_ += 8
                if boss_ok and r.random() >= loss:
                    centre[1][i] = t
                    fin = done_report[i] if k else None
                    if fin is not None and centre[0][fin][0] != DONE:
                        centre[0][fin] = [DONE, i, t]
                    if job[i] is None:
                        s = next((s for s in range(L) if centre[0][s][0] == CLAIMED and centre[0][s][1] == i), None)
                        if s is None:
                            own = [q for q in range(i * L // N, (i + 1) * L // N) if centre[0][q][0] == FREE] if plan else []
                            s = min(own, key=lambda q: abs((q + 0.5) * WIDE - x[i])) if own else nearest(centre[0], centre[1], i, t)
                            if s is not None:
                                centre[0][s] = [CLAIMED, i, t]
                    if boss_ok:
                        sent += 1  # order
                        bytes_ += 8
                        if job[i] is None and r.random() >= loss:
                            order[i] = s
        else:
            msg = [([e[:] for e in lists[i][0]], lists[i][1][:]) if ok[i] else None for i in range(N)]
            for i in range(N):
                if not ok[i]:
                    continue
                sent += 1
                bytes_ += 8 + 3 * L + 2 * N  # for each strip 18 bits: free, taken or done (2), by whom (4), since which round (12); two bytes for each sign of life
                msg[i][1][i] = lists[i][1][i] = t
                for j in range(N):
                    if j == i or not ok[j] or ((x[i] - x[j]) ** 2 + (y[i] - y[j]) ** 2) ** 0.5 > reach or r.random() < loss:
                        continue
                    a, h = lists[j]
                    for q in range(N):
                        h[q] = max(h[q], msg[i][1][q])
                    for s in range(L):
                        b = msg[i][0][s]
                        if b[0] == DONE:
                            a[s] = b[:] if a[s][0] != DONE else a[s]
                        elif b[0] == CLAIMED and a[s][0] != DONE:
                            if a[s][0] == FREE:
                                a[s] = b[:]
                            elif a[s][1] != b[1]:  # two robots want it: whoever is alive and came first keeps it
                                old, neu = t - h[a[s][1]] > SILENT, t - h[b[1]] > SILENT
                                if (old and not neu) or (old == neu and (b[2], b[1]) < (a[s][2], a[s][1])):
                                    a[s] = b[:]
            for i in range(N):  # somebody else was first: give the strip up, if it has hardly begun
                if ok[i] and job[i] is not None and lists[i][0][job[i]][1] != i and lists[i][0][job[i]][0] != FREE:
                    job[i] = None
        # ---- take a job
        for i in range(N):
            if not ok[i] or job[i] is not None:
                continue
            if kind == 'boss':
                if order[i] is not None:
                    job[i], way[i], order[i] = order[i], 0.0, None
            else:
                s = nearest(*lists[i], i, t)
                if s is not None:
                    lists[i][0][s] = [CLAIMED, i, t]
                    job[i], way[i] = s, 0.0
            if job[i] is not None:
                up[i] = y[i] < LONG / 2
        if k == 0:
            done_report = [None] * N
        # ---- drive
        for i in range(N):
            if not ok[i] or job[i] is None:
                continue
            step, goal = V * DT, (job[i] + 0.5) * WIDE
            end = 0.0 if up[i] else LONG
            if abs(x[i] - goal) > 1e-9 or (way[i] == 0 and abs(y[i] - end) > 1e-9):  # to the end of the strip: along the edge
                if abs(y[i] - end) > 1e-9:
                    m = min(step, abs(y[i] - end))
                    y[i] += m if end > y[i] else -m
                else:
                    m = min(step, abs(goal - x[i]))
                    x[i] += m if goal > x[i] else -m
                continue
            way[i] = min(LONG, way[i] + step)
            y[i] = way[i] if up[i] else LONG - way[i]
            p = part[job[i]]
            p[0 if up[i] else 1] = max(p[0 if up[i] else 1], way[i])
            truth[job[i]] = min(LONG, p[0] + p[1])
            if way[i] >= LONG - 1e-9:
                mown[job[i]] += 1
                truth[job[i]] = LONG
                if kind == 'boss':
                    done_report[i] = job[i]
                else:
                    lists[i][0][job[i]] = [DONE, i, t]
                job[i] = None
        end = all(m >= LONG - 1e-9 for m in truth)
        if rec is not None and (k % rec[1] == 0 or end):
            near = [(i, j) for i in range(N) for j in range(i) if ok[i] and ok[j] and ((x[i] - x[j]) ** 2 + (y[i] - y[j]) ** 2) ** 0.5 <= reach]
            rec[0].append(dict(t=t, x=x[:], y=y[:], ok=ok, part=[p[:] for p in part], links=near, boss=boss_ok, job=job[:]))
        if end:
            return dict(time=t, twice=sum(max(0, m - 1) for m in mown), sent=sent, kb=bytes_ / 1000, done=1.0)
        k += 1
    return dict(time=None, twice=sum(max(0, m - 1) for m in mown), sent=sent, kb=bytes_ / 1000, done=sum(truth) / L / LONG)


if __name__ == '__main__':
    S = 300
    out = {}

    def case(name, kind, f=lambda r: {}, **kw):
        q = []
        for s in range(S):
            r = random.Random(1000 + s)
            q.append(sim(kind, seed=s, **kw, **f(r)))
        fin = [a['time'] for a in q if a['time'] is not None]
        o = dict(
            finished=len(fin) / S, time=mean(fin) if fin else None, lo=sorted(fin)[len(fin) // 20] if fin else None, hi=sorted(fin)[-1 - len(fin) // 20] if fin else None,
            twice=mean(a['twice'] for a in q), sent=mean(a['sent'] for a in q), kb=mean(a['kb'] for a in q), done=mean(a['done'] for a in q), done_unfinished=mean([a['done'] for a in q if a['time'] is None] or [1.0]),
        )
        out[name] = o
        print(f"{name:26}", 'finished %3.0f%%' % (100 * o['finished']), 'time', '-' if not fin else '%.1f (%.1f-%.1f)' % (o['time'], o['lo'], o['hi']), 'twice %.2f' % o['twice'], 'messages %.0f' % o['sent'], 'kB %.1f' % o['kb'], 'done %.2f' % o['done'], 'in unfinished runs %.2f' % o['done_unfinished'], flush=True)

    for p in (0, 0.3, 0.5, 0.8):
        case(f'boss loss {p}', 'boss', loss=p)
        case(f'neighbours loss {p}', 'neighbours', loss=p)
    for reach in (1.0, 1.6, 4.0, 20.0):  # 2.5 m is the radio of the exercise
        case(f'neighbours {reach} m', 'neighbours', reach=reach)
    case('boss with a plan', 'boss', plan=True)
    case('boss with a plan, one fails', 'boss', lambda r: dict(fail=[(r.randrange(N), r.uniform(5, 40))]), plan=True)
    one = lambda r: dict(fail=[(r.randrange(N), r.uniform(5, 40))])
    case('boss, one robot fails', 'boss', one)
    case('neighbours, one fails', 'neighbours', one)
    two = lambda r: dict(fail=[(a, r.uniform(5, 40)) for a in r.sample(range(N), 2)])
    case('boss, two robots fail', 'boss', two)
    case('neighbours, two fail', 'neighbours', two)
    case('boss computer fails', 'boss', lambda r: dict(boss_fail=r.uniform(5, 40)))
    json.dump(out, open(ROOT + '/E1/E1_part1_mowing_team.json', 'w'), indent=1)
