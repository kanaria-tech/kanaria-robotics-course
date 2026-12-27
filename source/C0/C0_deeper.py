"""Numbers for the Go deeper part of C0.   .venv/bin/python C0/C0_deeper.py  -> C0/C0_deeper.json"""
import heapq
import json
import math
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from C0_methods import arr, canny, mask_of, span  # noqa: E402
from C0_offline import GOOD, picture, places, see, vision  # noqa: E402

J = {}
N3 = np.ones((3, 3), np.uint8)


def split_pair(mask):
    """Distance to the black, its peaks, then flooding from the peaks (watershed). Returns the distances, the number of peaks and a picture of labels (1, 2, ...)."""
    dist = cv2.distanceTransform(mask.astype(np.uint8), cv2.DIST_L2, 5)
    n, lab = cv2.connectedComponents((dist > 0.7 * dist.max()).astype(np.uint8))
    lab = lab.astype(int)
    heap = [(-dist[y, x], y, x) for y, x in zip(*np.nonzero(lab))]
    heapq.heapify(heap)
    while heap:                                               # the water rises: always the pixel with the largest distance next
        _, y, x = heapq.heappop(heap)
        for v, u in ((y, x + 1), (y, x - 1), (y + 1, x), (y - 1, x)):
            if 0 <= v < mask.shape[0] and 0 <= u < mask.shape[1] and mask[v, u] and not lab[v, u]:
                lab[v, u] = lab[y, x]
                heapq.heappush(heap, (-dist[v, u], v, u))
    return dist, n - 1, lab


def split_opencv(mask):
    """The same peaks, but flooded by cv2.watershed on a grey picture of the distances (far = dark), as many programs on the web do it."""
    dist = cv2.distanceTransform(mask.astype(np.uint8), cv2.DIST_L2, 5)
    n, lab = cv2.connectedComponents((dist > 0.7 * dist.max()).astype(np.uint8))
    lab = np.where(mask, lab, n + 5).astype(np.int32)         # 0 = not known yet, n + 5 = ground
    grey = (255 - 255 * dist / dist.max()).astype(np.uint8)
    cv2.watershed(np.dstack([grey] * 3), lab)
    return np.where((lab > 0) & (lab < n), lab, 0)


def scratch(seed, there=True, S=160):
    """A grey metal plate, lit unevenly, with a thin dark scratch."""
    r = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:S, 0:S]
    im = 175 - 0.45 * xx - 0.2 * yy + 7 * np.sin(yy / 23 + r.uniform(0, 6))
    line = np.zeros((4 * S, 4 * S), np.float32)
    if there:
        a, b = r.uniform(25, 135, 2), r.uniform(-1.2, 1.2)
        t = np.linspace(-28, 28, 20)
        pts = np.stack([a[0] + t * math.cos(b), a[1] + t * math.sin(b) + 2.0 * np.sin(t / 14)], 1)
        cv2.polylines(line, [np.round(pts * 4).astype(np.int32)], False, 1.0, 4, cv2.LINE_AA)
    line = cv2.resize(line, (S, S), interpolation=cv2.INTER_AREA)
    return np.clip(im - 26 * line + r.normal(0, 4, im.shape), 0, 255), line > 0.35


