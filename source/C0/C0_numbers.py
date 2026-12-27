"""All measured numbers of lecture C0 that come from the pictures of the exercise.   .venv/bin/python C0/C0_numbers.py   -> C0/C0_numbers.json
Shifts 1 to 10 = 600 pictures: 460 good biscuits (380 single ones, 40 pairs) and 180 bad ones. No Webots: the recorded pictures and the program parts of the exercise."""
import json
import math
from pathlib import Path

import cv2
import numpy as np

from C0_offline import DELIVERED, GOOD, picture, places, play, recorded, see, vision

R, S10 = {}, range(1, 11)
COL = dict(DELIVERED, LOOK_AT='red minus blue', THRESHOLD=0, IGNORE=100)


def rgb(p):
    return np.array([p.red, p.green, p.blue], float).reshape(3, 96, 128)


def mask_of(rows):
    return np.array([[c == '1' for c in bin(r)[2:].zfill(128)] for r in rows])


def sd(a):
    return float(np.std(a, ddof=1))


def span(a):
    a = np.asarray(a, float)
    return [round(float(v), 3) for v in (a.mean(), sd(a), a.min(), a.max())]


# ------------------------------------------------------------------ 1. brightness and colour, morning and sun
out = {}
for light in ('morning', 'sun'):
    rows = {k: [] for k in ('belt', 'good', 'burnt')}
    for s in S10:
        for i, p in enumerate(places(s)):
            if p['kind'] not in ('good', 'burnt') or i % 3 and p['kind'] == 'good' or light == 'sun' and not 40 <= i:
                continue
            raw, m = recorded(light)[60 * (s - 1) + i].astype(float), recorded('morning')[60 * (s - 1) + i].astype(float)
            thing = cv2.erode(((m[..., 0] - m[..., 2]) > 0).astype(np.uint8), np.ones((5, 5))) > 0
            rows[p['kind']].append(np.median(raw[thing], 0))
            rows['belt'].append(np.median(raw[70:, 5:25].reshape(-1, 3), 0))
    out[light] = {k: dict(rgb=np.mean(v, 0).round(1).tolist(), brightness=span(np.mean(v, 1)), red_minus_blue=span(np.array(v)[:, 0] - np.array(v)[:, 2])) for k, v in rows.items()}
R['colours'] = out
p = [picture(1, 0).brightness, vision.Picture(b'\x00' * 49152, 4.0, 5).brightness]
one = [rgb(vision.Picture(np.dstack([recorded('morning')[0][..., ::-1], np.full((96, 128), 255, np.uint8)]).tobytes(), 4.0, k)) for k in range(30)]
R['noise'] = dict(one_colour=sd(np.array(one)[:, 0, 80, 10:110] - 43), brightness=sd(np.array(one)[:, :, 80, 10:110].mean(1)), red_minus_blue=sd(np.array(one)[:, 0, 80, 10:110] - np.array(one)[:, 2, 80, 10:110]))

# ------------------------------------------------------------------ 2. the experiments, ten shifts
CR = dict(IGNORE=100)
BEST = dict(GOOD)
E = {'1 delivered': {}, '2 ignore': CR, '2 clean 1': dict(CLEAN=1), '2 clean 2': dict(CLEAN=2), '2 clean 6': dict(CLEAN=6), '3 T60': dict(CR, THRESHOLD=60), '3 T120': dict(CR, THRESHOLD=120), '3 T140': dict(CR, THRESHOLD=140),
     '3 auto': dict(CR, THRESHOLD=None), '4 colour': COL, '4 colour dark': dict(COL, DARKEST=100), '5 2500': BEST, '5 2600': dict(BEST, SMALLEST=2600), '5 2700': dict(BEST, SMALLEST=2700), '5 2800': dict(BEST, SMALLEST=2800),
     '6 brightness': dict(CR, LIGHT='sun'), '6 auto': dict(CR, LIGHT='sun', THRESHOLD=None), '6 colour': dict(BEST, LIGHT='sun'), '7 hood': dict(BEST, LIGHT='hood'), '8 2ms': dict(BEST, EXPOSURE=2.0), '8 8ms': dict(BEST, EXPOSURE=8.0),
     '8 16ms': dict(BEST, EXPOSURE=16.0), '8 adapted': dict(BEST, EXPOSURE=1.0, CLEAN=1, DARKEST=25)}
R['experiments'] = {}
for name, k in E.items():
    r = [play(s, **k) for s in S10]
    R['experiments'][name] = dict(thrown=[x['thrown'] for x in r], passed=[x['passed'] for x in r], burnt=[x['which'].get('burnt', 0) for x in r], sums=[sum(x['thrown'] for x in r), sum(x['passed'] for x in r)], cost=sum(x['cost'] for x in r))
    print(name, R['experiments'][name])


