"""The bet: a small network against the rules, on the same pictures.     ../work/venv_torch/bin/python C0/C0_network.py

Needs PyTorch (only for this script, not for the exercise) and recordings/C0/*.npz from C0_record_pictures.py. About forty minutes on 4 threads.
-> C0/C0_network.json
Test: shifts 1 to 10 (600 pictures), never used for training. Training: pictures from shifts 11 to 40.
The limits of the rules were set with the 60 pictures of shift 11 only."""
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch
from torch import nn

sys.path.insert(0, str(Path(__file__).resolve().parent))
from C0_offline import GOOD, places, recorded, see, vision  # noqa: E402
import bakery  # noqa: E402

torch.set_num_threads(4)
OUT = Path(__file__).with_name('C0_network.json')
STEPS, BATCH, SEEDS = 1200, 32, 5
SIZES = (30, 60, 120, 300, 600, 1800)


def pictures(name, light, first, n, *work):
    """uint8 array (n, 3, 96, 128) as the program sees them (noise, exposure 4 ms), and for each function in work: the list of its results for all pictures."""
    raw, out, results = recorded(light, name), np.empty((n, 3, 96, 128), np.uint8), [[] for _ in work]
    for k in range(n):
        p = raw[first + k]
        pic = vision.Picture(np.dstack([p[..., ::-1], np.full(p.shape[:2], 255, np.uint8)]).tobytes(), 4.0, 1000 + first + k)
        out[k] = np.array([pic.red, pic.green, pic.blue], np.uint8).reshape(3, 96, 128)
        for f, r in zip(work, results):
            r.append(f(pic))
    return (out, *(np.array(r) for r in results))


