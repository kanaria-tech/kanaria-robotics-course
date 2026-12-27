import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from D2_shared_drawing_helpers import *

W, H = 1240, 640

# FIGURE D2_part1_topic2_days.gif
#        D2, part 1 "Thirty-four days in twenty minutes" | topic D2.2 Learning to walk
#        only this one: python3 D2/D2_part1_animations_deep_rl_and_models.py days
if do('days'):
    n = 64
    s = 8.2
    rng = np.random.default_rng(1)
    ph = rng.random((n, n))
    fr = []
    N = 60
    tot = 1500 * 98304 / 50 / 86400
    print('days', tot)
    for k in range(1, N + 1):
        u = k / N
        c = Cv(W, H)
        panel(c, 0, 610, H, '4,096 robots practise at the same time', 'every point is one robot')
        for i in range(n):
            for j in range(n):
                t = (ph[i, j] + k * 0.09) % 1
                ok = t < 0.12 + 0.86 * u**0.6
                c.rrect(30 + j * s, 102 + i * s, s - 2, s - 2, 2, fill=GRN if ok else ACT)
        panel(c, 630, 610, H, 'Two clocks', '')
        c.text(654, 150, 'practice of all robots together', 30, GRY)
        c.text(654, 232, f'{tot*u:.0f} days', 84, THINK, True)
        for d in range(34):
            x, y = 654 + (d % 17) * 33, 256 + (d // 17) * 36
            c.rrect(x, y, 28, 30, 5, fill=THINK if d < tot * u else (0.84, 0.86, 0.90))
        c.text(654, 400, 'time on the clock of the laboratory', 30, GRY)
        c.text(654, 482, f'{20*u:.0f} minutes', 84, ACT, True)
        c.rrect(654, 512, 560, 26, 8, fill=(0.84, 0.86, 0.90))
        c.rrect(654, 512, 560 * 20 * u / 60 / 24 * 60 / 60 * 1.0 if False else max(10, 560 * u), 26, 8, fill=ACT)
        c.text(654, 592, 'green: this robot is on its legs (sketch)', 27, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part1_topic2_days.gif', 10, 48, dither='none', hold_last=16)

# FIGURE D2_part1_topic6_pg.gif
#        D2, part 1 "Do more of what worked" | topic D2.6 From table to network
#        only this one: python3 D2/D2_part1_animations_deep_rl_and_models.py pg
if do('pg'):  # throw at a basket: strength is drawn from a bell curve, good throws pull the curve (REINFORCE with a mean as critic)
    rng = np.random.default_rng(3)
    mu, sg = 2.7, 0.45
    X0, Y0 = 90, 430
    sc = 170.0
    tgt = 4.2
    fr = []
    g_ = 9.81
    vy = 4.2
    T = 2 * vy / g_
    land = lambda v: v * T
    hist = []
    for it in range(12):
        v = np.clip(rng.normal(mu, sg, 8), 1.2, 6.9)
        r = np.exp(-(((land(v) - tgt) / 0.8) ** 2))
        adv = r - r.mean()
        hist.append((mu, sg, v, r, adv))
        mu = mu + 1.0 * np.mean((r - r.mean()) / (r.std() + 0.02) * (v - mu))
        sg = max(0.09, sg * 0.80 if r.mean() > 0.5 else sg * 0.99)
    print('mean strength', [round(h[0], 2) for h in hist], 'aim', tgt / T, [int((np.abs(land(h[2]) - tgt) < 0.22).sum()) for h in hist])
    for it, (m, s, v, r, adv) in enumerate(hist):
        for k in list(range(0, 9)) + [9] * 3:
            c = Cv(W, H)
            panel(c, 0, 1240, H, f'Round {it+1}: eight throws', 'violet: how strongly will it throw next?  The curve moves towards the good throws.')
            u = min(1, k / 8)
            c.line([(40, Y0), (1200, Y0)], GRY, 5)
            bx = X0 + tgt * sc
            c.line([(bx - 44, Y0 - 54), (bx - 34, Y0), (bx + 34, Y0), (bx + 44, Y0 - 54)], INK, 8)
            for vi, ri, ai in zip(v, r, adv):
                t = T * u
                col = GRN if ai > 0 else ACT
                P = [(X0 + vi * q * sc, Y0 - (vy * q - 0.5 * g_ * q * q) * sc * 0.9) for q in np.linspace(0, t, max(2, int(12 * u) + 2))]
                c.line(P, col, 3, 0.55)
                c.circ(*P[-1], 11, fill=col)
            xs = np.linspace(1, 6.9, 240)
            d = np.exp(-0.5 * ((xs - m) / s) ** 2) / s
            px = lambda q: X0 + land(q) * sc
            pts = [(px(q), 610 - 17 * e) for q, e in zip(xs, d) if px(q) < 1200]
            c.line(pts + [(pts[-1][0], 612), (pts[0][0], 612)], THINK, 4, 1, None, True, (0.80, 0.79, 0.93))
            c.text(1216, 150, f'in the basket: {int((np.abs(land(v)-tgt)<.22).sum())} of 8', 32, GRN, True, 'r')
            fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part1_topic6_pg.gif', 14, 64, dither='none', hold_last=12)

# FIGURE D2_part1_topic7_says.gif
#        D2, part 1 "Three rewards, three characters" | topic D2.7 Rewards and old data
#        only this one: python3 D2/D2_part1_animations_deep_rl_and_models.py says
if do('says'):
    N = 110
    LS = [life(E['speed'], 200), life(E['fg'], 200), life(QQ[-1], 200)]
    T_ = [('Reward: speed', 'fast is good'), ('Reward: only the top', 'all moves look the same'), ('Reward: height', 'untried moves look good')]
    fr = []
    import D2_part1_reward_top_only as e8_top

    LS[1] = e8_top.L
    for k in range(N):
        c = Cv(W, 540)
        for j in range(3):
            x = j * 420
            panel(c, x, 400, 540, T_[j][0], T_[j][1])
            a, w, u = LS[j][k]
            arm(c, (x + 200, 290), 130, a, (ACT, GRY, GRN)[j], u)
            tn = abs(LS[j][k, 0] - LS[j][0, 0]) / 2 / PI
            c.text(
                x + 24,
                512,
                (f'{tn:.0f} turns', 'has never reached the top', f'stands for {(np.sin(LS[2][:k+1,0])>.87).sum()*.05:.1f} s')[j],
                29,
                (ACT, GRY, GRN)[j],
                True,
            )
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part1_topic7_says.gif', 15, 48, dither='none', hold_last=10)

# FIGURE D2_part1_topic6_netmap.png
#        D2, part 1 "DQN: a network instead of the table" | topic D2.6 From table to network
#        only this one: python3 D2/D2_part1_animations_deep_rl_and_models.py netmap
if do('netmap'):  # table against network: the same task
    P = pickle.load(open(R2 + 'intermediate/picture_dqn.pkl', 'rb'))
    A, B = np.meshgrid((np.arange(180) + 0.5) / 180 * 2 * PI, (np.arange(125) + 0.5) / 125 * 22 - 11, indexing='ij')
    X = np.stack([np.cos(A), np.sin(A), B / 8], -1)
    o = np.tanh(np.tanh(X @ P[0][0] + P[0][1]) @ P[1][0] + P[1][1]) @ P[2][0] + P[2][1]
    C = np.array([[0.36, 0.32, 0.72], [0.80, 0.84, 0.87], [0.89, 0.34, 0.18]])
    n = sum(np.prod(w.shape) + b.size for w, b in P)
    print('parameters', n)
    im = (big_cells(C[o.argmax(-1)].transpose(1, 0, 2)[::-1], 3) * 255).astype(np.uint8)
    im2 = pmap(QQ[-1], 15)
    c = Cv(W, 560)
    panel(c, 0, 610, 560, 'The table', '2,700 numbers, one for each cell and move')
    panel(c, 630, 610, 560, 'The network', f'{n:,} weights, smooth everywhere')
    a = c.arr()
    paste(a, im2, 35, 110)
    paste(a, im, 665, 110)
    c = from_arr(a)
    for x in (35, 665):
        c.text(x + 270, 520, 'hanging      leaning      standing      leaning      hanging', 25, GRY, False, 'c')
    cv2.imwrite(AS + 'D2_part1_topic6_netmap.png', c.arr()[..., ::-1])

# FIGURE D2_part1_topic7_offline.png
#        D2, part 1 "Learning from old recordings only" | topic D2.7 Rewards and old data
#        only this one: python3 D2/D2_part1_animations_deep_rl_and_models.py offline
if do('offline'):
    rng = random.Random(5)
    Qb = QQ[-1]
    D = set()
    for r in range(50):  # 50 rounds of 6 seconds = 5 minutes
        a, w = -PI / 2 + rng.uniform(-0.1, 0.1), 0.0
        for t in range(120):
            k = int(np.argmax(Qb[CELL(a, w)])) if rng.random() > 0.1 else rng.randrange(3)
            D.add((CELL(a, w), k))
            a, w = move(a, w, MOVES[k], 1.2)
    cnt = np.zeros((900, 3))
    for q, k in D:
        cnt[q, k] = 1
    print('seen', len(D))
    m = cnt.sum(1).reshape(36, 25)
    C = np.array([[0.90, 0.92, 0.94], [0.62, 0.82, 0.83], [0.27, 0.66, 0.68], [0.04, 0.54, 0.56]])
    im = (big_cells(C[m.astype(int)].transpose(1, 0, 2)[::-1], 20) * 255).astype(np.uint8)
    c = Cv(W, H)
    c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
    a = c.arr()
    paste(a, im, 60, 70)
    c = from_arr(a)
    c.text(60, 48, 'What is in five minutes of recordings?', 34, INK, True)
    c.text(420, 612, 'hanging            leaning            standing            leaning            hanging', 27, GRY, False, 'c')
    for i, (col, t) in enumerate(
        (
            ((0.04, 0.54, 0.56), 'all three moves seen'),
            ((0.27, 0.66, 0.68), 'two moves seen'),
            ((0.62, 0.82, 0.83), 'only one move seen'),
            ((0.90, 0.92, 0.94), 'never visited'),
        )
    ):
        c.rrect(820, 110 + i * 62, 40, 40, 6, fill=col, stroke=GRY, lw=2)
        c.text(876, 141 + i * 62, t, 30, INK)
    c.text(820, 420, f'{len(D):,} of 2,700', 46, ACT, True)
    c.text(820, 462, 'pairs of cell and move were seen', 28, GRY)
    c.text(820, 530, 'About all the others', 30, INK, True)
    c.text(820, 570, 'the learner has to guess.', 30, INK, True)
    cv2.imwrite(AS + 'D2_part1_topic7_offline.png', c.arr()[..., ::-1])

# FIGURE D2_part1_topic8_mpc.gif
#        D2, part 1 "Dream, one step, dream again" | topic D2.8 Learning a model
#        only this one: python3 D2/D2_part1_animations_deep_rl_and_models.py mpc
if do('mpc'):
    import jax, jax.numpy as jnp
    from D2_part1_world_model import plan, candidates, f
    from D2_part1_deep_rl import phys as ph

    ph = jax.jit(ph)
    P = pickle.load(open(R2 + 'intermediate/picture_model10.pkl', 'rb'))
    s = (jnp.array(-0.03), jnp.array(0.0))
    prev = jnp.zeros(36)
    key = jax.random.PRNGKey(1)
    fr = []
    ff = jax.jit(jax.vmap(lambda s, u: jax.lax.scan(lambda s, a: ((f(P, s, a),) * 2), s, u)[1][0], in_axes=(None, 0)))
    rng = np.random.default_rng(0)
    for t in range(48):
        key, k = jax.random.split(key)
        u, _ = plan(P, s, k, prev)
        U = np.array(candidates(k, prev))[rng.choice(400, 24, replace=False)]  # 24 of the 400 plans that were really compared
        prev = jnp.concatenate([u[1:], u[-1:]])
        th = np.array(ff(s, jnp.array(np.vstack([U, np.array(u)[None]]))))
        a0 = float(s[0])
        w0 = float(s[1])
        c = Cv(W, H)
        panel(c, 0, 470, H, 'Now', f'{t*.05:.2f} s')
        arm(c, (235, 330), 170, a0 - PI / 2, ACT, float(u[0]))
        panel(c, 490, 750, H, 'Imagined: the next 1.8 seconds', 'violet: 24 of the 400 plans.  Orange: the best plan')
        X = lambda i: 560 + 640 * i / 36
        Y = lambda q: 560 - 440 * (1 - math.cos(q)) / 2
        c.line([(560, 560), (1200, 560)], LINE, 3)
        c.line([(560, 120), (1200, 120)], GRN, 3, 1, [10, 10])
        c.text(534, 130, 'up', 28, GRN, True, 'r')
        c.text(540, 570, 'down', 28, GRY, False, 'r')
        for j in range(24):
            c.line([(X(0), Y(a0))] + [(X(i + 1), Y(q)) for i, q in enumerate(th[j])], THINK, 2.5, 0.42)
        c.line([(X(0), Y(a0))] + [(X(i + 1), Y(q)) for i, q in enumerate(th[-1])], ACT, 8)
        c.line([(X(0), Y(a0)), (X(1), Y(th[-1][0]))], AMB, 14)
        c.circ(X(0), Y(a0), 12, fill=INK)
        c.text(560, 612, 'now', 28, GRY)
        c.text(1200, 612, 'in 1.8 s', 28, GRY, False, 'r')
        fr.append(c.arr())
        s = ph(s, float(u[0]))
    write_gif(fr, GIF + 'D2_part1_topic8_mpc.gif', 8, 64, dither='none', hold_last=6)