def own(t, *_):
    return len(t) == 1 and t[0].light >= 95 and (t[0].area >= 4249 or t[0].area >= 2516 and t[0].full >= 0.955)


r = [play(s, own, **COL) for s in S10]
R['own_rule'] = dict(thrown=[x['thrown'] for x in r], passed=[x['passed'] for x in r])

# ------------------------------------------------------------------ 3. what is measured on each thing, and the truth
T = []
for s in S10:
    for i, p in enumerate(places(s)):
        t = see(picture(s, i), COL)[4]
        if t:
            T.append((p['kind'], t[0], p, s, i))
R['features'] = {k: {f: span([getattr(t, f) for kk, t, *_ in T if kk == k]) for f in ('area', 'light', 'full', 'length', 'width')} for k in ('good', 'pair', 'burnt', 'broken', 'bite')}
err = [t.area - p['area'] for k, t, p, *_ in T if k == 'good']
R['area_error'] = span(err)
R['true_area'] = span([p['area'] for k, t, p, *_ in T if k == 'good'])
R['area_by_threshold'] = {}
for th in (80, 100, 120):
    R['area_by_threshold'][th] = span([see(picture(s, i), dict(DELIVERED, IGNORE=100, THRESHOLD=th))[4][0].area - p['area'] for k, t, p, s, i in T if k == 'good' and s <= 3])
g, b = np.array([t.area for k, t, *_ in T if k == 'good']), np.array([t.area for k, t, *_ in T if k == 'bite'])
gf, bf = np.array([t.full for k, t, *_ in T if k == 'good']), np.array([t.full for k, t, *_ in T if k == 'bite'])
L = list(range(2400, 3101, 10))
R['limit'] = dict(at=L, thrown=[int((g < v).sum()) for v in L], passed=[int((b >= v).sum()) for v in L], good=len(g), bites=len(b))
F = [round(0.930 + 0.001 * k, 3) for k in range(51)]
R['limit_full'] = dict(at=F, thrown=[int((gf < v).sum()) for v in F], passed=[int((bf >= v).sum()) for v in F])
for price in (1, 10):
    c = [a + price * q for a, q in zip(R['limit']['thrown'], R['limit']['passed'])]
    R[f'cost_{price}'] = dict(best=L[int(np.argmin(c))], cost=min(c), curve=c)
c = [a + 10 * q for a, q in zip(R['limit_full']['thrown'], R['limit_full']['passed'])]
R['cost_full'] = dict(best=F[int(np.argmin(c))], cost=min(c))
R['lists'] = dict(good_area=g.tolist(), bite_area=b.tolist(), good_full=gf.round(4).tolist(), bite_full=bf.round(4).tolist())

# ------------------------------------------------------------------ 4. the same biscuit thirty times (only the noise is new)
i = next(i for i, p in enumerate(places(1)) if p['kind'] == 'good' and not p['crumbs'])
j = next(i for i, p in enumerate(places(1)) if p['kind'] == 'broken')


def again(i, k, light='morning', **s):
    raw = recorded(light)[i]
    return see(vision.Picture(np.dstack([raw[..., ::-1], np.full((96, 128), 255, np.uint8)]).tobytes(), s.get('EXPOSURE', 4.0), 5000 + k), dict(COL, **s))[4][0]


a = [again(i, k) for k in range(30)]
R['thirty'] = dict(place=i, truth=places(1)[i]['area'], area=span([t.area for t in a]), x=span([t.x for t in a]), y=span([t.y for t in a]), light=span([t.light for t in a]), values=[t.area for t in a],
                   brightness=span([again(i, k, LOOK_AT='brightness', THRESHOLD=100).area for k in range(30)]), brightness_values=[again(i, k, LOOK_AT='brightness', THRESHOLD=100).area for k in range(30)],
                   true_xy=places(1)[i]['pieces'][0][1:3])
R['angle'] = dict(round_=[round(t.angle) for t in a[:12]], broken=span([again(j, k).angle for k in range(30)]), broken_place=j, broken_lw=[again(j, 0).length, again(j, 0).width], round_lw=[a[0].length, a[0].width])
turn = [(t.angle - math.degrees(math.atan2(p['pieces'][1][2] - p['pieces'][0][2], p['pieces'][1][1] - p['pieces'][0][1])) + 90) % 180 - 90 for k, t, p, *_ in T if k == 'pair']
R['angle']['pairs'] = span(turn)
R['angle']['pairs_worst'] = max(abs(v) for v in turn)
c = [(t.x - p['pieces'][0][1], t.y - p['pieces'][0][2]) for k, t, p, *_ in T if k == 'good']
R['centre_error'] = dict(x=span([q[0] for q in c]), y=span([q[1] for q in c]))