def net(size):
    def step(a, b, k):
        return [nn.Conv2d(a, b, k, 2, k // 2), nn.BatchNorm2d(b), nn.ReLU()]
    return nn.Sequential(*step(3, 16, 5), *step(16, 32, 3), *step(32, 32, 3), *step(32, 64, 3), nn.AdaptiveAvgPool2d((3, 4) if size == 'whole' else (3, 3)), nn.Flatten(),
                         nn.Dropout(0.2), nn.Linear(64 * (12 if size == 'whole' else 9), 32), nn.ReLU(), nn.Linear(32, 1))


def train(x, y, seed, size='whole'):
    torch.manual_seed(seed)
    r = np.random.default_rng(seed)
    m = net(size)
    o = torch.optim.AdamW(m.parameters(), 2e-3, weight_decay=1e-2)
    plan = torch.optim.lr_scheduler.OneCycleLR(o, 4e-3, total_steps=STEPS)
    x, y = torch.from_numpy(x), torch.from_numpy(y.astype(np.float32))
    m.train()
    for _ in range(STEPS):
        i = torch.from_numpy(r.integers(0, len(x), BATCH))
        b = x[i].float() / 255 - 0.4
        if r.random() < 0.5:                                    # mirrored pictures are free examples
            b = b.flip(3)
        if r.random() < 0.5:
            b = b.flip(2)
        loss = nn.functional.binary_cross_entropy_with_logits(m(b)[:, 0], y[i])
        o.zero_grad()
        loss.backward()
        o.step()
        plan.step()
    return m.eval()


@torch.no_grad()
def says_good(m, x):
    return np.concatenate([(m(torch.from_numpy(x[i:i + 200]).float() / 255 - 0.4)[:, 0] > 0).numpy() for i in range(0, len(x), 200)])


def errors(said, good):
    return dict(wrong=int((said != good).sum()), thrown=int((good & ~said).sum()), passed=int((~good & said).sum()), of=len(good))


def cut(pic):
    """The rules find the largest thing. Only 60 x 60 pixels around its middle go to the network, everything else becomes black."""
    things = see(pic, GOOD)[4]
    if not things:
        return np.zeros((3, 60, 60), np.uint8)
    t, mask = things[0], np.zeros((96, 128), np.uint8)
    for y, a, b in t.runs:
        mask[y, a:b + 1] = 1
    cx, cy = round(t.x / vision.MM + 63.5), round(47.5 - t.y / vision.MM)
    big = np.pad(np.array([pic.red, pic.green, pic.blue], np.uint8).reshape(3, 96, 128) * mask, ((0, 0), (40, 40), (40, 40)))
    return big[:, cy + 10:cy + 70, cx + 10:cx + 70]


# ---------------------------------------------------------------- the rules
def limits(things, kinds):
    """The three limits: in the middle between the last bad and the first good biscuit of ONE shift."""
    one = [(t[0], k) for t, k in zip(things, kinds) if len(t) == 1]
    good = [t for t, k in one if k == 'good']
    light = (max(t.light for t, k in one if k == 'burnt') + min(t.light for t in good)) / 2
    area = (max(t.area for t, k in one if k == 'broken') + min(t.area for t in good)) / 2
    full = (max(t.full for t, k in one if k == 'bite') + min(t.full for t in good)) / 2
    pair = (max(t.area for t in good) + min(t.area for t, k in one if k == 'pair')) / 2
    return dict(light=round(light), area=round(area), full=round(full, 3), pair=round(pair))


def rules(pic, m):
    things = see(pic, dict(GOOD, IGNORE=100))[4]
    if len(things) != 1:
        return False
    t = things[0]
    return bool(t.light >= m['light'] and (t.area >= m['pair'] or t.area >= m['area'] and t.full >= m['full']))


def smiles(pic):
    """A rule for the new wish: is the middle of the mouth further away from the eyes than its ends?"""
    t = see(pic, dict(GOOD, IGNORE=100))[4][0]
    inside = [0] * 96
    for y, a, b in t.runs:
        inside[y] |= ((1 << (b - a + 1)) - 1) << (127 - b)
    for _ in range(4):
        inside = vision.shrink(inside)
    dark = [r & ~w for r, w in zip(inside, vision.above(pic.brightness, 0.80 * t.light))]
    spots = sorted((vision.Thing(g, pic) for g in vision.groups(dark, 1)), key=lambda s: -s.length)
    spots = [s for s in spots if s.area > 15]
    if len(spots) < 3:
        return True
    mouth, eyes = spots[0], sorted(spots[1:], key=lambda s: -s.area)[:2]
    ex, ey = sum(e.x for e in eyes) / 2 - mouth.x, sum(e.y for e in eyes) / 2 - mouth.y
    n = (ex * ex + ey * ey) ** 0.5
    pts = [((x + 0.5 - 64) * 1.5 - mouth.x, (48 - y - 0.5) * 1.5 - mouth.y) for y, a, b in mouth.runs for x in range(a, b + 1)]
    up = [(p[0] * ex + p[1] * ey) / n for p in pts]
    side = [abs(p[0] * ey - p[1] * ex) / n for p in pts]
    far = sorted(side)[int(0.7 * len(side))]
    ends, middle = [u for u, s in zip(up, side) if s >= far], [u for u, s in zip(up, side) if s <= 0.3 * max(side)]
    return sum(ends) / len(ends) > sum(middle) / max(1, len(middle))


if __name__ == '__main__':
    t0, R = time.time(), {}
    log = lambda *a: print(f'{time.time() - t0:6.0f} s', *a, flush=True)
    kinds = [p['kind'] for s in range(1, 41) for p in places(s)]
    good = np.array([k in ('good', 'pair') for k in kinds])
    g_test, g_pool = good[:600], good[600:]
    first = []
    pictures('shifts', 'morning', 600, 60, lambda p: first.append(see(p, dict(GOOD, IGNORE=100))[4]) or 0)
    m = limits(first, kinds[600:660])
    judge = lambda p: rules(p, m)
    a = time.perf_counter()
    test, said, test_cut = pictures('shifts', 'morning', 0, 600, judge, cut)
    sun, said_sun, sun_cut = pictures('shifts', 'sun', 0, 600, judge, cut)
    nut, said_nut = pictures('nut', 'morning', 0, 60, judge)
    R['rules'] = dict(limits=m, morning=errors(said, g_test), sun=errors(said_sun, g_test), nut_good=int(said_nut.sum()), wrong_kinds=[kinds[i] for i in np.flatnonzero(said != g_test)],
                      wrong_kinds_sun=[kinds[i] for i in np.flatnonzero(said_sun != g_test)])
    log('rules', R['rules'])
    bakery.KINDS.clear()
    bakery.KINDS.update({'good': 30, 'sad': 30})
    happy = np.array([p['kind'] == 'good' for s in range(1001, 1041) for p in bakery.shift(s)])
    sad, old, new = pictures('sad', 'morning', 0, 2400, judge, smiles)
    R['wish_rule'] = dict(old=errors(old[:600], happy[:600]), new=errors(new[:600], happy[:600]), new_all=errors(new, happy))
    log('wish', R['wish_rule'])
    pool, pool_cut = pictures('shifts', 'morning', 600, 1800, cut)
    pool_sun, = pictures('shifts', 'sun', 600, 1800)
    R['parameters'] = sum(p.numel() for p in net('whole').parameters())
    recorded.cache_clear()
    log('parameters', R['parameters'])
    OUT.write_text(json.dumps(R, indent=1))
    if '--rules' in sys.argv:
        sys.exit()
    for n in SIZES:
        rows = []
        for seed in range(SEEDS):
            i = np.random.default_rng(100 * n + seed).permutation(1800)[:n]
            whole, both = train(pool[i], g_pool[i], seed), train(pool_cut[i], g_pool[i], seed, 'cut')
            row = dict(morning=errors(says_good(whole, test), g_test), sun=errors(says_good(whole, sun), g_test), both_morning=errors(says_good(both, test_cut), g_test), both_sun=errors(says_good(both, sun_cut), g_test),
                       nut_good=int(says_good(whole, nut).sum()))
            if seed < 3:
                light = train(np.concatenate([pool[i[:n // 2]], pool_sun[i[n // 2:]]]), g_pool[i], seed)
                wish = train(sad[600:][i], happy[600:][i], seed)
                row.update(two_lights_morning=errors(says_good(light, test), g_test), two_lights_sun=errors(says_good(light, sun), g_test), wish=errors(says_good(wish, sad[:600]), happy[:600]))
            rows.append(row)
        R[str(n)] = rows
        log(n, {k: [r[k]['wrong'] if isinstance(r[k], dict) else r[k] for r in rows if k in r] for k in rows[0]})
        OUT.write_text(json.dumps(R, indent=1))
    one = torch.from_numpy(test[:1]).float()
    torch.set_num_threads(1)
    with torch.no_grad():
        a = time.perf_counter()
        for _ in range(200):
            whole(one)
        R['network_ms'] = (time.perf_counter() - a) / 200 * 1000
    OUT.write_text(json.dumps(R, indent=1))
    log('done')
