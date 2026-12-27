"""Follows one trolley through the films of C3_part2_one_thing_films.py with seven trackers and compares them (C3.10, C3.G21).

    .venv/bin/python C3/C3_part2_one_thing_trackers.py choose     tries the settings on the 24 films with numbers from 100
    .venv/bin/python C3/C3_part2_one_thing_trackers.py run        the 90 films of the test -> C3/C3_part2_one_thing_numbers.json
    .venv/bin/python C3/C3_part2_one_thing_trackers.py time       measures only the time for one picture again
    .venv/bin/python C3/C3_part2_one_thing_trackers.py table      prints the table and the tests of the differences (needs only the json)
    into=FILE   writes the results into another file, so that the ones of the course stay as they are
    First make the films: C3_part2_one_thing_films.py. All runs together need about ten minutes.

WHAT IS COUNTED. Only what a tracker reports. If it says "lost", it reports no box. The first picture, in which the box is given, does not count.
Visible: at least half of the trolley can be seen. Overlap = IoU of the reported box with the true one.
    good             of the visible pictures: a box is reported and its overlap is 0.5 or more. Counted for each film, then the average of the films
    no_box           of the visible pictures: the tracker says "lost" although the trolley can be seen. Counted in the same way
    sure_but_wrong   of all pictures: a box is reported and its overlap is below 0.2
    lost             a loss: in at least 5 pictures in a row (0.25 s) the trolley is visible and the reported box is wrong (overlap below 0.2)
    not_noticed      the tracker goes on with the wrong box until it is back on the trolley by chance, or until the film ends. A loss is noticed if
                     the tracker says "lost" before that. A warning counts only for the loss in which it is given
    end              right box in at least 8 of the last 10 pictures. Earlier losses are allowed
    cm               error on the floor, middle value of the film, only for pictures with a reported box that is not wrong

Our own tracker: a small picture is compared with every place in a search window (normalised correlation, 1 = the same). A Kalman filter in the
picture says where to look and how large the window is. Three sizes are tried. Below LOST the tracker says "lost", keeps to the
prediction and makes the window larger.
    keep       compares with the first picture only
    renew      compares with the last picture that it has cut out itself
    sure       an album: the first picture stays in it for ever. A newer one is added only if the album fits worse than FRESH and still better
               than SURE, and if the score does not fall fast (this can mean that something moves in front). Six pictures at most
All of them follow the size of the box in the same way (70% old, 30% new), so that only the template is different.
    detector   like sure, and once per second a pretend detector finds trolleys: it misses 15 of 100, its box is wrong by about 2 pixels, a trolley
               counts for it from 40% visible, and its answer comes 0.2 s late. It cannot tell the trolley from its double
Ready trackers of OpenCV with the settings of their makers: KCF, CSRT, VitTrack (model of September 2023, Apache 2.0, put into C3/net)."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import json, math, time
import numpy as np, cv2

cv2.utils.logging.setLogLevel(cv2.utils.logging.LOG_LEVEL_ERROR)

FILMS = '/tmp/robotics/C3/films/'
OUT = next((a[5:] for a in sys.argv if a.startswith('into=')), ROOT + '/C3/C3_part2_one_thing_numbers.json')
W, H, FPS, N = 480, 360, 20, 160
F, CAM = 180 / math.tan(math.radians(29)), 0.62
KINDS = ['turns', 'behind', 'double']
LOST, SURE, FRESH, ALBUM = 0.6, 0.75, 0.9, 6


def read(kind, number):
    q = dict(np.load(f'{FILMS}{kind}_{number}.npz'))
    e = np.cumsum(q['size'])
    q['im'] = [cv2.imdecode(q['jpg'][b - n : b], 1) for b, n in zip(e, q['size'])]
    return q


def iou(a, b):
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    if w <= 0 or h <= 0:
        return 0.0
    return w * h / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - w * h)


def cut(im, b):
    x0, y0, x1, y1 = [int(round(v)) for v in b]
    x0, y0 = max(0, x0), max(0, y0)
    return im[y0 : max(y1, y0 + 4), x0 : max(x1, x0 + 4)]


class Filter:
    """place and speed in the picture, for pictures that come regularly (C3.3): 1 step = 1 picture"""

    def __init__(s, u, v):
        s.x = np.array([u, v, 0.0, 0.0])
        s.P = np.diag([1.0, 1.0, 9.0, 9.0])
        s.A = np.eye(4) + np.diag([1.0, 1.0], 2)
        s.Q = np.diag([0.2, 0.2, 0.15, 0.15])

    def predict(s):
        s.x, s.P = s.A @ s.x, s.A @ s.P @ s.A.T + s.Q
        return s.x[:2], math.sqrt(s.P[0, 0])

    def correct(s, z, sd=1.5):
        K = s.P[:, :2] @ np.linalg.inv(s.P[:2, :2] + np.eye(2) * sd**2)
        s.x = s.x + K @ (np.asarray(z) - s.x[:2])
        s.P = (np.eye(4) - K @ np.eye(4)[:2]) @ s.P


class Own:
    def __init__(s, im, box, kind, lost=None, sure=None):
        s.kind, s.t = kind, 0
        s.lost, s.sure = lost or LOST, sure or SURE
        s.album = [cut(im, box)]
        s.wh = np.array([box[2] - box[0], box[3] - box[1]])
        s.f = Filter((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)
        s.ok, s.score, s.away, s.log = True, 1.0, 0, {0: np.array(box, float)}

    def look(s, im, c, half):
        """best place in the window: (score, centre, size, corners). First with half the pixels, then exactly around the best place"""
        best = (-1, c, s.wh, None)
        for step, reach in ((2, half), (1, 4)):
            a_ = s.album if step == 2 else [near]
            mid = c if step == 2 else best[1]
            best = (-1, c, s.wh, None)
            for k in (0.95, 1.0, 1.05):
                wh = np.round(s.wh * k).astype(int)
                if wh.min() < 12:
                    continue
                x0, y0 = np.maximum(0, np.round(mid - wh / 2 - reach)).astype(int)
                x1, y1 = np.minimum([W, H], np.round(mid + wh / 2 + reach)).astype(int)
                small = tuple(int(v) // step for v in wh)
                part = im[y0:y1, x0:x1]
                part = part if step == 1 else cv2.resize(part, (part.shape[1] // 2, part.shape[0] // 2), interpolation=cv2.INTER_AREA)
                if part.shape[1] < small[0] or part.shape[0] < small[1]:
                    continue
                for a in a_:
                    m = cv2.matchTemplate(part, cv2.resize(a, small, interpolation=cv2.INTER_AREA), cv2.TM_CCOEFF_NORMED)
                    _, q, _, (u, v) = cv2.minMaxLoc(m)
                    q *= 1 if k == 1 else 0.98  # another size only if it is clearly better
                    if q > best[0]:
                        p = np.array([x0 + u * step, y0 + v * step])
                        best = (q, p + wh / 2, s.wh * k, (*p, *(p + wh)))
                        if step == 2:
                            near = a
            if best[3] is None:
                return best
        return best

    def box(s, c=None):
        c = s.f.x[:2] if c is None else c
        return np.r_[c - s.wh / 2, c + s.wh / 2]

    def __call__(s, im, found=None):
        """found: (time of the picture, boxes) when an answer of the detector arrives"""
        s.t += 1
        c, sd = s.f.predict()
        s.half = min(150, 8 + 3 * sd)
        s.where = c.copy()
        old = s.score
        s.score, z, wh, place = s.look(im, c, s.half)
        s.ok = s.score >= s.lost
        if s.ok:
            s.f.correct(z)
            s.wh = s.wh * 0.7 + wh * 0.3
            if s.kind == 'renew':
                s.album = [cut(im, place)]
            elif s.kind != 'keep' and s.sure < s.score < FRESH and s.score > old - 0.03:
                s.album = s.album[:1] + (s.album[1:] + [cut(im, place)])[1 - ALBUM :]
        else:
            s.f.x[2:] *= 0.9  # without a sight the old speed is worth less and less
            s.f.x[:2] = np.clip(s.f.x[:2], 0, [W, H])
        s.log[s.t] = s.box()
        if found:
            s.ask(im, *found)
        return s.box(), s.ok, s.score

    def ask(s, im, t, boxes):
        """the answer of the detector belongs to picture t: compare it with the own box of that time"""
        was = s.log[t]
        shift = s.log[s.t] - was
        near = max(boxes, key=lambda b: iou(b, was), default=None)
        if s.ok and near is not None and iou(near, was) > 0.3:
            s.away = 0
            if iou(near, was) < 0.75:  # the own box has slid: take the one of the detector, moved on by the way since then
                s.take(im, near + shift, keep_speed=True)
            return
        s.away += 1
        if s.ok and s.away < 2:
            return  # one missing answer is no reason to stop
        middle = lambda b: (b[:2] + b[2:]) / 2 + (shift[:2] + shift[2:]) / 2
        far = lambda b: np.hypot(*(middle(b) - s.f.x[:2]))
        # lost: take the nearest trolley inside the circle of the filter. Twice nothing at the own place: the own box is wrong, take the nearest one
        b = [b for b in boxes if s.away >= 2 or far(b) < 40 + 3 * math.sqrt(s.f.P[0, 0])]
        if b:
            if s.ok:
                s.album = s.album[:1]  # the newer pictures may show something else
            s.take(im, min(b, key=far) + shift, keep_speed=False)

    def take(s, im, b, keep_speed):
        v, P = s.f.x[2:].copy(), s.f.P.copy()
        s.f = Filter(*(b[:2] + b[2:]) / 2)
        if keep_speed:
            s.f.x[2:], s.f.P = v, P
        s.wh = b[2:] - b[:2]
        s.album = s.album[:1] + (s.album[1:] + [cut(im, b)])[1 - ALBUM :]
        s.ok, s.away, s.score = True, 0, 1.0
        s.log[s.t] = s.box()


class Ready:
    def __init__(s, im, box, kind):
        if kind == 'VitTrack':
            p = cv2.TrackerVit_Params()
            p.net = ROOT + '/C3/net/object_tracking_vittrack_2023sep.onnx'
            s.t = cv2.TrackerVit_create(p)
        else:
            s.t = dict(KCF=cv2.TrackerKCF_create, CSRT=cv2.TrackerCSRT_create)[kind]()
        s.t.init(im, tuple(int(round(v)) for v in (box[0], box[1], box[2] - box[0], box[3] - box[1])))
        s.kind, s.last = kind, np.array(box, float)

    def __call__(s, im, found=None):
        ok, b = s.t.update(im)
        if ok:
            s.last = np.array([b[0], b[1], b[0] + b[2], b[1] + b[3]], float)
        return s.last, bool(ok), s.t.getTrackingScore() if s.kind == 'VitTrack' else float(ok)


def detector(q, kind, number):
    """the pretend detector: {picture in which the answer arrives: (picture that it saw, boxes)}. Every film has its own stream of chance"""
    r = np.random.default_rng([99, KINDS.index(kind), number])
    o = {}
    for t in range(FPS, N - 4, FPS):
        b = [x + r.normal(0, 2, 4) for x, s in ((q['box'][t], q['seen'][t]), (q['box2'][t], q['seen2'][t])) if s > 0.4 and r.random() > 0.15]
        o[t + 4] = (t, b)
    return o


OWN, READY = ['keep', 'renew', 'sure', 'detector'], ['KCF', 'CSRT', 'VitTrack']


def follow(q, kind, film=None, **k):
    """film = (kind of the film, number). The time is the one of the tracker alone: the answers of the detector are ready before the clock starts"""
    cv2.setRNGSeed(1)
    t = (Own if kind in OWN else Ready)(q['im'][0], q['box'][0], kind, **k)
    d = detector(q, *film) if kind == 'detector' else {}
    o = [(q['box'][0], True, 1.0)]
    a = time.perf_counter()
    for i in range(1, N):
        o.append(t(q['im'][i], d.get(i)))
    ms = (time.perf_counter() - a) / (N - 1) * 1000
    return np.array([x[0] for x in o]), np.array([x[1] for x in o]), np.array([x[2] for x in o]), ms


def ground(b):
    """the middle of the lower edge of the box, on the floor: metres to the front and to the side"""
    d = CAM * F / np.maximum(b[:, 3] - 179.5, 4)
    return np.c_[d, ((b[:, 0] + b[:, 2]) / 2 - 239.5) / F * d]


def losses(seen, ok, off):
    """[(first picture, seconds until the tracker says "lost", or None if it never does so in this loss)]"""
    found, i = [], 1
    while i < N:
        if i + 5 <= N and (seen & ok & off)[i : i + 5].all():
            j = i
            while j < N and ok[j] and off[j]:  # the same loss goes on, also while the trolley is hidden
                j += 1
            found.append((i, (j - i) / FPS if j < N and not ok[j] else None))
            i = j
        i += 1
    return found


def judge(q, box, ok):
    """the numbers for one film, see WHAT IS COUNTED"""
    I = np.array([iou(a, b) for a, b in zip(box, q['box'])])
    seen, off = q['seen'] >= 0.5, I < 0.2
    use = np.arange(N) > 0  # the box of the first picture was given
    e = np.hypot(*(ground(box) - ground(q['box'])).T) * 100
    L = losses(seen, ok, off)
    fine = ok & seen & ~off & use
    turned = np.abs(q['a'][:, 2] - q['a'][0, 2]) >= math.pi / 2  # the trolley has turned by a quarter or more
    return dict(
        overlap=float(np.where(ok, I, 0)[seen & use].mean()),
        good=float((ok & (I >= 0.5))[seen & use].mean()),
        no_box=float((~ok)[seen & use].mean()),
        end=bool((ok & (I >= 0.5))[-10:].mean() >= 0.8),
        sure_but_wrong=float((ok & off)[use].mean()),
        lost=len(L),
        first=[i for i, _ in L],
        wait=[w for _, w in L],
        quarter=[int((ok & (I >= 0.5) & seen & turned & use).sum()), int((seen & turned & use).sum())],
        cm=float(np.median(e[fine])) if fine.any() else None,
    )


def mean(rows):
    waits = [w for r in rows for w in r['wait']]
    return dict(
        films=len(rows),
        overlap=float(np.mean([r['overlap'] for r in rows])),
        good=float(np.mean([r['good'] for r in rows])),
        no_box=float(np.mean([r['no_box'] for r in rows])),
        end=int(sum(r['end'] for r in rows)),
        sure_but_wrong=float(np.mean([r['sure_but_wrong'] for r in rows])),
        lost=len(waits),
        not_noticed=sum(w is None for w in waits),
        wait=float(np.median([w for w in waits if w is not None])) if any(w is not None for w in waits) else None,
        with_loss=sum(r['lost'] > 0 for r in rows),
        end_with_loss=sum(r['end'] and r['lost'] > 0 for r in rows),
        quarter=[int(v) for v in np.sum([r['quarter'] for r in rows], 0)],
        cm=float(np.median([r['cm'] for r in rows if r['cm'] is not None])),
    )


def show(name, rows):
    m = mean(rows)
    ends = [sum(r['end'] for r in rows[i : i + 8]) for i in (0, 8, 16)]
    print(name, {a: round(b, 2) if isinstance(b, float) else b for a, b in m.items()}, 'to the end, by kind (of 8)', ends, flush=True)


if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'choose':
        Q = [((k, n), read(k, n)) for k in KINDS for n in range(100, 108) if os.path.exists(f'{FILMS}{k}_{n}.npz')]
        print(len(Q), 'films')
        for kind in OWN:
            for lost, sure in [(0.5, 0.65), (0.5, 0.75), (0.6, 0.75), (0.7, 0.75), (0.7, 0.8)]:
                if kind in ('keep', 'renew') and sure != 0.75:
                    continue
                rows = [judge(q, *follow(q, kind, film, lost=lost, sure=sure)[:2]) for film, q in Q]
                show(f'{kind} {lost} {sure}', rows)
        for kind in READY:
            show(kind, [judge(q, *follow(q, kind)[:2]) for _, q in Q])
    if what == 'run':
        J = dict(settings=dict(lost=LOST, sure=SURE, fresh=FRESH, album=ALBUM, opencv=cv2.__version__), films={}, ms={})
        for k in KINDS:
            for n in range(30):
                q = read(k, n)
                for kind in OWN + READY:
                    b, ok, sc, ms = follow(q, kind, (k, n))
                    J['films'][f'{kind}/{k}/{n}'] = judge(q, b, ok)
                    J['ms'].setdefault(kind, []).append(round(ms, 2))
                    if (kind, k, n) == ('renew', 'turns', 4):  # the film of the animation: the box has slid to the floor, the score stays high
                        J['slide'] = dict(score_at_the_end=round(float(sc[-1]), 3), overlap_at_the_end=round(iou(b[-1], q['box'][-1]), 3))
            json.dump(J, open(OUT, 'w'))
            print(k, 'finished', flush=True)
        J['ms'] = {k: float(np.median(v)) for k, v in J['ms'].items()}
        json.dump(J, open(OUT, 'w'))
    if what == 'time':  # once more, when the computer has nothing else to do
        J = json.load(open(OUT))
        Q = [((k, n), read(k, n)) for k in KINDS for n in range(4)]
        J['ms'] = {kind: float(np.median([follow(q, kind, film)[3] for film, q in Q])) for kind in OWN + READY}
        json.dump(J, open(OUT, 'w'), indent=1)
    if what in ('run', 'time', 'table'):
        from math import comb

        J = json.load(open(OUT))
        T = {}
        for kind in OWN + READY:
            for k in KINDS + ['all']:
                T[f'{kind}/{k}'] = mean([v for a, v in J['films'].items() if a.startswith(kind + '/') and (k == 'all' or f'/{k}/' in a)])
                print(f'{kind:9s}{k:7s}', {a: round(b, 2) if isinstance(b, float) else b for a, b in T[f'{kind}/{k}'].items()}, J['ms'][kind] if k == 'all' else '')
        J['table'] = T
        J['tests'] = {}
        for a, b in [('keep', 'renew'), ('keep', 'sure'), ('renew', 'sure'), ('sure', 'detector'), ('sure', 'KCF'), ('sure', 'CSRT'), ('sure', 'VitTrack'), ('detector', 'VitTrack')]:
            x = [J['films'][f'{a}/{k}/{n}']['end'] for k in KINDS for n in range(30)]
            y = [J['films'][f'{b}/{k}/{n}']['end'] for k in KINDS for n in range(30)]
            m, n = sum(p and not q for p, q in zip(x, y)), sum(q and not p for p, q in zip(x, y))
            p = min(1.0, 2 * sum(comb(m + n, i) for i in range(min(m, n) + 1)) / 2 ** (m + n)) if m + n else 1.0
            J['tests'][f'{a} / {b}'] = dict(only_first=m, only_second=n, p=p)
            print(a, b, 'followed to the end: only', a, m, '| only', b, n, '| exact McNemar test p = %.4f' % p)
        json.dump(J, open(OUT, 'w'), indent=1)
