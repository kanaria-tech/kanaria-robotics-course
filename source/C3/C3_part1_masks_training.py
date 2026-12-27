"""Trains small networks for masks and measures them, for the slides about masks (C3.5, C3.G20).

    ../work/venv_torch/bin/python C3/C3_part1_masks_training.py <part,part,...> [into=FOLDER]
    part = pilot | rooms | cross | choose | weights | own | use | examples | table | all

TO VERIFY the results that come with the course, run C3/C3_part1_masks_table.py: it calculates the summary again from the single results.
TO REPEAT the experiment from the beginning: "all into=FOLDER". Pictures, networks and results (numbers.json) stay in FOLDER, the results of
the course are not touched. First make the pictures:  .venv/bin/python C3/C3_part1_masks_rooms.py into=FOLDER
About 1.5 hours on a laptop with a graphics unit. Every finished training is saved, a second start goes on where the first ended.
Without into= the program reads C3/C3_part1_masks_numbers.json and skips every training that is already in it.

The network is a small U-Net (Ronneberger 2015), trained from zero. It sees 160 x 120 pixels ("small") or 320 x 240 ("large") and
always answers for 320 x 240. IoU of a name: the pixels of all test pictures are counted together.
Eight random starts, 0 to 7. Trainings with the same start belong together: the same first numbers of the network and the same order of chance.

rooms    5, 20, 80 or 320 labelled pictures, from one room or from several rooms (5 pictures: five rooms, one each; 20 and more: all eight).
         Start k uses room r(k+1) as its one room. 320 pictures of eight rooms are the same set for every start.
         Test: 100 other pictures of the same rooms, and 400 pictures of four new rooms.
cross    320 pictures of one room once more with another start: is it the room, or the start?
choose   which weight for the cable? Tried with other pictures of the TRAINING rooms, one other start.
weights  320 pictures of eight rooms, three losses (plain; a mistake at the cable counts WEIGHT times; plain + overlap loss) and two
         sizes of the picture. Test: the new rooms. This is the hard name: the cable.
own      the network of the eight rooms, and 5 or 20 pictures of the living room more; the same from zero.
use      error of the free distance in the living room, less light, time on one core.
examples answers of some networks (start 0) for the pictures of the living room, for the figures (C3_part1_masks_figures.py), and the
         numbers of the one picture that the figures show.
table    medians, ranges and tests of all this (C3_part1_masks_table.py) -> "summary". The slides read only the summary."""

import json, math, os, sys, time

import numpy as np, torch
import torch.nn as nn, torch.nn.functional as F

from C3_part1_masks_table import GAINS, KINDS, SEEDS, WEIGHT, table

HERE = os.path.dirname(os.path.abspath(__file__))
INTO = next((a[5:].rstrip('/') + '/' for a in sys.argv if a.startswith('into=')), None)
PIC = INTO or '/tmp/robotics/C3/masks/'
OUT, NET = INTO + 'numbers.json' if INTO else HERE + '/C3_part1_masks_numbers.json', PIC + 'net/'
os.makedirs(NET, exist_ok=True)
DEV = 'mps' if torch.backends.mps.is_available() else 'cpu'
TRAIN, NEW = [f'r{k}' for k in range(1, 9)], ['n1', 'n2', 'n3', 'home']
RES = json.load(open(OUT)) if os.path.exists(OUT) else {}
STEPS, BATCH = 1000, 8
_cache = {}


def load(room):
    if room not in _cache:
        q = np.load(PIC + room + '.npz')
        _cache[room] = (torch.from_numpy(q['im']).permute(0, 3, 1, 2), torch.from_numpy(q['la']))
    return _cache[room]


def save():
    json.dump(RES, open(OUT + '.new', 'w'), indent=1)
    os.replace(OUT + '.new', OUT)


def two(a, b):
    return nn.Sequential(nn.Conv2d(a, b, 3, padding=1), nn.BatchNorm2d(b), nn.ReLU(), nn.Conv2d(b, b, 3, padding=1), nn.BatchNorm2d(b), nn.ReLU())


class Net(nn.Module):
    """down four times, up four times; the fine steps get the picture of the way down again"""

    def __init__(s, names=3, c=(16, 32, 64, 96, 128)):
        super().__init__()
        s.down = nn.ModuleList([two(3, c[0])] + [two(c[i], c[i + 1]) for i in range(4)])
        s.up = nn.ModuleList([two(c[i + 1] + c[i], c[i]) for i in reversed(range(4))])
        s.last = nn.Conv2d(c[0], names, 1)

    def forward(s, x, size=(240, 320)):
        keep = []
        for i, f in enumerate(s.down):
            x = f(x if i == 0 else F.max_pool2d(x, 2))
            keep.append(x)
        for f, k in zip(s.up, reversed(keep[:-1])):
            x = f(torch.cat([F.interpolate(x, size=k.shape[2:], mode='nearest'), k], 1))
        return F.interpolate(s.last(x), size=size, mode='bilinear', align_corners=False)