# ------------------------------------------------------------------ 5. thresholds that the program chooses
R['automatic'] = {k: span([see(picture(s, i), dict(DELIVERED, THRESHOLD=None))[1] for kk, t, p, s, i in T if kk == k]) for k in ('good', 'burnt')}
w = []
for kk, t, p, s, i in T:
    if kk == 'burnt':
        w.append(100 * mask_of(see(picture(s, i), dict(DELIVERED, THRESHOLD=None))[2]).mean())
R['automatic']['white_percent_burnt'] = span(w)

# ------------------------------------------------------------------ 6. finer than a pixel: the width of a biscuit along one row of pixels
count, fine, half = [], [], []
for k, t, p, s, i in T:
    if k != 'good':
        continue
    corners, x0, y0, turn, _ = p['pieces'][0]
    pts = np.array([(x0 + x * math.cos(turn) - y * math.sin(turn), y0 + x * math.sin(turn) + y * math.cos(turn)) for x, y in corners])
    row = round(47.5 - y0 / 1.5)
    yy = (47.5 - row) * 1.5
    cross = [a[0] + (b[0] - a[0]) * (yy - a[1]) / (b[1] - a[1]) for a, b in zip(pts, np.roll(pts, -1, 0)) if (a[1] - yy) * (b[1] - yy) < 0]
    true = max(cross) - min(cross)
    line = np.array(picture(s, i).red, float).reshape(96, 128)[row]                      # red: belt 43, edge of a biscuit about 160
    here = [r for r in t.runs if r[0] == row]
    lo, hi = here[0][1], here[-1][2]
    while line[lo] <= 100:
        lo += 1
    while line[hi] <= 100:
        hi -= 1
    count.append(1.5 * (hi - lo + 1) - true)
    left = lo - (line[lo] - 100) / (line[lo] - line[lo - 1])
    right = hi + (line[hi] - 100) / (line[hi] - line[hi + 1])
    fine.append(1.5 * (right - left) - true)
R['width_error'] = dict(count=span(count), fine=span(fine), n=len(count))

# ------------------------------------------------------------------ 7. mean and median of nine
belt = np.array([rgb(vision.Picture(np.dstack([recorded('morning')[0][..., ::-1], np.full((96, 128), 255, np.uint8)]).tobytes(), 1.0, 70 + k)) for k in range(5)])
ms = rgb(vision.Picture(np.dstack([recorded('morning')[0][..., ::-1], np.full((96, 128), 255, np.uint8)]).tobytes(), 4.0, 77)).mean(0)
flat = ms[72:94, 8:120].astype(np.float32)
R['filters'] = dict(before=sd(flat), mean9=sd(cv2.blur(flat, (3, 3))[1:-1, 1:-1]), median9=sd(cv2.medianBlur(flat, 3)[1:-1, 1:-1]))
R['dots'], R['dots_pixels'] = {}, {}
for ex in (0.5, 1.0, 2.0, 4.0):
    n = []
    for i in range(20):
        raw = mask_of(see(picture(1, i, 'morning', ex), dict(COL, IGNORE=0))[2])
        far = cv2.dilate(mask_of(see(picture(1, i), dict(COL, IGNORE=0))[2]).astype(np.uint8), np.ones((5, 5))) == 0
        n.append((100 * raw[far].mean(), int(raw[far].sum())))
    R['dots'][ex] = float(np.mean([a for a, _ in n]))
    R['dots_pixels'][ex] = span([a for _, a in n])

# ------------------------------------------------------------------ 8. checks of single sentences in the lecture
sun = {}
for name, k in {'brightness, limits as delivered': dict(CR, LIGHT='sun'), 'brightness, best limits': dict(BEST, LOOK_AT='brightness', THRESHOLD=100, LIGHT='sun'),
                'colour, limits as delivered': dict(COL, LIGHT='sun'), 'colour, best limits': dict(BEST, LIGHT='sun')}.items():
    r = [play(s, **k) for s in S10]
    sun[name] = dict(shift1=[r[0]['thrown'], r[0]['passed']], sums=[sum(x['thrown'] for x in r), sum(x['passed'] for x in r)])
R['sun_same_limits'] = sun
q, m = picture(1, i := next(i for i, p in enumerate(places(1)) if p['kind'] == 'good' and not p['crumbs'])), None
m = mask_of(see(q, COL)[3])
b_ = np.array(q.brightness).reshape(96, 128)[m]
R['threshold_140'] = dict(place=i, pixels=int(m.sum()), above=int((b_ > 140).sum()), mean=float(b_.mean()))
found = {k: [0, 0] for k in ('good', 'pair', 'burnt', 'broken', 'bite')}                    # exposure 16 ms: nothing found, something found
for s in S10:
    for i, p in enumerate(places(s)):
        found[p['kind']][bool(see(picture(s, i, 'morning', 16.0), dict(BEST, EXPOSURE=16.0))[4])] += 1
