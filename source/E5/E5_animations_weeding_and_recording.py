import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
from E5_animations_cutting_payback_surgery import *
import E5_exercise_without_webots as F, controller as K

B_ = ROOT + '/webots_exercises/E5_which_weed/worlds/'


def top(world, s, dead=(), x0=-0.1, x1=10.4, hy=0.64):
    """view from straight above, s pixels per metre"""
    P = K.load(B_ + world + '.wbt')
    w, h = int((x1 - x0) * s), int(2 * hy * s)
    im = np.full((h, w, 3), (58, 79, 107), np.uint8)
    n = np.random.default_rng(1)
    g = cv2.resize(n.normal(0, 5 if s > 250 and s != 310 else 0, (h // 3 + 1, w // 3 + 1)).astype(np.float32), (w, h))
    im = np.clip(im + g[..., None], 0, 255).astype(np.uint8)
    for nm, x, y, r, X, Fc, sh, c in sorted(P, key=lambda p: p[0]):
        if nm in dead:
            c = np.array([0.90, 0.20, 0.12]) if nm[0] == 'L' else np.array([0.42, 0.24, 0.11])
        U = np.column_stack([(X[:, 0] - x0) * s, (hy - X[:, 1]) * s])
        for i in np.argsort(X[Fc][:, :, 2].mean(1)):
            cv2.fillConvexPoly(im, np.int32(np.round(U[Fc[i]] * 16)), tuple(float(k) for k in (c * sh[i] * 268).clip(0, 255)[::-1]), cv2.LINE_AA, 4)
    return im[..., ::-1].copy()


RES = json.load(open(ROOT + '/E5/E5_exercise_results.json'))  # measured in Webots, made by E5_measure_exercise.py


def run(name):
    """hit plants and wet strips of one measured run"""
    return set(RES[name]['dead']), [tuple(q) for q in RES[name]['spots']]


# FIGURE E5_topic1_see.gif
#        E5, "What the robot sees" | topic E5.1
#        only this one: python3 E5/E5_animations_weeding_and_recording.py see
if do('see'):
    s = 310
    D, Sp = run('2 CUT 0.87')
    a = top('bed', s)
    b = top('bed', s, D)
    h = a.shape[0]
    w = 760
    t, bd = F.run(LEAD=0.15, CUT=0.87)
    fr = []
    N = 34
    print(h)
    for x0, x1, y0, y1 in Sp:
        X0, X1, Y0, Y1 = [int(v) for v in ((x0 + 0.1) * s, (x1 + 0.1) * s, (0.64 - y1) * s, (0.64 - y0) * s)]
        b[Y0:Y1, X0:X1] = (b[Y0:Y1, X0:X1] * 0.45 + np.array([60, 120, 200]) * 0.55).astype(np.uint8)
    for k in range(N):
        ox = int(2.35 * s + k * 0.06 * s)
        c = from_arr(np.dstack([a[:, ox : ox + w]]))
        bar = 170
        im = c.arr()
        im[:, :bar] = b[:, ox : ox + bar]
        c = from_arr(im)
        cam = (420, 746)
        c.rrect(cam[0], 8, cam[1] - cam[0], h - 16, 14, stroke=(0.36, 0.88, 0.88), lw=5)
        c.rrect(bar - 9, 0, 18, h, 6, fill=INK)
        [c.circ(bar, (i + 0.5) * h / 12.8 + 8, 6, fill=(0.95, 0.45, 0.25)) for i in range(12)]
        for q in bd.plants:
            u, v = (q.x + 0.1) * s - ox, (0.64 - q.y) * s
            r = q.size / 200 * s * 1.35 + 8
            if bar - 10 < u < cam[1] - r - 6 and u - r > bar:
                wd = q.p > 0.87
                col = (1, 0.45, 0.25) if wd else (0.40, 0.92, 0.92)
                al = 1 if u > cam[0] else 0.55
                c.rrect(u - r, v - r, 2 * r, 2 * r, 5, stroke=col, lw=4, a=al)
                if u > cam[0] + 10:
                    c.rrect(u - r, v - r - 27, 62, 25, 5, fill=DK, a=0.75)
                    c.text(u - r + 6, v - r - 7, '%.2f' % q.p, 24, col, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E5_topic1_see.gif', 6, 96, 'none', 7)

# FIGURE E5_simulation_strips.gif
#        E5, "Four runs, one bed" | exercise
#        only this one: python3 E5/E5_animations_weeding_and_recording.py strips
if do('strips'):
    Q = [run(n) for n in ('0', '1 LEAD 0.15', '2 CUT 0.87', '5 ROWS')]
    D, Sp = [q[0] for q in Q], [q[1] for q in Q]
    w = 1192
    s = w / 10.5
    alive = top('bed', s)
    h = alive.shape[0]
    truth = json.load(open((ROOT + '/webots_exercises/E5_which_weed/controllers/weeder/bed.json')))
    im = [top('bed', s, set(d)) for d in D]
    ttl = ['As delivered', 'Valve opens 0.15 s earlier', 'Sprays only above 0.87', 'Also knows the planting plan']
    cl = [ACT, (0.70, 0.45, 0.05), THINK, SENSE]
    fr = []
    N = 64
    RH = 184
    print(h)
    for j, sp in enumerate(Sp):
        for x0, x1, y0, y1 in sp:
            X0, X1, Y0, Y1 = [int(round(v)) for v in ((x0 + 0.1) * s, (x1 + 0.1) * s, (0.64 - y1) * s, (0.64 - y0) * s)]
            im[j][Y0:Y1, X0:X1] = (im[j][Y0:Y1, X0:X1] * 0.5 + np.array([60, 120, 200]) * 0.5).astype(np.uint8)
    for k in range(N):
        x = -0.1 + 10.5 * k / (N - 1)
        X = int((x + 0.1) * s)
        c = base(1240, 752)
        f = c.arr()
        for j in range(4):
            y = 8 + j * RH + 36
            H_ = h - 6
            f[y : y + H_, 24 : 24 + w] = alive[3 : 3 + H_]
            f[y : y + H_, 24 : 24 + X] = im[j][3 : 3 + H_, :X]
        c = from_arr(f)
        for j in range(4):
            y = 8 + j * RH
            d = set(D[j])
            m = sum(1 for t in truth if t['n'][0] == 'W' and t['x'] < x and t['n'] not in d)
            l = sum(1 for t in truth if t['n'][0] == 'L' and t['x'] < x and t['n'] in d)
            ml = sum((b - a) * (q - p) * 100 for a, b, p, q in Sp[j] if a < x)
            cs = 10 * m + 60 * l + 0.1 * ml + 24 * (k / (N - 1))
            c.text(24, y + 27, ttl[j], 29, cl[j], True)
            c.text(560, y + 27, f'{m} weed' + ('' if m == 1 else 's') + ' missed', 27, INK)
            c.text(810, y + 27, f'{l} lettuce' + ('' if l == 1 else 's') + ' hit', 27, INK)
            c.text(1216, y + 27, f'{round(cs):,} cents', 32, cl[j], True, 'r')
            c.rrect(24 + X - 5, y + 36, 10, h - 6, 4, fill=INK)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E5_simulation_strips.gif', 11, 128, 'none', 16)

# FIGURE E5_topic1_mature.png, E5_topic1_young_before.png, E5_topic1_young.png, E5_topic1_young_plan.png
#        E5, "Two weeks later" and "What the robot knows without looking" | topic E5.1
#        only these: python3 E5/E5_animations_weeding_and_recording.py young
if do('young'):
    s = 300
    for n, wd, dd in (('mature', 'bed', set()), ('young_before', 'young_bed', set()), ('young', 'young_bed', run('7 young')[0]), ('young_plan', 'young_bed', run('7 young ROWS')[0])):
        i = top(wd, s, dd, x0=3.0, x1=5.3)
        save(np.dstack([i, np.full(i.shape[:2], 255, np.uint8)]), AS + f'E5_topic1_{n}.png')
        print(n, i.shape, 'hit', sum(q[0] == 'L' for q in dd), 'lettuces', sum(q[0] == 'W' for q in dd), 'weeds')

# FIGURE E5_topic1_lead.gif
#        E5, "The weed arrives later" | topic E5.1
#        only this one: python3 E5/E5_animations_weeding_and_recording.py lead
if do('lead'):
    # view from the side: robot with camera and nozzle over a weed. Numbers of the exercise (tools.py): 0.9 m, 0.5 m/s, valve 0.15 s late, open 0.10 s, order 0.05 s before the middle
    W_, H_ = 1240, 700
    PX = 470  # pixels per metre
    v, BAR, VALVE, OPEN = 0.5, 0.90, 0.15, 0.10
    WX = 1.15  # place of the weed in metres
    fr = []
    N = 78
    tot = 2.55

    def lane(c, y0, title, lead, t, col):
        g = y0 + 292  # ground
        c.rrect(16, y0, W_ - 32, 336, 16, fill=LT)
        c.text(40, y0 + 42, title, 32, col, True)
        c.rrect(16, g, W_ - 32, 44, 10, fill=(0.80, 0.70, 0.60))
        X = lambda x: 40 + x * PX
        cam = 1.02 + v * t  # place of the camera
        bar = cam - BAR
        see = (WX - 1.02) / v  # time when the camera is above the weed
        order = see + BAR / v - lead - OPEN / 2
        on, off = order + VALVE, order + VALVE + OPEN
        c.rrect(X(bar) - 34, y0 + 96, (cam - bar) * PX + 80, 34, 10, fill=(0.043, 0.541, 0.561))
        c.rrect(X(cam) - 17, y0 + 130, 34, 30, 6, fill=INK)
        poly(c, [(X(cam), y0 + 160), (X(cam) - 78, g), (X(cam) + 78, g)], (0.27, 0.78, 0.80), 0.20)
        c.rrect(X(bar) - 9, y0 + 130, 18, 66, 5, fill=INK)
        wet = [v * (q - see) + WX - BAR for q in (on, min(t, off))]
        if t > on:
            c.rrect(X(wet[0]) - 9, g - 3, max(4, (wet[1] - wet[0]) * PX) + 18, 12, 5, fill=(0.24, 0.52, 0.90))
        if on < t < off:
            poly(c, [(X(bar) - 5, y0 + 196), (X(bar) + 5, y0 + 196), (X(bar) + 20, g), (X(bar) - 20, g)], (0.30, 0.58, 0.95), 0.85)
        hit = t > on and wet[0] - 0.02 < WX < wet[1] + 0.02 + 0.03
        wc = (0.55, 0.33, 0.20) if (t > off and wet[0] - 0.03 < WX < wet[1] + 0.03) else (0.94, 0.42, 0.18)
        for a in (-0.9, -0.45, 0, 0.45, 0.9):
            c.line([(X(WX), g), (X(WX) + 40 * s_(a), g - 40 * c_(a))], wc, 9)
        c.text(X(WX) - 62, g + 32, 'weed', 26, INK, al='r')
        st = 'camera sees the weed' if t < see + 0.35 else 'waits until the weed arrives' if t < order else 'order: open the valve' if t < on else 'valve is open' if t < off else ('hits the weed' if wc[0] < 0.6 else 'too late: 7.5 cm past the weed')
        c.text(1200, y0 + 42, st, 30, INK if t < off else col, t >= order, 'r')
        return on, off, wet

    for k in range(N):
        t = 0.05 + (tot - 0.05) * k / (N - 1)
        c = Cv(W_, H_)
        a = lane(c, 6, 'Order when the weed is under the nozzle', 0.0, t, ACT)
        b = lane(c, 356, 'Order 0.15 s earlier', 0.15, t, SENSE)
        fr.append(c.arr())
    print('lead: valve open from, to, wet strip', a, b)
    write_gif(fr, GIF + 'E5_topic1_lead.gif', 10, 96, 'none', 22)

# FIGURE E5_topic1_shots.png
#        E5, "An alarm that counts" | topic E5.1
#        only this one: python3 E5/E5_animations_weeding_and_recording.py shots
if do('shots'):
    MB = json.load(open(ROOT + '/E5/E5_many_beds.json'))
    A_, B2 = MB['new']['at_0.87']['shots'], MB['young']['at_0.87']['shots']
    W_, H_ = 1240, 660
    c = Cv(W_, H_)
    c.rrect(0, 0, W_, H_, 18, fill=LT)
    X = lambda n: 90 + (n - 20) / 110 * 1080
    from collections import Counter

    c.line([(X(70), 84), (X(70), 560)], THINK, 5, dash=[14, 12])
    c.text(X(70), 62, 'alarm above 70 shots', 32, THINK, True, 'c')
    for vals, y, col, t, tx in ((A_, 330, SENSE, ('30 beds like', 'the training beds'), 84), (B2, 560, ACT, ('30 beds with', 'young lettuce'), 24)):
        c.text(X(tx) if tx > 70 else X(24), y - 150, t[0], 32, col, True)
        c.text(X(tx) if tx > 70 else X(24), y - 112, t[1], 32, col, True)
        c.line([(X(20), y + 14), (X(130), y + 14)], LINE, 3)
        cnt = Counter()
        for n in sorted(vals):
            c.circ(X(n), y - 2 - cnt[n] * 21, 9.5, fill=col)
            cnt[n] += 1
    for n in range(20, 131, 10):
        c.text(X(n), 610, str(n), 27, GRY, al='c')
    c.text(X(130), 645, 'shots in one bed', 28, GRY, al='r')
    print('shots', min(A_), max(A_), min(B2), max(B2))
    save(np.dstack([c.arr(), np.full((H_, W_), 255, np.uint8)]), AS + 'E5_topic1_shots.png')

# FIGURE E5_slide50_simulation_rec.gif
#        E5, slide 50 "This week in simulation: which weed?" | Exercise and wrap-up
#        only this one: python3 E5/E5_animations_weeding_and_recording.py rec
if do('rec'):
    import glob

    f = sorted(glob.glob((ROOT + '/E5/rec1/*.jpg')))[13:]
    fr = [cv2.resize(cv2.imread(q)[:, :, ::-1], (1120, 547), interpolation=cv2.INTER_AREA) for q in f]
    write_gif(fr, GIF + 'E5_slide50_simulation_rec.gif', 7, 160, 'none', 6)