def feed(im, large):
    x = im.to(DEV).float() / 255 - 0.5
    return x if large else F.interpolate(x, scale_factor=0.5, mode='area')


def overlap(out, y):
    """overlap loss (Dice, Milletari 2016): 1 - 2 * common / (sum + sum). Over all pixels of the 8 pictures together, one for each name, then the
    average of the three names. The + 1 above and below keeps it calm when a name is not in the pictures at all"""
    p, g = out.softmax(1), F.one_hot(y, 3).permute(0, 3, 1, 2).float()
    return (1 - (2 * (p * g).sum((0, 2, 3)) + 1) / ((p * p).sum((0, 2, 3)) + g.sum((0, 2, 3)) + 1)).mean()


def train(im, la, seed, w=1.0, large=False, steps=STEPS, start=None, lr=2e-3, dice=False):
    torch.manual_seed(seed)
    r = np.random.default_rng(seed)
    net = Net().to(DEV)
    if start:
        net.load_state_dict(torch.load(start, map_location=DEV))
    opt = torch.optim.AdamW(net.parameters(), lr=lr, weight_decay=1e-4)
    plan = torch.optim.lr_scheduler.OneCycleLR(opt, lr, total_steps=steps)
    weight = torch.tensor([1.0, w, 1.0], device=DEV)
    net.train()
    for _ in range(steps):
        k = torch.from_numpy(r.integers(0, len(im), BATCH))
        x, y = feed(im[k], large), la[k].to(DEV).long()
        if r.random() < 0.5:
            x, y = x.flip(3), y.flip(2)
        gain = torch.from_numpy(r.uniform(0.6, 1.3, (BATCH, 1, 1, 1)).astype(np.float32)).to(DEV)
        tint = torch.from_numpy(r.uniform(0.9, 1.1, (BATCH, 3, 1, 1)).astype(np.float32)).to(DEV)
        x = ((x + 0.5) * gain * tint).clamp(0, 1) - 0.5
        out = net(x)
        loss = F.cross_entropy(out, y, weight=weight) + (overlap(out, y) if dice else 0)
        opt.zero_grad()
        loss.backward()
        opt.step()
        plan.step()
    return net.eval()


@torch.no_grad()
def answer(net, im, large=False, gain=1.0):
    out = []
    for i in range(0, len(im), 20):
        x = feed(im[i : i + 20], large)
        if gain != 1:
            x = (((x + 0.5) * gain * 255).round() / 255).clamp(0, 1) - 0.5
        out.append(net(x).argmax(1).to(torch.uint8).cpu())
    return torch.cat(out)


def score(got, la):
    """for each name: right pixels, wrongly said, missed -> IoU, found share, right share"""
    o = dict(pixels=float((got == la).float().mean()))
    for k, n in enumerate(['floor', 'cable', 'other']):
        a, b = got == k, la == k
        tp, fp, fn = float((a & b).sum()), float((a & ~b).sum()), float((~a & b).sum())
        o[n] = dict(iou=tp / max(tp + fp + fn, 1), found=tp / max(tp + fn, 1), right=tp / max(tp + fp, 1))
    return o


def test(net, rooms, large=False, part=slice(None)):
    im, la = zip(*[(load(r)[0][part], load(r)[1][part]) for r in rooms])
    got = [answer(net, q, large) for q in im]
    o = score(torch.cat(got), torch.cat(la))
    if len(rooms) > 1:
        o['rooms'] = {r: {n: v['iou'] for n, v in score(g, q).items() if n != 'pixels'} for r, g, q in zip(rooms, got, la)}
    return o


def pictures(kind, n, seed):
    """n labelled pictures, from one room or, turn by turn, from eight rooms"""
    if kind == 'one':
        im, la = load(TRAIN[seed])
        k = np.random.default_rng(seed).permutation(320)[:n]
        return im[k], la[k]
    order = np.random.default_rng(seed).permutation(8)
    ims, las = [], []
    for j in range(8):
        m = n // 8 + (j < n % 8)
        im, la = load(TRAIN[order[j]])
        k = np.random.default_rng(10 * seed + j).permutation(40)[:m]
        ims.append(im[k]), las.append(la[k])
    return torch.cat(ims), torch.cat(las)


def trained(name):
    """a network that an earlier part has saved"""
    f = f'{NET}{name}.pt'
    if not os.path.exists(f):
        sys.exit(f'{f} is not there. The networks do not come with the course: repeat the experiment with "all into=FOLDER".')
    net = Net().to(DEV)
    net.load_state_dict(torch.load(f, map_location=DEV))
    return net.eval()


