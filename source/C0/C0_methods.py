"""The other methods of lecture C0, written out with numpy, and what they give on our pictures.   .venv/bin/python C0/C0_methods.py  -> C0/C0_methods.json

Voting for lines (a gauge) and circles (two biscuits that grew together), a threshold for each neighbourhood, the difference to the empty belt, edges after Canny,
distance and watershed, comparison with a template, an edge finer than a pixel, a scratch, a moving belt."""
import json
import math
from pathlib import Path

import cv2
import numpy as np

from C0_offline import GOOD, picture, places, recorded, see, vision

J = {}


def arr(p):
    return np.array([p.red, p.green, p.blue], float).reshape(3, 96, 128).transpose(1, 2, 0)


def mask_of(rows):
    return np.array([[c == '1' for c in bin(r)[2:].zfill(128)] for r in rows])


def span(a):
    a = np.asarray(a, float)
    return [round(float(v), 4) for v in (a.mean(), a.std(ddof=1), a.min(), a.max())]


# ---------------------------------------------------------------- a gauge, 0 to 10 bar over 270 degrees
G = 160                                              # pixels in width and height


def gauge(bar, seed=0, noise=6, light=1.0, shift=(0, 0)):
    """Grey picture of a gauge. The needle points to 'bar'. Drawn four times larger and reduced, as a camera averages over a pixel."""
    k, n = 4, G * 4
    im = np.full((n, n), 70.0)
    c = (n / 2 + k * shift[0], n / 2 + k * shift[1])
    yy, xx = np.mgrid[0:n, 0:n] + 0.5
    r = np.hypot(xx - c[0], yy - c[1])
    im[r < 72 * k] = 40
    im[r < 67 * k] = 215
    for i in range(0, 51):
        a = math.radians(225 - 270 * i / 50)
        u, v = math.cos(a), -math.sin(a)
        long_, wide = (9, 1.3) if i % 5 == 0 else (5, 0.7)
        cv2.line(im, (round(c[0] + 63 * k * u), round(c[1] + 63 * k * v)), (round(c[0] + (63 - long_) * k * u), round(c[1] + (63 - long_) * k * v)), 45, round(wide * k))
    a = math.radians(225 - 27 * bar)
    u, v = math.cos(a), -math.sin(a)
    tip, tail = (c[0] + 50 * k * u, c[1] + 50 * k * v), (c[0] - 14 * k * u, c[1] - 14 * k * v)
    side = np.array([-v, u]) * 1.7 * k
    cv2.fillConvexPoly(im, np.round(np.array([tail + side, tail - side, tip - side * 0.45, tip + side * 0.45])).astype(np.int32), 30, cv2.LINE_AA)
    cv2.circle(im, (round(c[0]), round(c[1])), 5 * k, 30, -1, cv2.LINE_AA)
    im = cv2.resize(im, (G, G), interpolation=cv2.INTER_AREA) * light
    return np.clip(np.round(im + np.random.default_rng(seed).normal(0, noise, im.shape)), 0, 255)


