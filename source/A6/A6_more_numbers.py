"""More numbers of A6: safe region (G5), limits and the sum (G8), gear play and dry friction (G9), the push test over the months and the rule (A6.6).
Writes A6/intermediate/A6_more.npz for the pictures.

    .venv/bin/python A6/A6_more_numbers.py"""

import math

import numpy as np
from A6_model import *
from A6_numbers import head, limit_delay

out = {}


def geared(target=0.0, load=0.0, gap=1.0, sensor='hand', kp=KP, ki=KI, kd=KD, strength=1.0, delay=0.02, Jm=0.03, stiff=3000.0, damp=6.0, T=6.0, push=10.0, dt=0.002, sub=40):
    """Arm behind a gear with play. gap: free angle in degrees in total. The controller reads the angle of the hand or of the motor.
    Jm: inertia of the motor, seen at the joint. The teeth are a stiff spring that only acts outside the gap."""
    J, P = float(inertia(load)), float(pull(load))
    tg, half = math.radians(target), math.radians(gap) / 2
    q = tg
    qm = tg + (half if P * math.cos(tg) > 0 else -half)
    w = wm = 0.0
    late = round(delay / dt)
    past = [(qm if sensor == 'motor' else q)] * late
    total, old = 0.0, qm if sensor == 'motor' else q
    Q, Qm = [], []
    for k in range(round(T / dt)):
        past.append(qm if sensor == 'motor' else q)
        y = past.pop(0)
        e, sp = tg - y, (y - old) / dt
        old = y
        u = strength * (kp * e + ki * total - kd * sp) + P * math.cos(y)
        if abs(u) < MOTOR:
            total += e * dt
        u = max(-MOTOR, min(MOTOR, u))
        ext = -push * HAND if 1.0 <= k * dt < 1.1 else 0.0
        for _ in range(sub):
            d = qm - q
            c = 0.0
            if d > half:
                c = max(0.0, stiff * (d - half) + damp * (wm - w))
            elif d < -half:
                c = min(0.0, stiff * (d + half) + damp * (wm - w))
            wm += dt / sub * (u - c - 0.02 * wm) / Jm
            w += dt / sub * (c + ext - P * math.cos(q) - FRICTION * w) / J
            qm += dt / sub * wm
            q += dt / sub * w
        Q.append(math.degrees(q))
        Qm.append(math.degrees(qm))
    return np.array(Q), np.array(Qm)


def sticky(stat=0.8, slide=0.5, ki=KI, kp=KP, kd=KD, load=0.5, T=40.0, dt=0.002, sub=10, start=-6.0):
    """Arm with dry friction in the joint: it needs `stat` Nm to break loose and `slide` Nm to keep moving. Weight known."""
    J, P = float(inertia(load)), float(pull(load))
    q, w, total, old = math.radians(start), 0.0, 0.0, math.radians(start)
    Q = []
    h = dt / sub
    for k in range(round(T / dt)):
        e, sp = -q, (q - old) / dt
        old = q
        u = kp * e + ki * total - kd * sp + P * math.cos(q)
        total += e * dt
        for _ in range(sub):
            net = u - P * math.cos(q) - FRICTION * w
            if w == 0.0:
                if abs(net) <= stat:
                    continue
                w = h * (net - math.copysign(slide, net)) / J
            else:
                n = w + h * (net - math.copysign(slide, w)) / J
                w = 0.0 if n * w < 0 else n
            q += h * w
        Q.append(math.degrees(q))
    return np.array(Q)


