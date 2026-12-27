import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from D2_shared_drawing_helpers import *

BG = tuple(v / 255 for v in DKB)
WHd = (0.92, 0.95, 0.97)
GRd = (0.55, 0.62, 0.68)
PB2 = (0.17, 0.24, 0.30)


def dark(w=900, h=900):
    return Cv(w, h, BG)


# FIGURE D2_part1_topic1_opener.gif
#        D2, part 1 "Learning by trying" | topic D2.1 Learning by trying
#        only this one: python3 D2/D2_part1_opener_animations.py o1
if do('o1'):  # sixteen arms, sixteen lives, each a different number of rounds
    ks = [0, 2, 4, 6, 8, 10, 12, 15, 20, 30, 40, 50, 55, 70, 80, 90]
    rng = np.random.default_rng(3)
    LS = [life(QQ[k], 140, -PI / 2 + (-0.03 if k > 40 else rng.uniform(-0.05, 0.05)), rnd=0.05 if k < 40 else 0, seed=int(k)) for k in ks]
    fr = []
    for k in range(40, 130):
        c = dark()
        for j in range(16):
            x, y = j % 4 * 225 + 8, j // 4 * 225 + 8
            a, w, u = LS[j][k]
            up = math.sin(a) > 0.87
            c.rrect(x, y, 209, 209, 16, fill=(0.13, 0.33, 0.28) if up else PB2)
            arm(c, (x + 104, y + 104), 62, a, GRN if up else ACT, None, 1, True, 0.11, AMB, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part1_topic1_opener.gif', 16, 48, dither='none', hold_last=6)

# FIGURE D2_part1_topic6_opener.gif
#        D2, part 1 "From table to network" | topic D2.6 From table to network
#        only this one: python3 D2/D2_part1_opener_animations.py o3
if do('o3'):  # the real DQN net while the arm swings
    P = pickle.load(open(R2 + 'intermediate/picture_dqn.pkl', 'rb'))
    a, w = -PI / 2 - 0.03, 0.0
    fr = []
    ST = []
    for t in range(80):
        x = np.array([math.cos(a + PI / 2), math.sin(a + PI / 2), w / 8])
        h1 = np.tanh(x @ P[0][0] + P[0][1])
        h2 = np.tanh(h1 @ P[1][0] + P[1][1])
        o = h2 @ P[2][0] + P[2][1]
        u = MOVES[int(np.argmax(o))]
        ST.append((a, w, u, x, h1, h2, o))
        a, w = move(a, w, u, 1.2)
    r = np.random.default_rng(0)
    s1 = np.argsort(-np.abs(P[0][0]).sum(0))[:9]
    s2 = np.argsort(-np.abs(P[2][0]).sum(1))[:9]
    for a, w, u, x, h1, h2, o in ST:
        c = dark()
        X = [110, 340, 570, 800]
        Y = [
            [450 + (i - 1) * 150 for i in range(3)],
            [450 + (i - 4) * 92 for i in range(9)],
            [450 + (i - 4) * 92 for i in range(9)],
            [450 + (i - 1) * 150 for i in range(3)],
        ]
        v = [x, h1[s1], h2[s2], (o - o.min()) / (np.ptp(o) + 1e-6) * 2 - 1]
        for L, Wm in ((0, P[0][0][:, s1]), (1, P[1][0][np.ix_(s1, s2)]), (2, P[2][0][s2])):
            for i in range(Wm.shape[0]):
                for j in range(Wm.shape[1]):
                    s = float(v[L][i] * Wm[i, j])
                    s = np.clip(s / np.abs(Wm).max(), -1, 1)
                    c.line(
                        [(X[L], Y[L][i]), (X[L + 1], Y[L + 1][j])], lerp(BG, ACT if s > 0 else (0.55, 0.50, 0.95), min(1, 0.12 + abs(s) * 1.1)), 2 + 3 * abs(s)
                    )
        for L in range(4):
            for i, y in enumerate(Y[L]):
                q = float(np.clip(v[L][i], -1, 1))
                c.circ(X[L], y, 24 if L in (1, 2) else 34, fill=lerp(PB2, AMB if q > 0 else (0.55, 0.50, 0.95), abs(q)), stroke=GRd, w=3)
        fr.append(cv2.resize(c.arr(), (760, 760), interpolation=cv2.INTER_AREA))
    write_gif(fr[:64], GIF + 'D2_part1_topic6_opener.gif', 12, 48, dither='none', hold_last=4)

# FIGURE D2_part1_topic7_opener.gif
#        D2, part 1 "You get what you ask for" | topic D2.7 Rewards and old data
#        only this one: python3 D2/D2_part1_opener_animations.py o4
if do('o4'):
    Q = E['speed']
    L = life(Q, 300, -PI / 2 - 0.03, sub=5)
    fr = []
    L = L[400 : 400 + 1200]
    per = np.unwrap(L[:, 0])
    d = np.abs(per - per[0])
    k1 = int(np.argmax(d >= 2 * PI * 5))
    idx = np.linspace(0, k1, 72, endpoint=False).astype(int)
    n = 0
    for j, k in enumerate(idx):
        c = dark()
        for m in range(10, 0, -1):
            a = L[max(0, k - m * 2), 0]
            ex, ey = 450 + 280 * math.cos(a), 520 - 280 * math.sin(a)
            c.line([(450, 520), (ex, ey)], lerp(BG, ACT, 0.35 * (1 - m / 11)), 26)
        c.circ(450, 520, 280, stroke=PB2, w=4)
        arm(c, (450, 520), 280, L[k, 0], ACT, None, 1, False, 0.09, AMB, True)
        c.rrect(560, 60, 300, 110, 18, fill=PB2)
        c.text(836, 136, f'{(k + 400) * 0.025:.1f} s', 58, AMB, True, 'r')
        c.text(592, 96, 'spinning', 26, GRd)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part1_topic7_opener.gif', 16, 64, dither='none')

# FIGURE D2_part1_topic8_opener.gif
#        D2, part 1 "Practise in a dream" | topic D2.8 Learning a model
#        only this one: python3 D2/D2_part1_opener_animations.py o5
if do('o5'):  # the planner of topic D2.8 with its learned model: 26 of the 400 plans of every step, and the best one
    import pickle, jax, jax.numpy as jnp, numpy as np
    from D2_part1_world_model import plan, candidates, f
    from D2_part1_deep_rl import phys

    P = pickle.load(open('D2/intermediate/picture_model10.pkl', 'rb'))
    see = jax.jit(jax.vmap(lambda s, u: jax.lax.scan(lambda s, a: ((f(P, s, a),) * 2), s, u)[1][0], in_axes=(None, 0)))
    s, prev, key, pick = (jnp.array(-0.03), jnp.array(0.0)), jnp.zeros(36), jax.random.PRNGKey(1), np.random.default_rng(4)
    fr = []
    o, R0 = (450, 470), 300
    for k in range(46):
        c = dark()
        key, k1 = jax.random.split(key)
        u, _ = plan(P, s, k1, prev)
        U = np.array(candidates(k1, prev))[pick.choice(400, 26, replace=False)]
        prev = jnp.concatenate([u[1:], u[-1:]])
        a0 = float(s[0])
        future = np.array(see(s, jnp.array(np.vstack([U, np.array(u)[None]]))))[:, :13]  # the first 0.65 s
        for m, th in enumerate(future):
            r = [R0 * (1 - 0.028 * t) for t in range(14)]
            p = [(o[0] + rr * math.sin(q), o[1] + rr * math.cos(q)) for q, rr in zip([a0, *th], r)]
            best = m == len(future) - 1
            c.line(p, AMB if best else (0.45, 0.40, 0.85), 9 if best else 3, *(() if best else (0.55,)))
            c.circ(*p[-1], 12 if best else 6, fill=AMB if best else (0.55, 0.50, 0.95), a=1 if best else 0.8)
        arm(c, o, 300, a0 - math.pi / 2, ACT, None, 1, True, 0.085, AMB, True)
        fr.append(c.arr())
        s = phys(s, float(u[0]))
    write_gif(fr, GIF + 'D2_part1_topic8_opener.gif', 9, 64, dither='none', hold_last=5)