def edges(im, blur=1.0):
    """Change of brightness to the right and downwards, and its size."""
    s = cv2.GaussianBlur(im.astype(np.float32), (0, 0), blur) if blur else im.astype(np.float32)
    gx, gy = cv2.Sobel(s, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(s, cv2.CV_32F, 0, 1, ksize=3) / 8
    return gx, gy, np.hypot(gx, gy)


def vote_lines(points, steps=360, size=G):
    """Every point votes for all straight lines through it: x cos t + y sin t = d. Returns the votes, rows t (half degrees), columns d (pixels)."""
    t = np.radians(np.arange(steps) * 180 / steps)
    far = int(size * 0.75)
    acc = np.zeros((steps, 2 * far + 1), int)
    for x, y in points:
        d = np.round((x - size / 2) * np.cos(t) + (y - size / 2) * np.sin(t)).astype(int)
        acc[np.arange(steps), d + far] += 1
    return acc, far


def needle_points(im):
    """Dark points inside the ring of the scale: candidates for the needle."""
    yy, xx = np.mgrid[0:G, 0:G] + 0.5
    r = np.hypot(xx - G / 2, yy - G / 2)
    ys, xs = np.nonzero((im < 125) & (r < 50) & (r > 9))
    return [(x + 0.5, y + 0.5) for x, y in zip(xs, ys)]


def read_gauge(im):
    pts = needle_points(im)
    acc, far = vote_lines(pts)
    t, d = np.unravel_index(acc.argmax(), acc.shape)
    near = [(i, acc[i % 360].max()) for i in range(t - 6, t + 7)]
    w = np.array([max(0, v - 0.6 * acc.max()) for _, v in near], float)
    best = (np.array([i for i, _ in near]) * w).sum() / w.sum() / 2                 # degrees: direction of the normal
    a = math.radians(best)
    u, v = -math.sin(a), math.cos(a)                                                # direction of the line in the picture
    side = sum((x - G / 2) * u + (y - G / 2) * v for x, y in pts)                   # the needle is longer on one side
    if side < 0:
        u, v = -u, -v
    angle = math.degrees(math.atan2(-v, u))
    return ((225 - angle) % 360) / 27, acc, (t, d - far), pts


# ---------------------------------------------------------------- circles of a known radius
def vote_circles(mask, radius, gx=None, gy=None):
    """Every edge point votes for the middles that would fit. With the direction of the edge: only for two of them."""
    acc = np.zeros(mask.shape, np.float32)
    for y, x in zip(*np.nonzero(mask)):
        if gx is None:
            for a in np.linspace(0, 2 * np.pi, 90, endpoint=False):
                u, v = int(round(x + radius * math.cos(a))), int(round(y + radius * math.sin(a)))
                if 0 <= u < mask.shape[1] and 0 <= v < mask.shape[0]:
                    acc[v, u] += 1
        else:
            n = math.hypot(gx[y, x], gy[y, x])
            if n == 0:
                continue
            u, v = int(round(x + radius * gx[y, x] / n)), int(round(y + radius * gy[y, x] / n))        # towards the bright side
            if 0 <= u < mask.shape[1] and 0 <= v < mask.shape[0]:
                acc[v, u] += 1
    return acc


def outline_points(p, s=GOOD):
    white = mask_of(see(p, s)[3])
    inner = cv2.erode(white.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    return white, white & ~inner


def two_middles(p):
    """The two best middles of circles with a radius of 20 pixels (30 mm)."""
    white, rim = outline_points(p)
    s = cv2.GaussianBlur(white.astype(np.float32), (0, 0), 1.5)
    gx, gy = cv2.Sobel(s, cv2.CV_32F, 1, 0), cv2.Sobel(s, cv2.CV_32F, 0, 1)
    acc = cv2.GaussianBlur(vote_circles(rim, 20, gx, gy), (0, 0), 1.2)
    y, x = np.unravel_index(acc.argmax(), acc.shape)
    top = acc[y, x]
    rest = acc.copy()
    cv2.circle(rest, (int(x), int(y)), 14, 0, -1)
    y2, x2 = np.unravel_index(rest.argmax(), rest.shape)
    return acc, rim, (x, y, float(top)), (x2, y2, float(rest[y2, x2]))


# ---------------------------------------------------------------- thresholds
def local_threshold(values, window, more=0.0):
    """A pixel is white if it is brighter than the mean of its window (window x window pixels) plus 'more'."""
    return values > cv2.blur(values.astype(np.float32), (window, window), borderType=cv2.BORDER_REFLECT) + more


def otsu(values):
    v = np.round(values).astype(int).ravel()
    return vision.automatic(v.tolist())


def canny(im, low, high, blur=1.0):
    """All stages: blurred, size of the change, thin ridge, weak and strong points, final edges."""
    gx, gy, m = edges(im, blur)
    a = np.degrees(np.arctan2(gy, gx)) % 180
    thin = np.zeros_like(m)
    for y in range(1, m.shape[0] - 1):
        for x in range(1, m.shape[1] - 1):
            q = a[y, x]
            u, v = (1, 0) if q < 22.5 or q >= 157.5 else (1, 1) if q < 67.5 else (0, 1) if q < 112.5 else (-1, 1)
            if m[y, x] >= m[y + v, x + u] and m[y, x] >= m[y - v, x - u]:
                thin[y, x] = m[y, x]
    strong, weak = thin >= high, thin >= low
    n, lab = cv2.connectedComponents(weak.astype(np.uint8), connectivity=8)
    keep = np.isin(lab, np.unique(lab[strong])) & weak
    return dict(size=m, thin=thin, weak=weak, strong=strong, final=keep)


def template_score(im, t):
    """Normalised comparison (minus the mean, divided by the spread), best value over all places."""
    r = cv2.matchTemplate(im.astype(np.float32), t.astype(np.float32), cv2.TM_CCOEFF_NORMED)
    return float(r.max()), np.unravel_index(r.argmax(), r.shape)


if __name__ == '__main__':
    r = np.random.default_rng(11)
    e, first = [], []
    for k in range(200):
        bar = r.uniform(0.2, 9.8)
        got = read_gauge(gauge(bar, k))[0]
        e.append(got - bar)
        first.append((round(bar, 2), round(got, 2)))
    J['gauge'] = dict(error=span(e), worst=max(abs(v) for v in e), first=first[:6], points=len(read_gauge(gauge(6.4, 3))[3]), votes=int(read_gauge(gauge(6.4, 3))[1].max()), read=read_gauge(gauge(6.4, 3))[0])
    r = np.random.default_rng(11)                              # the same 200 gauges with the same noise, only the light is weaker
    dark, repaired = [], []
    for k in range(200):
        bar = r.uniform(0.2, 9.8)
        dark.append(read_gauge(gauge(bar, k, light=0.6))[0] - bar)
        repaired.append(read_gauge(gauge(bar, k, light=0.6) / 0.6)[0] - bar)      # the same as a limit of 75 instead of 125
    yy, xx = np.mgrid[0:G, 0:G] + 0.5
    ring = (np.hypot(xx - G / 2, yy - G / 2) < 50) & (np.hypot(xx - G / 2, yy - G / 2) > 9)
    r = np.random.default_rng(11)
    share = {v: [] for v in (1.0, 0.6)}                        # percent of the ring that counts as dark
    for k in range(200):
        bar = r.uniform(0.2, 9.8)
        for v in share:
            share[v].append(100 * (gauge(bar, k, light=v) < 125)[ring].mean())
    J['gauge']['dark_percent_of_the_ring'] = {str(v): span(a) for v, a in share.items()}
    J['gauge']['light_60_percent'] = dict(error=span(dark), worst=max(abs(v) for v in dark), more_than_half_a_bar=sum(abs(v) > 0.5 for v in dark), limit_lowered_too=dict(error=span(repaired), worst=max(abs(v) for v in repaired)))

    # circles: pairs against single ones, second peak divided by the first
    ratio, off = {'good': [], 'pair': [], 'bite': [], 'broken': [], 'burnt': []}, []
    for s in range(1, 11):
        for i, p in enumerate(places(s)):
            if p['kind'] in ratio:
                acc, rim, a, b = two_middles(picture(s, i))
                ratio[p['kind']].append(b[2] / a[2])
                for q in ([a, b] if p['kind'] == 'pair' else [a]):
                    off.append((p['kind'], min(math.hypot((q[0] - 63.5) * 1.5 - c[1], (47.5 - q[1]) * 1.5 - c[2]) for c in p['pieces'])))
    J['circles'] = dict(second_to_first={k: span(v) for k, v in ratio.items()}, middle_error_mm={k: span([d for kk, d in off if kk == k]) for k in ratio})
    cen = [(k, math.hypot(t.x - p['pieces'][0][1], t.y - p['pieces'][0][2])) for s in range(1, 11) for i, p in enumerate(places(s)) for k in [p['kind']] if k in ('broken', 'bite') for t in [see(picture(s, i), GOOD)[4][0]]]
    J['circles']['centre_of_area_error_mm'] = {k: span([d for kk, d in cen if kk == k]) for k in ('broken', 'bite')}

    # a threshold for each neighbourhood in the sun: how many pixels differ from the mask of red minus blue? The same 114 pictures for all
    J['local'] = {}
    for window in (15, 21, 31, 61):
        for more in (9,):                                      # the same number as in the picture topic2_local
            wrong, inside = [], []
            for s in range(1, 4):
                for i, p in enumerate(places(s)):
                    if p['kind'] != 'good':
                        continue
                    q = picture(s, i, 'sun')
                    truth = mask_of(see(q, dict(GOOD, IGNORE=0))[3])
                    got = local_threshold(np.array(q.brightness, float).reshape(96, 128), window, more)
                    wrong.append(100 * (got != truth).mean())
                    inside.append(100 * (got & truth).sum() / truth.sum())
            J['local'][window] = dict(wrong_percent=span(wrong), biscuit_white_percent=span(inside))
    q = [picture(s, i, 'sun') for s in range(1, 4) for i, p in enumerate(places(s)) if p['kind'] == 'good']
    J['local']['one_threshold_wrong_percent'] = span([100 * ((np.array(k.brightness).reshape(96, 128) > 100) != mask_of(see(k, dict(GOOD, IGNORE=0))[3])).mean() for k in q])

    # the empty belt taken away: largest change of a colour above 25
    empty = np.array([43.0, 61, 103])
    for light in ('morning', 'sun'):
        w, burnt = [], []
        for s in range(1, 4):
            for i, p in enumerate(places(s)):
                k = picture(s, i, light)
                got = cv2.medianBlur((np.abs(arr(k) - empty).max(2) > 25).astype(np.uint8), 3) > 0
                truth = mask_of(see(k, dict(GOOD, IGNORE=0))[3])
                if p['kind'] == 'good':                        # the same 114 pictures as above
                    w.append(100 * (got != truth).mean())
                if p['kind'] == 'burnt':
                    burnt.append(100 * (got & truth).sum() / truth.sum())
        J[f'empty_belt_{light}'] = dict(wrong_percent=span(w), burnt_found_percent=span(burnt))

    # an edge finer than a pixel: a strip of 40 to 41 pixels, each pixel is the mean over its area, noise 3.5
    r, count, fine = np.random.default_rng(5), [], []
    for _ in range(2000):
        a, w = r.uniform(5, 6), r.uniform(40, 41)
        x = np.arange(60)
        cover = np.clip(np.minimum(x + 1, a + w) - np.maximum(x, a), 0, 1)
        v = 69 + (142 - 69) * cover + r.normal(0, 3.5, 60)
        on = np.flatnonzero(v > 105.5)
        lo, hi = on[0], on[-1]
        count.append(hi - lo + 1 - w)
        fine.append((v[lo - 1:hi + 2] - 69).sum() / (142 - 69) - w)
        if len(fine) == 1:
            J['subpixel_example'] = dict(a=a, w=w, values=v.round(1).tolist())
    left = []
    for _ in range(2000):                                      # one edge: the pixel at the edge says which part of it is covered
        a = r.uniform(5, 6)
        x = np.arange(12)
        v = 69 + 73 * np.clip(x + 1 - a, 0, 1) + r.normal(0, 3.5, 12)
        k = 5
        left.append(k + 1 - np.clip((v[k] - 69) / 73, 0, 1) - a)
    whole = [np.round(a) - a for a in np.random.default_rng(6).uniform(5, 6, 2000)]
    J['subpixel'] = dict(whole_pixels=span(whole), count_pixels=span(count), sum_pixels=span(fine), edge_pixels=span(left))

    # template: a face, turned
    base = np.array(picture(1, 8).brightness, float).reshape(96, 128)
    p = places(1)[8]['pieces'][0]
    cx, cy = p[1] / 1.5 + 63.5, 47.5 - p[2] / 1.5
    tpl = cv2.getRectSubPix(base.astype(np.float32), (31, 31), (cx, cy))
    J['template'] = {}
    other = np.array(vision.Picture(np.dstack([recorded('morning')[8][..., ::-1], np.full((96, 128), 255, np.uint8)]).tobytes(), 4.0, 4321).brightness, float).reshape(96, 128)      # the same biscuit, a second picture with new noise
    for turn in list(range(0, 31, 2)) + list(range(35, 181, 5)):
        m = cv2.getRotationMatrix2D((cx, cy), turn, 1)
        J['template'][turn] = template_score(cv2.warpAffine(other.astype(np.float32), m, (128, 96), flags=cv2.INTER_LINEAR, borderValue=69), tpl)[0]
    J['template_light'] = {f: template_score(np.clip(other * f, 0, 255), tpl)[0] for f in (0.5, 1.5)}

    # Otsu: how small may the thing be? Two groups of numbers: 69 with a spread of 3.5 (belt), 142 with a spread of 8 (thing)
    r = np.random.default_rng(2)
    J['otsu_share'] = {}
    for share in (0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.002, 0.001):
        t = []
        for _ in range(20):
            n = 12288
            k = int(round(share * n))
            t.append(otsu(np.concatenate([r.normal(69, 3.5, n - k), r.normal(142, 8, k)])))
        J['otsu_share'][share] = span(t)

    # a moving belt: length of the smear in mm and pixels, belt 0.4 m/s, 1.5 mm per pixel
    J['smear'] = {ms: (0.4 * ms, 0.4 * ms / 1.5) for ms in (0.1, 0.5, 1, 2, 4, 8)}
    J['focal'] = dict(field_mm=192, distance_mm=400, sensor_mm=5.0, f_mm=5.0 * 400 / (192 + 5.0))
    print(json.dumps(J, indent=1)[:9000])
    Path(__file__).with_name('C0_methods.json').write_text(json.dumps(J, indent=1))