def job(name, fn):
    if name in RES:
        return RES[name]
    t = time.time()
    RES[name] = fn()
    RES[name]['seconds'] = round(time.time() - t, 1)
    save()
    q = RES[name]
    print(name, {k: {n: round(v[n]['iou'], 3) for n in ('floor', 'cable')} for k, v in q.items() if isinstance(v, dict) and 'floor' in v}, q['seconds'], 's', flush=True)
    return q


def rooms_part():
    for seed in range(SEEDS):
        for n in (5, 20, 80, 320):
            for kind in ('one', 'eight'):

                def fn():
                    net = train(*pictures(kind, n, seed), seed)
                    torch.save(net.state_dict(), f'{NET}{kind}_{n}_{seed}.pt')
                    same = test(net, [TRAIN[seed]] if kind == 'one' else TRAIN, part=slice(320, 420))
                    return dict(same=same, new=test(net, NEW))

                job(f'rooms/{kind}/{n}/{seed}', fn)


def cross_part():
    for seed in range(SEEDS):
        job(f'cross/{seed}', lambda: dict(new=test(train(*pictures('one', 320, seed), 100 + seed), NEW)))


def choose_part():
    for w in (1, 3, 10, 30, 100):
        for large in (False, True):

            def fn():
                net = train(*pictures('eight', 320, 9), 9, w=w, large=large)
                return dict(check=test(net, TRAIN, large, part=slice(40, 100)))

            job(f'choose/{w}/{"large" if large else "small"}', fn)


def weights_part():
    for seed in range(SEEDS):
        for size in ('small', 'large'):
            for kind, k in KINDS.items():

                def fn():
                    if kind == 'plain' and size == 'small':
                        net = trained(f'eight_320_{seed}')  # the same training as in the part "rooms"
                    else:
                        net = train(*pictures('eight', 320, seed), seed, large=size == 'large', **k)
                    torch.save(net.state_dict(), f'{NET}{kind}_{size}_{seed}.pt')
                    return dict(new=test(net, NEW, size == 'large'))

                job(f'weights/{kind}/{size}/{seed}', fn)


def own_part():
    im, la = load('home')
    for seed in range(SEEDS):
        k = np.random.default_rng(seed).permutation(20)
        for n in (0, 5, 20):
            for start in ('eight rooms', 'zero'):
                if n == 0 and start == 'zero':
                    continue

                def fn():
                    if n == 0:
                        net = trained(f'eight_320_{seed}')
                    elif start == 'zero':
                        net = train(im[k[:n]], la[k[:n]], seed)
                    else:
                        net = train(im[k[:n]], la[k[:n]], seed, start=f'{NET}eight_320_{seed}.pt', lr=5e-4, steps=300)
                    return dict(home=test(net, ['home'], part=slice(20, 100)))

                job(f'own/{start}/{n}/{seed}', fn)


CAM, FOC = 0.62, 120 / math.tan(math.radians(29))
COLS = np.arange(4, 318, 6)  # 53 directions
FAR, LIMIT = 4.0, 0.2  # metres
RAY = np.sqrt(1 + ((COLS - 159.5) / FOC) ** 2)  # forward distance -> distance along this direction


def free(la):
    """for 53 columns of one picture, from below to the first pixel that is not floor: how far is the way along this direction on the floor?
    Returns the distances in metres (floor as ruler, FAR at most) and what is there: 1 cable, 2 something else, 9 nothing before FAR,
    -1 or -2 (cable, something else): fewer than three rows of floor below it, so the distance is hardly visible"""
    c = la[:, COLS] != 0
    c[:128] = True
    k = 239 - c[::-1].argmax(0)  # the lowest row that is not floor
    d = CAM * FOC / (k - 118.5) * RAY
    what = la[k, COLS].astype(int)
    return np.minimum(d, FAR), np.where(d >= FAR, 9, np.where(k > 236, -what, what))


def dimmed(im, gain):
    """the same pictures with less light: every value times gain, then new noise of the camera. The same array for the test and for the figure"""
    if gain == 1:
        return im
    r = np.random.default_rng(round(1000 * gain))
    return torch.from_numpy(np.clip(im.numpy() * gain + r.normal(0, 3, im.shape), 0, 255).astype(np.uint8))