R['found_16ms'] = found
nuts = [vision.Picture(np.dstack([a[..., ::-1], np.full((96, 128), 255, np.uint8)]).tobytes(), 4.0, 1000 + i) for i, a in enumerate(recorded('morning', 'nut'))]      # the same noise as in C0_network.py
say = lambda t, small, dark: not t or len(t) == 1 and t[0].area >= small and t[0].light >= dark
R['nut'] = dict(n=len(nuts), delivered_passes=sum(say(see(p, DELIVERED)[4], 2000, 0) for p in nuts), only_colour_passes=sum(say(see(p, dict(COL, IGNORE=0))[4], 2000, 0) for p in nuts),
                only_crumb_limit_passes=sum(say(see(p, dict(DELIVERED, **CR))[4], 2000, 0) for p in nuts), both_pass=sum(say(see(p, COL)[4], 2000, 0) for p in nuts), best_values_pass=sum(say(see(p, BEST)[4], 2500, 100) for p in nuts),
                best_values_find_nothing=sum(not see(p, BEST)[4] for p in nuts), own_rule_passes=sum(own(see(p, COL)[4]) for p in nuts))
left, bright, ratio = [], {'burnt': [], 'others': []}, {'shifts 1 to 10': {}, 'shifts 11 to 40': {}}
for s in S10:
    for i, p in enumerate(places(s)):
        bright['burnt' if p['kind'] == 'burnt' else 'others'].append(int((np.array(picture(s, i).brightness) > 100).sum()))
        if p['kind'] != 'burnt':
            left.append(max([t.area for t in see(picture(s, i, 'morning', 16.0), dict(BEST, EXPOSURE=16.0, IGNORE=0))[4]], default=0))
R['largest_rest_16ms'] = span(left)                         # exposure 16 ms: the largest thing that is left of a biscuit that is not burnt, in mm²
R['pixels_above_100'] = {k: span(v) for k, v in bright.items()}
for s in range(1, 41):                                      # sun: brightness of the biscuit divided by the brightness of the belt in the same columns of the picture
    for i, p in enumerate(places(s)):
        q = picture(s, i, 'sun')
        _, _, raw, _, t = see(q, COL)
        b_, thing = np.array(q.brightness, float).reshape(96, 128), np.zeros((96, 128), bool)
        for y, x0, x1 in t[0].runs:
            thing[y, x0:x1 + 1] = True
        ground, n = np.where(mask_of(raw), np.nan, b_), thing.sum(0)
        belt_ = np.array([np.nanmedian(ground[:, x]) if n[x] else 0 for x in range(128)])
        kept = len(t) == 1 and t[0].area >= 2500 and b_[thing].mean() / ((belt_ * n).sum() / n.sum()) >= 1.25
        ratio['shifts 1 to 10' if s <= 10 else 'shifts 11 to 40'].setdefault(p['kind'], []).append((b_[thing].mean() / ((belt_ * n).sum() / n.sum()), kept))
R['beside_the_belt'] = {w: {k: dict(ratio=span([a for a, _ in v]), n=len(v), kept=sum(int(b) for _, b in v)) for k, v in d.items()} for w, d in ratio.items()}
R['threshold_60'] = [(i + 1, p['kind'], [t.area for t in things]) for i, p in enumerate(places(1)) for things in [see(picture(1, i), dict(DELIVERED, THRESHOLD=60, IGNORE=100))[4]] if len(things) != 1]
for name in ('sun_same_limits', 'threshold_140', 'found_16ms', 'nut', 'dots_pixels', 'largest_rest_16ms', 'pixels_above_100', 'beside_the_belt', 'threshold_60'):
    print(name, json.dumps(R[name]))
for name in ('noise', 'colours', 'own_rule', 'features', 'area_error', 'true_area', 'area_by_threshold', 'cost_full', 'thirty', 'angle', 'centre_error', 'automatic', 'width_error', 'filters', 'dots'):
    print(name, json.dumps(R[name])[:1500])
print({k: (v['best'], v['cost']) for k, v in R.items() if k.startswith('cost_')})
print([(a, t, q) for a, t, q in zip(L, R['limit']['thrown'], R['limit']['passed'])][::5])
print([(a, t, q) for a, t, q in zip(F, R['limit_full']['thrown'], R['limit_full']['passed'])][::3])
Path(__file__).with_name('C0_numbers.json').write_text(json.dumps(R, indent=1))
