import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import json, glob

do = do_(sys.argv[1:])
JP = ROOT + '/A3/A3_part2_chart_data.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}

# FIGURE A3_part2_slide40_simulation_ex2.gif
#        A3, part 2, "This week in simulation: ten centimetres" | Exercise and wrap-up
#        only this one: python3 A3/A3_part2_pictures_chart_data_and_recording.py ex
if do('ex'):
    f = sorted(glob.glob((ROOT + '/A3/rec2/*.jpg')))
    fr = []
    for p in f[::2]:
        a = cv2.imread(p)[..., ::-1].copy()
        q = a[:226, :866].astype(int)
        yy, xx = np.mgrid[0:226, 0:866]
        cy = ((q[..., 1] - q[..., 0] > 45) & (q[..., 2] > 200)) & ((xx > 842) | (yy < 6) | (yy > 216) | (xx < 4))
        a[:226, :866][cv2.dilate(cy.astype(np.uint8), np.ones((3, 3))) > 0] = (241, 244, 246)
        s = cv2.resize(a[280:781], (1000, 313), interpolation=cv2.INTER_AREA)
        m = cv2.resize(a[2:219, 2:858], (1000, 253), interpolation=cv2.INTER_AREA)
        o = np.full((578, 1000, 3), 255, np.uint8)
        o[:313] = s
        o[325:] = m
        fr.append(o)
    write_gif([np.ascontiguousarray(x) for x in [fr[-1]] * 14 + fr], GIF + 'A3_part2_slide40_simulation_ex2.gif', 16, 160)

# FIGURE A3_part2_slide06_topic3_alias.png
#        A3, part 2, "The rule: look more than twice as often" | topic A3.3 Signals
#        only this one: python3 A3/A3_part2_pictures_chart_data_and_recording.py alias
if do('alias'):
    W, H = 1240, 560
    c = Cv(W, H)
    c.rrect(1, 1, 1238, 558, 18, fill=LT)
    X = lambda t: 50 + 1140 * t
    y0, A = 290, 150
    t = np.linspace(0, 1, 1200)
    c.text(24, 48, 'reality: 9 per second', 32, SENSE, True)
    c.text(1216, 48, 'what the samples say: 1 per second', 32, ACT, True, 'r')
    c.line([(X(0), y0), (X(1), y0)], LINE, 3)
    c.line([(X(q), y0 - A * s_(2 * pi * 9 * q)) for q in t], SENSE, 4, 0.8)
    c.line([(X(q), y0 + A * s_(2 * pi * q)) for q in t], ACT, 6, 1, [16, 12])
    for j in range(11):
        p = (X(j / 10), y0 - A * s_(2 * pi * 0.9 * j))
        c.line([(p[0], y0), p], GRY, 3)
        c.circ(*p, 13, fill=INK)
    c.text(24, 528, 'black: 10 samples per second', 30, INK, True)
    a = c.arr()
    cv2.imwrite(AS + 'A3_part2_slide06_topic3_alias.png', a[..., ::-1])

# FIGURE A3_part2_slide37_topic9_leg.png
#        A3, part 2, "Does the laser still see the leg of a chair?" | topic A3.9 Reading a data sheet
#        only this one: python3 A3/A3_part2_pictures_chart_data_and_recording.py leg
if do('leg'):
    W, H = 1240, 520
    c = Cv(W, H)
    c.rrect(1, 1, 1238, 518, 18, fill=LT)
    o = (70, 260)
    da = math.radians(3.0)
    sc = 250
    for i in range(-5, 6):
        c.line([o, (o[0] + 1130 * c_(i * da), o[1] - 1130 * s_(i * da))], ACT, 2.5, 0.55)
    c.bot(*o, 0, 34)
    for d, off, hits in ((1.4, 0.35, 1), (4.0, 0.5, 0)):
        x = o[0] + d * sc
        y = o[1] - x * 0 - (d * sc) * math.tan(da * off)
        r = 20
        c.circ(x, y, r, fill=INK)
    a1 = o[0] + 1.4 * sc
    c.rrect(o[0] + 4 * sc - 150, 404, 300, 86, 10, fill=LT)
    c.rrect(a1 - 125, 366, 250, 84, 10, fill=LT)
    c.text(a1, 400, 'near: every leg', 32, GRN, True, 'c')
    c.text(a1, 436, 'is hit', 32, GRN, True, 'c')
    a2 = o[0] + 4 * sc
    c.text(a2, 440, 'far: falls between', 32, ACT, True, 'c')
    c.text(a2, 476, 'two beams', 32, ACT, True, 'c')
    c.text(24, 48, 'The same leg of a chair, seen by the same laser', 32, INK, True)
    c.text(24, 500, 'not to scale: fewer beams, thicker leg', 27, GRY)
    a = c.arr()
    cv2.imwrite(AS + 'A3_part2_slide37_topic9_leg.png', a[..., ::-1])
if do('ch'):
    r = np.random.default_rng(12)
    n = 120
    t = np.arange(n) / 100
    base = np.full(n, 50.0)
    w = r.normal(size=n) * 1.5
    J['noise'] = dict(
        t=t.round(3).tolist(),
        white=(base + w).round(2).tolist(),
        off=(base + 3.5 + w * 0.35).round(2).tolist(),
        drift=(base + t / 1.19 * 7 - 1 + w * 0.35).round(2).tolist(),
        spike=[round(float(v), 2) for v in base + w * 0.35],
        true=base.tolist(),
    )
    for i, v in ((17, -9), (48, -6.5), (55, -11), (90, -8)):
        J['noise']['spike'][i] = round(50 + v, 2)
    n = 260
    t = np.arange(n) / 100
    tr = np.where(t < 1.0, 60.0, np.where(t < 1.8, 60 - (t - 1) * 50, 20.0))
    m = tr + r.normal(size=n) * 1.5
    for i in (40, 85, 130, 205, 231):
        m[i] -= r.uniform(12, 22)
    mean = [np.mean(m[max(0, i - 8) : i + 1]) for i in range(n)]
    med = [np.median(m[max(0, i - 8) : i + 1]) for i in range(n)]
    m41 = [np.mean(m[max(0, i - 40) : i + 1]) for i in range(n)]
    J['filt'] = dict(
        t=t.round(3).tolist(),
        true=tr.round(2).tolist(),
        raw=m.round(2).tolist(),
        mean=np.round(mean, 2).tolist(),
        med=np.round(med, 2).tolist(),
        m41=np.round(m41, 2).tolist(),
    )
    k = (t > 1.2) & (t < 1.79)
    print(
        'lag in ms mean9',
        np.mean((np.array(mean) - tr)[k]) / 50 * 1000,
        'med9',
        np.mean((np.array(med) - tr)[k]) / 50 * 1000,
        'm41',
        np.mean((np.array(m41) - tr)[(t > 1.45) & (t < 1.79)]) / 50 * 1000,
        'expected',
        40,
        200,
    )
    t = np.linspace(0, 1, 241)
    v = 2.5 + 2.1 * np.sin(2 * pi * t)
    q = np.floor(v / 5 * 8) * 5 / 8 + 5 / 16
    J['adc'] = dict(t=t.round(4).tolist(), v=v.round(3).tolist(), q=q.round(3).tolist())
    print('3bit step', 5 / 8)
    N = np.arange(1, 51)
    J['avg'] = dict(n=N.tolist(), s=(15 / np.sqrt(N)).round(2).tolist())
    print('avg 1,4,9,25', [15 / math.sqrt(k) for k in (1, 4, 9, 25)])
json.dump(J, open(JP, 'w'), default=float)