if __name__ == '__main__':
    head('A6.6 the same push every month: 0.5 kg, data that slowly gets older')
    for d in (0.02, 0.03, 0.04, 0.05, 0.06, 0.07):
        f = facts(run(load=np.array(LOADS), delay=d))
        print(f'{1000 * d:.0f} ms: past the target', f['highest'].round(1), 'within 2 deg after', f['back'].round(2), 'dip', f['dip_push'].round(1), 'works', f['works'])
    head('A6.6 the same push every month: friction, motor')
    for fr in (0.05, 0.1, 0.3, 0.6):
        f = facts(run(load=np.array(LOADS), delay=0.02, friction=fr))
        print(f'friction {fr}: past', f['highest'].round(1), 'back', f['back'].round(2), 'works', f['works'])

    head('A6.6 the rule at 70 ms and the fixed strengths at 70 ms')
    L3 = np.array(LOADS)
    for s in (0.4, 0.5, 0.58, 0.65, 0.73, 0.85, 1.0):
        print('fixed', s, facts(run(load=L3, delay=0.07, strength=s))['works'], facts(run(load=L3, delay=0.07, strength=s))['swing'].round(1))
    o = run(load=L3, delay=0.07, rule=True)
    f = facts(o)
    print('rule', f['works'], 'dips', f['dip_load'].round(1), f['dip_push'].round(1), 'back', f['back'].round(2), 'highest', f['highest'].round(1))
    m = np.linspace(0, 1.5, 61)
    ok = {name: np.array([facts(run(load=m, delay=d, **k))['works'] for d in np.arange(0, 0.1001, 0.002)]) for name, k in (('rule', dict(rule=True)), ('fixed', dict(strength=1.0)))}
    for name, w in ok.items():
        al = w.all(1)
        print(name, 'all loads 0 to 1.5 kg work up to', 2 * (np.argmin(al) - 1) if not al.all() else 100, 'ms; at 70 ms', w[35].mean().round(2))
    out['rule_t'], out['rule_q'], out['fixed_q'] = o['t'], o['q'], run(load=L3, delay=0.07, strength=0.65)['q']

    head('G5 energy that only falls: 1 kg, 45 degrees, 7 Nm, weight known, P and D, fresh data')
    # The energy is the energy of motion plus the landscape that the motor AT ITS LIMIT builds: the integral of (limited push - weight).
    J, P, tg, U = float(inertia(1.0)), float(pull(1.0)), math.radians(45), 7.0
    qs = np.radians(np.linspace(-450, 540, 99001))
    push = np.clip(KP * (tg - qs) + P * np.cos(qs), -U, U) - P * np.cos(qs)
    pot = -np.concatenate([[0], np.cumsum((push[1:] + push[:-1]) / 2 * np.diff(qs))])
    pot -= np.interp(tg, qs, pot)
    rim = math.acos(U / P)
    c = float(np.interp(rim, qs, pot))
    up = np.degrees(qs[(qs > rim) & (qs < math.radians(100)) & (pot < c)].max())
    print(f'the landscape has a rim at {math.degrees(rim):.1f} deg, {c:.3f} J above the target; from rest safe between {math.degrees(rim):.1f} and {up:.1f} deg; at the target safe up to {math.degrees(math.sqrt(2 * c / J)):.0f} deg/s')
    A, W = np.linspace(-90, 120, 211), np.linspace(-500, 500, 201)
    R = np.zeros((len(W), len(A)), bool)
    rise = 0.0
    for i, v in enumerate(W):
        o = run(load=1.0, target=45.0, motor=U, delay=0.0, ki=0.0, knows=1.0, load_at=0.0, start=A, speed0=math.radians(v), push=0, push_at=5.0, T=5.0)
        far = np.abs(o['q'] - 45).max(0) > 180
        R[i] = (np.abs(o['q'][-250:] - 45).max(0) < 2) & ~far
        e = 0.5 * J * o['w'] ** 2 + np.interp(np.radians(o['q']), qs, pot)
        rise = max(rise, float(np.diff(e, axis=0).max()))
    aa, ww = np.meshgrid(np.radians(A), np.radians(W))
    inside = (0.5 * J * ww**2 + np.interp(aa, qs, pot) < c) & (aa > rim)
    print('share of the map that comes back', R.mean().round(3), '; inside the safe set', inside.mean().round(4), '; inside the safe set all come back:', bool(R[inside].all()), f'; largest rise of the energy in one step anywhere {rise:.4f} J (steps of 2 ms)')
    z, k = R[len(W) // 2], int(np.argmin(abs(A - 45)))
    lo = k - np.argmin(z[k::-1]) + 1
    hi = k + np.argmin(z[k:]) - 1
    print('from rest: comes back directly from', A[lo], 'to', A[hi], 'deg')
    out.update(G5_A=A, G5_W=W, G5_R=R, G5_inside=inside, G5_c=c, G5_q=np.degrees(qs), G5_pot=pot)
    for motor in (6.0, 7.0, 7.5, 12.0):
        if motor < P:
            rr = math.acos(motor / P)
            pu = np.clip(KP * (tg - qs) + P * np.cos(qs), -motor, motor) - P * np.cos(qs)
            po = -np.concatenate([[0], np.cumsum((pu[1:] + pu[:-1]) / 2 * np.diff(qs))])
            print(f'   motor {motor} Nm: rim at {math.degrees(rr):.1f} deg, {np.interp(rr, qs, po) - np.interp(tg, qs, po):.3f} J high')

    head('G6 cart and pole: which starts are caught? 20 N, the cart may move 1.2 m to each side, 5 s')
    from scipy.linalg import solve_continuous_are

    Mc, mp, lp = 1.0, 0.2, 0.5
    Ac = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [0, -mp * G / Mc, 0, 0], [0, (Mc + mp) * G / Mc / lp, 0, 0]])
    Bc = np.array([[0], [0], [1 / Mc], [-1 / Mc / lp]])

    def cart(K, th, om, F=20.0, rail=1.2, T=5.0, dt=0.002, delay=0.0):
        th, om = np.array(th, float), np.array(om, float)
        x, v, ok = np.zeros(th.shape), np.zeros(th.shape), np.ones(th.shape, bool)
        queue, pk, uk = [np.stack([x, th, v, om])] * round(delay / dt), np.zeros(th.shape), np.zeros(th.shape)
        for _ in range(round(T / dt)):
            queue.append(np.stack([x, th, v, om]))
            u = np.clip(-np.tensordot(K, queue.pop(0), 1), -F, F)
            for _ in range(4):
                s_, c_ = np.sin(th), np.cos(th)
                a = (u + mp * s_ * (lp * om**2 - G * c_)) / (Mc + mp * s_ * s_)
                b = (G * s_ - a * c_) / lp
                v, om = v + dt / 4 * a, om + dt / 4 * b
                x, th = x + dt / 4 * v, th + dt / 4 * om
            pk, uk = np.maximum(pk, abs(x)), np.maximum(uk, abs(u))
            ok &= (abs(x) < rail) & (abs(th) < math.radians(88))
        return ok & (abs(th) < 0.05), pk, uk

    a = np.radians(np.arange(0, 70.05, 0.1))
    for name, Q, R_ in (('gentle', [1, 10, 1, 1], 10.0), ('hurried', [100, 10, 1, 1], 0.1)):
        X = solve_continuous_are(Ac, Bc, np.diag(Q), np.array([[R_]]))
        K = (Bc.T @ X / R_).ravel()
        A6, W6 = np.linspace(-70, 70, 141), np.linspace(-6, 6, 121)
        ok, _, _ = cart(K, *np.meshgrid(np.radians(A6), W6))
        o1, pk, uk = cart(K, a, 0 * a)
        print(f'{name}: {100 * ok.mean():.1f}% of the starts caught, from rest up to {np.degrees(a[o1].max()):.1f} deg (first loss from rest at {np.degrees(a[~o1].min()):.1f})', end='; ')
        k3 = np.argmin(abs(a - math.radians(3)))
        print(f'3 deg from rest: cart moves {pk[k3]:.2f} m, largest force {uk[k3]:.1f} N', end='; ')
        for F, rail in ((40, 1.2), (20, 0.6), (20, 5.0)):
            o1, _, _ = cart(K, a, 0 * a, F=F, rail=rail)
            print(f'{F} N, {rail} m: {np.degrees(a[~o1].min()):.1f}', end='; ')
        d_ok = [d for d in range(0, 140, 2) if cart(K, np.radians([1.0]), np.zeros(1), delay=d / 1000, T=20, rail=9)[0][0]]
        print('largest delay in the simulation', max(d_ok), 'ms')
        out[f'G6_{name}'] = ok
    out['G6_A'], out['G6_W'] = A6, W6

    head('G8 the sum and the limit of the motor')
    for pu in (8.0, 10.0):
        for cl in (True, False):
            f = facts(run(load=1.0, target=45.0, motor=7.0, delay=0.02, push=pu, clamp=cl))
            print(f'45 deg, 7 Nm, push {pu} N, stops adding: {cl}: dip load {f["dip_load"][0]:.1f}, dip push {f["dip_push"][0]:.1f}, past {f["highest"][0]:.1f}, within 2 deg after {f["back"][0]:.2f}, works {f["works"][0]}')
    for cl in (True, False):
        o = run(load=1.0, target=45.0, motor=7.0, delay=0.02, push=10.0, clamp=cl)
        out['G8_t'], out[f'G8_{"stop" if cl else "on"}'] = o['t'], o['q'][:, 0]
    head('G8 half a sample: P 20, I 40, D 3, empty hand; a program that looks every n steps against a steady delay')
    from scipy.linalg import expm
    from scipy.optimize import brentq

    def sampled(T, load=0.0, S=1.0, ki=KI):
        J = float(inertia(load))
        E = expm(np.array([[0, 1, 0], [0, -FRICTION / J, 1 / J], [0, 0, 0]]) * T)
        X = np.zeros((4, 4))
        X[:2, :2] = E[:2, :2]
        X[:2] += E[:2, 2:] @ (S * np.array([-KP - KD / T, 0, KD / T, -ki]))[None]
        X[2, 0] = 1
        X[3] = [T, 0, 0, 1]
        return abs(np.linalg.eigvals(X)).max()

    for m in LOADS:
        lim = brentq(lambda T: sampled(T, m) - 1 - 1e-12, 0.045, 0.12)
        print(f'{m:g} kg: loop time at most {1000 * lim:.1f} ms; steady delay at most {1000 * limit_delay(m, 1.0, extra=0.0):.1f} ms; with strength 0.5, 1, 2, 3:', [round(1000 * limit_delay(m, s, extra=0.0)) for s in (0.5, 1, 2, 3)])

    head('G9 gear play: 1 degree, motor inertia 0.03 kg m2 at the joint, push at 1 s')
    for tg_, name in ((0, 'arm horizontal'), (90, 'arm straight up')):
        for sensor in ('hand', 'motor'):
            for gap in (0.0, 1.0):
                Q, Qm = geared(target=tg_, gap=gap, sensor=sensor, delay=0.02)
                print(f'{name}, sensor at the {sensor}, play {gap}: hand swings {np.ptp(Q[-1000:]):.2f} deg, motor {np.ptp(Qm[-1000:]):.2f} deg, mean error {Q[-1000:].mean() - tg_:.2f}')
                if tg_ == 90 and gap:
                    for S in (1.0, 2.0):  # a longer run: a very slow swing needs time to grow
                        Q30 = geared(target=tg_, gap=gap, sensor=sensor, strength=S, T=30.0)[0]
                        print(f'      strength {S}, 30 s: hand swings {np.ptp(Q30[-1000:]):.2f} deg, mean error {Q30[-1000:].mean() - tg_:.2f}')
                if tg_ == 90 and sensor == 'hand' and gap:
                    out['G9_play'], out['G9_play_m'] = Q, Qm
                if tg_ == 0 and sensor == 'hand' and gap:
                    out['G9_flat'] = Q
    for S in (1.0, 1.5, 2.0, 2.5):
        for tg_ in (90, 0):
            r = [geared(target=tg_, gap=g_, strength=S) for g_ in (0.0, 1.0)]
            print(f'strength {S}, target {tg_} deg, 20 ms, sensor at the hand: swing without play {np.ptp(r[0][0][-1000:]):.2f}, with 1 deg of play {np.ptp(r[1][0][-1000:]):.2f} deg')
            if S == 2.0:
                out[f'G9_{tg_}_none'], out[f'G9_{tg_}_play'] = r[0][0], r[1][0]
    head('G9 dry friction 0.8 Nm to break loose, 0.5 Nm while it slides, 0.5 kg known')
    for ki in (0.0, 40.0):
        Q = sticky(ki=ki)
        end = Q[len(Q) // 2 :]
        cr = np.where(np.diff(np.sign(end)) != 0)[0]
        print(f'I {ki}: rests or swings between {end.min():.2f} and {end.max():.2f} deg; sign changes in the last 20 s: {len(cr)}')
        out[f'G9_dry_{ki:.0f}'] = Q
    print('largest rest angle without I: 0.8 Nm / 20 Nm per rad =', round(math.degrees(0.8 / 20), 1), 'deg')
    # curves for the native charts of the deck: time from 3.8 s on, thinned
    import json

    th = lambda y, n=10, a=1900, b=3200: [round(float(v), 2) for v in np.asarray(y)[a:b:n]]
    js = dict(t=th(out['rule_t'] - 4), rule=[th(out['rule_q'][:, i]) for i in range(3)], fixed=[th(out['fixed_q'][:, i]) for i in range(3)])
    js['full_t'] = th(out['rule_t'], 20, 0, 4001)
    js['full_rule'] = [th(out['rule_q'][:, i], 20, 0, 4001) for i in range(3)]
    js['full_fixed'] = [th(out['fixed_q'][:, i], 20, 0, 4001) for i in range(3)]
    js['windup'] = [th(out['G8_stop'], 10, 1900, 3600), th(out['G8_on'], 10, 1900, 3600)]
    js['windup_t'] = th(out['G8_t'] - 4, 10, 1900, 3600)
    js['play_t'] = [round(0.01 * i, 2) for i in range(0, 300)]
    for k in ('G9_90_none', 'G9_90_play', 'G9_0_play'):
        js[k] = th(out[k], 5, 400, 1900)
    js['dry_t'] = [round(0.2 * i, 1) for i in range(200)]
    js['dry_0'], js['dry_40'] = th(out['G9_dry_0'], 100, 0, 20000), th(out['G9_dry_40'], 100, 0, 20000)
    months = [0.02, 0.03, 0.04, 0.05]
    js['months'] = [[round(float(v), 1) for v in facts(run(load=np.array(LOADS), delay=d))['highest']] for d in months]
    json.dump(js, open('A6/A6_more_data.json', 'w'))
    np.savez('A6/intermediate/A6_more.npz', **out)