def use_part():
    im, la = load('home')
    d0, what = (np.array(q) for q in zip(*map(free, la.numpy())))
    RES['directions'] = {n: int((what == k).sum()) for n, k in dict(cable=1, thing=2, near_cable=-1, near_thing=-2, beyond_4_m=9).items()} | dict(all=int(what.size))
    save()
    print(RES['directions'])
    for seed in range(SEEDS):
        for kind, size in (('plain', 'small'), ('weight', 'small'), ('weight', 'large'), ('overlap', 'large')):

            def fn():
                got = answer(trained(f'{kind}_{size}_{seed}'), im, size == 'large')
                d = np.array([free(a)[0] for a in got.numpy()])
                o = dict(pixels=float((got == la).float().mean()))
                for n, k in (('thing', 2), ('cable', 1), ('near_thing', -2), ('near_cable', -1)):
                    e = (d - d0)[what == k]
                    o[n] = dict(directions=len(e), median=float(np.median(np.abs(e))), too_far=float((e > LIMIT).mean()), too_short=float((e < -LIMIT).mean()), p95=float(np.percentile(np.abs(e), 95)))
                return o

            q = job(f'use/{kind}/{size}/{seed}', fn)
            print({k: {a: round(b, 3) for a, b in v.items()} for k, v in q.items() if isinstance(v, dict)}, flush=True)
        for gain in GAINS:
            job(f'light/{gain}/{seed}', lambda: dict(home=score(answer(trained(f'plain_small_{seed}'), dimmed(im, gain)), la)))
    if 'time' not in RES:
        torch.set_num_threads(1)
        net = Net().eval()
        t = {}
        for size, hw in (('small', (120, 160)), ('large', (240, 320))):
            x, q = torch.rand(1, 3, *hw), []
            with torch.no_grad():
                for _ in range(40):
                    a = time.perf_counter()
                    net(x)
                    q.append(time.perf_counter() - a)
            t[size] = float(np.median(q) * 1000)
        RES['time'] = dict(milliseconds_on_one_core=t)
        save()
    print(RES['time'])


SHOW = 4  # the picture of the living room that all figures use


def examples_part():
    """answers for the 100 pictures of the living room, start 0, and the numbers of the one picture that the figures show"""
    im, la = load('home')
    one = lambda got: score(got[SHOW], la[SHOW])
    d0 = free(la[SHOW].numpy())[0]
    o, E = {}, dict(picture=SHOW, start=0, cable_pixels=int((la[SHOW] == 1).sum()))
    for kind, size in (('plain', 'small'), ('overlap', 'small'), ('plain', 'large'), ('overlap', 'large')):
        net, k = trained(f'{kind}_{size}_0'), f'{kind}_{size}'
        got = answer(net, im, size == 'large')
        o[k], E[k] = got.numpy(), one(got)
        E[k]['cable_pixels_found'] = int(((got[SHOW] == 1) & (la[SHOW] == 1)).sum())
        E[k]['directions_too_far'] = int((free(got[SHOW].numpy())[0] > d0 + LIMIT).sum())
        if k == 'plain_small':
            for gain in GAINS:
                x = dimmed(im, gain)
                got = answer(net, x)
                o[f'light_{gain}'], o[f'input_{gain}'], E[f'light_{gain}'] = got.numpy(), x[SHOW].numpy(), one(got)
    np.savez_compressed(PIC + 'examples.npz', **o)
    RES['examples'] = E
    save()
    print(json.dumps(E, indent=1))


def table_part():
    la = pictures('eight', 320, 0)[1].numpy()  # the 320 pictures of the comparison of the losses: the same set for every start
    names = ('floor', 'cable', 'other')
    share = {n: float((la == k).mean()) for k, n in enumerate(names)}
    # Eigen and Fergus 2015: only the pictures in which the name occurs count for its share. Weight = middle one of the shares / share of the name
    there = {n: la[(la == k).any((1, 2))] for k, n in enumerate(names)}
    freq = {n: float((there[n] == k).mean()) for k, n in enumerate(names)}
    RES['shares'] = share
    RES['weight by rule'] = dict(pictures={n: len(q) for n, q in there.items()}, shares=freq, cable=float(np.median(list(freq.values())) / freq['cable']))
    RES['summary'] = table(RES)
    save()
    short = lambda b: (round(b['median'], 3), round(b['low'], 3), round(b['high'], 3)) if isinstance(b, dict) and 'median' in b and 'all' in b else {k: short(v) for k, v in b.items()} if isinstance(b, dict) else b
    [print(k, short(v)) for k, v in RES['summary'].items() if k != 'examples']


if __name__ == '__main__':
    part = next((a for a in sys.argv[1:] if '=' not in a), 'pilot')
    part = dict(all='rooms,cross,choose,weights,own,use,examples,table').get(part, part)
    print(DEV, sum(p.numel() for p in Net().parameters()), 'numbers in the network |', OUT)
    if part == 'pilot':
        for steps in (300, 1000):
            t = time.time()
            net = train(*pictures('eight', 320, 0), 0, steps=steps)
            print(steps, 'steps', round(time.time() - t, 1), 's', test(net, NEW), flush=True)
    else:
        for p in part.split(','):
            dict(rooms=rooms_part, cross=cross_part, choose=choose_part, weights=weights_part, own=own_part, use=use_part, examples=examples_part, table=table_part)[p]()