def find_scratch(im, limit=7, longest=18, smooth=True):
    s = cv2.GaussianBlur(im.astype(np.float32), (0, 0), 0.9) if smooth else im.astype(np.float32)
    hat = cv2.morphologyEx(s, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    white = (hat > limit).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(white, connectivity=8)
    keep = np.isin(lab, [i for i in range(1, n) if max(st[i, 2], st[i, 3]) >= longest])
    return s, hat, white > 0, keep


if __name__ == '__main__':
    # G1: noise after filters; work
    r = np.random.default_rng(1)
    z = r.normal(0, 3.5, (400, 400)).astype(np.float32)
    J['filter_noise'] = {'none': float(z.std()), 'mean 3x3': float(cv2.blur(z, (3, 3)).std()), '1 2 1': float(cv2.sepFilter2D(z, -1, np.array([1, 2, 1]) / 4, np.array([1, 2, 1]) / 4).std()), 'mean 5x5': float(cv2.blur(z, (5, 5)).std())}

    # G2: within and between for one picture
    p = picture(1, [i for i, q in enumerate(places(1)) if q['kind'] == 'good' and not q['crumbs']][0])
    v = np.array(p.brightness, float)
    T = vision.automatic(p.brightness)
    a, b = v[v <= T], v[v > T]
    w0, w1 = len(a) / len(v), len(b) / len(v)
    J['otsu'] = dict(T=T, w0=w0, w1=w1, m0=a.mean(), m1=b.mean(), total=v.var(), within=w0 * a.var() + w1 * b.var(), between=w0 * w1 * (a.mean() - b.mean()) ** 2)

    # G3: Canny on the same picture
    c = canny(v.reshape(96, 128), 5, 10, 0.8)
    J['canny'] = {k: int(q.sum()) for k, q in c.items() if k in ('weak', 'strong', 'final')} | {'above_low_before_thinning': int((c['size'] >= 5).sum())}

    # G4: opening twice, and parting the pairs
    same, parts, err, err_cv = 0, [], [], []
    for s in range(1, 11):
        for i, q in enumerate(places(s)):
            m = mask_of(see(picture(s, i), dict(GOOD, IGNORE=0))[2]).astype(np.uint8)
            o1 = cv2.morphologyEx(m, cv2.MORPH_OPEN, N3)
            same += int((cv2.morphologyEx(o1, cv2.MORPH_OPEN, N3) == o1).all())
            if q['kind'] in ('pair', 'good', 'broken', 'bite', 'burnt'):
                t = see(picture(s, i), GOOD)[4][0]
                mask = np.zeros((96, 128), bool)
                for y, x0, x1 in t.runs:
                    mask[y, x0:x1 + 1] = True
                mask = cv2.morphologyEx(mask.astype(np.uint8), cv2.MORPH_CLOSE, N3) > 0        # single black dots would be holes in the distance
                d, n, lab = split_pair(mask)
                parts.append((q['kind'], n))
                if q['kind'] == 'pair' and n == 2:
                    for labels, out in ((lab, err), (split_opencv(mask), err_cv)):
                        for k in (1, 2):
                            ys, xs = np.nonzero(labels == k)
                            x, y = (xs.mean() + .5 - 64) * 1.5, (48 - ys.mean() - .5) * 1.5
                            out.append(min(math.hypot(x - c_[1], y - c_[2]) for c_ in q['pieces']))
    J['opening_twice_same'] = [same, 600]
    J['watershed'] = dict(parts={k: [sum(1 for a, n in parts if a == k and n == m) for m in (1, 2, 3)] for k in ('good', 'pair', 'burnt', 'broken', 'bite')}, middle_error_mm=span(err), middle_error_mm_opencv=span(err_cv))

    # G5: the second moments of one pair
    i = [i for i, q in enumerate(places(1)) if q['kind'] == 'pair'][0]
    t = see(picture(1, i), GOOD)[4][0]
    px = np.array([(x, y) for y, x0, x1 in t.runs for x in range(x0, x1 + 1)], float)
    q = px - px.mean(0)
    J['moments'] = dict(n=len(px), xx=(q[:, 0] ** 2).mean() + 1 / 12, yy=(q[:, 1] ** 2).mean() + 1 / 12, xy=(q[:, 0] * q[:, 1]).mean(), angle=t.angle, length=t.length, width=t.width)
    J['moments']['ellipse_against_true_length'] = [t.length, 2 * 60 + 0.0]

    # G8: noise of the hue: colours of the lecture with a noise of 6 per number
    r = np.random.default_rng(3)
    J['hue_noise'] = {}
    for name, rgb in (('good biscuit', (183, 150, 92)), ('belt', (43, 61, 103)), ('burnt biscuit', (83, 65, 48)), ('burnt, 1/4 of the light', (20.5, 16.25, 12)), ('nearly grey', (150, 152, 155))):
        x = np.clip(np.array(rgb) + r.normal(0, 6, (20000, 3)), 0, 255)
        h = cv2.cvtColor((x / 255).astype(np.float32)[None], cv2.COLOR_RGB2HSV)[0]
        a = np.radians(h[:, 0])
        J['hue_noise'][name] = dict(hue=math.degrees(math.atan2(np.sin(a).mean(), np.cos(a).mean())) % 360, spread=math.degrees(math.sqrt(-2 * math.log(math.hypot(np.sin(a).mean(), np.cos(a).mean())))), saturation=float(np.mean(h[:, 1])))

    # G10: guard band. True areas: normal, 2,800 +- 100 mm2. Limit for the true area: 2,700 mm2. The camera measures with a spread u.
    x = np.linspace(2300, 3300, 20001)[:-1] + 0.025                 # middles of small steps, so no step lies on the limit
    f = np.exp(-((x - 2800) / 100) ** 2 / 2)
    f /= f.sum()
    phi = lambda z: 0.5 * (1 + np.vectorize(math.erf)(z / math.sqrt(2)))
    J['guard'] = {}
    for u in (6.8, 30.0):
        rows = []
        for g in np.arange(-1, 3.01, 0.25):
            accept = phi((x - 2700 - g * u) / u)
            rows.append((float(g), float((f * accept)[x < 2700].sum()), float((f * (1 - accept))[x >= 2700].sum())))
        J['guard'][u] = rows
    J['guard_all_rejected'] = {u: {k: float((f * (1 - phi((x - 2700 - k * u) / u))).sum()) for k in (0, 2)} for u in (6.8, 30.0)}      # good and bad ones together

    # G11: a scratch
    hit, false_, one, found, alarm = [], [], [], 0, 0
    for s in range(200):
        im, true = scratch(s)
        _, hat, white, keep = find_scratch(im)
        near = cv2.dilate(true.astype(np.uint8), np.ones((5, 5))) > 0
        hit.append(100 * (keep & near).any() and 100 * (cv2.dilate(keep.astype(np.uint8), np.ones((5, 5))) > 0)[true].mean())
        false_.append(int((keep & ~near).sum()))
        found += int((keep & near).sum() >= 10)
        im, _ = scratch(5000 + s, False)
        alarm += int(find_scratch(im)[3].any())
    new = {}                                                  # 400 new plates of each kind, for the choice of the limit
    good_, bad_ = [scratch(20000 + s) for s in range(400)], [scratch(30000 + s, False)[0] for s in range(400)]
    for limit in (12, 10, 9, 8, 7, 6, 5, 4):
        h = sum(int((find_scratch(im, limit)[3] & (cv2.dilate(true.astype(np.uint8), np.ones((5, 5))) > 0)).sum() >= 10) for im, true in good_)
        new[limit] = [h, sum(int(find_scratch(im, limit)[3].any()) for im in bad_)]
    J['scratch_limits'] = dict(n=400, found_and_false_alarms=new)
    J['scratch_not_smoothed'] = {k: [sum(int((find_scratch(im, k, smooth=False)[3] & (cv2.dilate(true.astype(np.uint8), np.ones((5, 5))) > 0)).sum() >= 10) for im, true in good_), sum(int(find_scratch(im, k, smooth=False)[3].any()) for im in bad_)] for k in (7, 9, 10, 11, 12)}
    print('not smoothed', J['scratch_not_smoothed'])
    print('scratch limits', new)
    old = [sum(int((find_scratch(scratch(s)[0], k)[3] & (cv2.dilate(scratch(s)[1].astype(np.uint8), np.ones((5, 5))) > 0)).sum() >= 10) for s in range(200)) for k in (9, 8, 7)]
    J['scratch_first_200'] = dict(zip((9, 8, 7), old))
    J['scratch'] = dict(length_found_percent=span(hit), false_pixels=span(false_), plates_found=[found, 200], false_alarms=[alarm, 200])
    print(json.dumps(J, indent=1, default=float)[:6000])
    Path(__file__).with_name('C0_deeper.json').write_text(json.dumps(J, indent=1, default=float))
