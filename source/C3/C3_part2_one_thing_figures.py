"""Pictures and animations for the slides about following one thing (C3.10, C3.G21). Own simulation.

    .venv/bin/python C3/C3_part2_one_thing_figures.py [part ...]     parts: opener steps slide lost views time peak
    (needs C3_part2_one_thing_films.py first. It renders some films again, with more pixels, and runs the tracker on the small ones)"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

do_parts, sys.argv = sys.argv[1:], [sys.argv[0], 'none']
from canvas2d import *
import C3_part2_one_thing_films as M
import C3_part2_one_thing_trackers as T

do = do_(do_parts)
CACHE = '/tmp/robotics/C3/films/large_'
_film = []


def film(kind, number):
    """the film with 960 x 720 pixels, and what the tracker says about it"""
    fn = f'{CACHE}{kind}_{number}.npz'
    if not os.path.exists(fn):
        if not _film:
            _film.append(M.Film(960, 720, 2))
        r = np.random.default_rng([M.KINDS.index(kind), number])
        a, b = M.path(kind, r)
        cam, light = M.camera(r)
        f, o = _film[0], []
        for i in range(M.N):
            f.put(a[i], b[i], kind == 'behind')
            f.q.pose(cam[i, 0], cam[i, 1], cam[i, 2], M.CAM)
            f.light(light[i])
            o.append(f.picture())
        np.savez(fn, im=np.array(o))
    return np.load(fn)['im']


def run(kind, number, how='sure'):
    """every step of the tracker on the small film"""
    p = f'{M.OUT}{kind}_{number}.npz'
    if not os.path.exists(p):
        M.store(p, M.make(M.Film(), kind, number))
    q = T.read(kind, number)
    t = T.Own(q['im'][0], q['box'][0], how)
    d = T.detector(q, kind, number) if how == 'detector' else {}
    o = [dict(box=q['box'][0], ok=True, score=1.0, where=(q['box'][0][:2] + q['box'][0][2:]) / 2, half=8, wh=t.wh.copy(), album=1, asked=False)]
    for i in range(1, T.N):
        b, ok, sc = t(q['im'][i], d.get(i))
        o.append(dict(box=b.copy(), ok=ok, score=float(sc), where=t.where.copy(), half=t.half, wh=t.wh.copy(), album=len(t.album), asked=i in d, small=[a.copy() for a in t.album]))
    o[0]['small'] = o[1]['small'][:1]
    return q, o


def draw_track(c, o, k, dx, dy, w=5):
    """search window (violet) and box (orange) on the film; k = pixels of the canvas per pixel of the small film"""
    b, h = o['box'], o['half']
    p = lambda x, y: ((x - dx) * k, (y - dy) * k)
    x0, y0 = p(o['where'][0] - o['wh'][0] / 2 - h, o['where'][1] - o['wh'][1] / 2 - h)
    x1, y1 = p(o['where'][0] + o['wh'][0] / 2 + h, o['where'][1] + o['wh'][1] / 2 + h)
    c.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], THINK, 4, dash=[14, 10], close=True)
    if o['ok']:
        (x0, y0), (x1, y1) = p(*b[:2]), p(*b[2:])
        c.rrect(x0, y0, x1 - x0, y1 - y0, 5, stroke=ACT, lw=w)


def score_plot(c, O, i, x, y, w, h, t_max=8.0):
    """the score up to picture i"""
    X = lambda j: x + w * j / (T.FPS * t_max)
    Y = lambda v: y + h * (1 - max(0, v))
    c.rrect(x - 8, y - 14, w + 16, h + 24, 8, fill=LT)
    for v in (0, 0.5, 1):
        c.line([(x, Y(v)), (x + w, Y(v))], LINE, 2)
        c.text(x - 16, Y(v) + 9, f'{v:g}', 27, GRY, al='r')
    c.line([(x, Y(T.LOST)), (x + w, Y(T.LOST))], THINK, 3, dash=[10, 8])
    j = 0
    while j < i:
        e = j
        while e < i and O[e + 1]['ok'] == O[j + 1]['ok']:
            e += 1
        c.line([(X(m), Y(O[m]['score'])) for m in range(j, e + 1)], ACT if O[j + 1]['ok'] else GRY, 5)
        j = e
    c.circ(X(i), Y(O[i]['score']), 9, fill=ACT if O[i]['ok'] else GRY)


def scene(kind, number, how='sure', y0=108, step=2):
    """film above, small pictures and score below"""
    L, (q, O) = film(kind, number), run(kind, number, how)
    W_, Hf = 960, 420
    fr = []
    for i in range(0, T.N, step):
        c = Cv(W_, Hf + 210, WHITE)
        a = c.arr()
        a[:Hf] = L[i][y0 * 2 : y0 * 2 + Hf]
        for j, s in enumerate(O[i]['small'][:3] if len(O[i]['small']) <= 3 else [O[i]['small'][0]] + O[i]['small'][-2:]):
            s = cv2.resize(s[..., ::-1], (92, 92), interpolation=cv2.INTER_CUBIC)
            a[Hf + 72 : Hf + 164, 12 + j * 104 : 104 + j * 104] = s
        c = from_arr(a)
        c.c.save()
        c.c.rectangle(0, 0, W_, Hf)
        c.c.clip()
        draw_track(c, O[i], 2, 0, y0)
        c.c.restore()
        c.text(12, Hf + 48, 'Small picture' + ('s' if how == 'sure' else ''), 30, INK, True)
        c.rrect(12, Hf + 72, 92, 92, 4, stroke=SENSE, lw=5)
        c.text(12, Hf + 196, dict(keep='the first one stays', renew='renewed in every picture').get(how, 'the first one stays, others are added'), 26, SENSE)
        c.text(390, Hf + 48, 'Score', 30, INK, True)
        state = 'found' if O[i]['ok'] else 'LOST'
        c.text(W_ - 14, Hf + 48, state, 34, ACT if O[i]['ok'] else THINK, True, 'r')
        score_plot(c, O, i, 420, Hf + 74, 520, 112)
        fr.append(c.arr())
    return fr, O


# FIGURE C3_part2_topic10_opener.gif
#        C3, part 2: "Where did it go?" | C3.10 Following one thing
#        only this one: python3 C3/C3_part2_one_thing_figures.py opener
if do('opener'):
    L, (q, O) = film('behind', 20), run('behind', 20, 'keep')
    fr, dx = [], None
    for i in range(0, T.N, 2):
        m = O[i]['where'][0]
        dx = np.clip(m - 174, 0, 132) if dx is None else np.clip(dx + np.clip(m - 174 - dx, -6, 6), 0, 132)
        x = int(dx) * 2
        c = from_arr(L[i][:, x : x + 696].copy())
        draw_track(c, O[i], 2, x / 2, 0)
        c.rrect(16, 652, 210, 54, 10, fill=WHITE, a=0.92)
        c.text(121, 690, 'found' if O[i]['ok'] else 'LOST', 36, ACT if O[i]['ok'] else THINK, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'C3_part2_topic10_opener.gif', 10, 96, 'none', hold_last=0, hold_first=6)

# FIGURE C3_part2_topic10_steps.gif
#        C3, part 2: "The simplest tracker: four steps" | C3.10 Following one thing
#        only this one: python3 C3/C3_part2_one_thing_figures.py steps
if do('steps'):
    L, q = film('behind', 4), T.read('behind', 4)
    small = T.cut(q['im'][0], q['box'][0])
    h0, w0 = small.shape[:2]
    names = ['1  Cut out', '2  Predict', '3  Compare', '4  Move the box']
    W_, Hs, k, Z = 1120, 640, 4, 160  # the crop shows Z x Z pixels of the small film, 4 times as large
    pic = lambda i, x, y: L[i][int(y) * 2 : int(y) * 2 + 2 * Z, int(x) * 2 : int(x) * 2 + 2 * Z]
    place, speed, fr = np.array([round(q['box'][0][0]), round(q['box'][0][1])], float), np.array([-9.0, 0]), []

    def frame(i, step, corner, window=None, box=None, heat=None, best=None):
        c = Cv(W_, Hs, WHITE)
        a = c.arr()
        a[:Hs, :Hs] = cv2.resize(pic(i, *corner), (Hs, Hs), interpolation=cv2.INTER_LINEAR)
        if heat is not None:  # the score of every place, drawn at the middle of the small picture
            x, y = ((window[:2] + np.array([w0, h0]) / 2 - corner) * k).astype(int)
            m = cv2.resize(np.clip(heat, 0, 1).astype(np.float32), None, fx=k, fy=k, interpolation=cv2.INTER_LINEAR)[..., None]
            p = a[y : y + m.shape[0], x : x + m.shape[1]]
            m = m[: p.shape[0], : p.shape[1]]
            p[:] = (p * 0.25 + 0.75 * (np.array([255, 255, 255]) * (1 - m) + np.array([228, 87, 46]) * m)).astype(np.uint8)
        a[404:572, 700:868] = cv2.resize(small[..., ::-1], (168, 168), interpolation=cv2.INTER_CUBIC)
        c = from_arr(a)
        if window is not None:
            (x0, y0), (x1, y1) = (window[:2] - corner) * k, (window[2:] - corner) * k
            c.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], THINK, 5, dash=[16, 12], close=True)
        if box is not None:
            (x, y) = (box - corner) * k
            c.rrect(x, y, w0 * k, h0 * k, 6, stroke=ACT, lw=7)
        for j, n in enumerate(names):
            on = j == step
            c.rrect(690, 30 + j * 80, 400, 66, 12, fill=(SENSE, THINK, INK, ACT)[j] if on else LT)
            c.text(712, 76 + j * 80, n, 38, WHITE if on else GRY, on)
        c.rrect(700, 404, 168, 168, 6, stroke=SENSE, lw=6)
        c.text(700, 612, 'the small picture', 29, SENSE)
        if best is not None:
            c.text(900, 470, 'best score', 30, GRY)
            c.text(900, 530, f'{best:.2f}', 58, ACT, True)
        return c.arr()

    corner = np.clip(place + [w0 / 2 - Z / 2, h0 / 2 - Z / 2], 0, [T.W - Z, T.H - Z]).round()
    fr += [frame(0, 0, corner, box=place)] * 5
    for i in (10, 20, 30):
        guess = (place + speed).round()
        win = np.array([*(guess - 16), *(guess + [w0 + 16, h0 + 16])])
        corner = np.clip(guess + [w0 / 2 - Z / 2, h0 / 2 - Z / 2], 0, [T.W - Z, T.H - Z]).round()
        part = q['im'][i][int(win[1]) : int(win[3]), int(win[0]) : int(win[2])]
        m = cv2.matchTemplate(part, small, cv2.TM_CCOEFF_NORMED)
        _, best, _, (u, v) = cv2.minMaxLoc(m)
        new = win[:2] + [u, v]
        fr += [frame(i, 1, corner, window=win)] * 4 + [frame(i, 2, corner, window=win, heat=m)] * 4 + [frame(i, 3, corner, window=win, box=new, best=best)] * 5
        speed, place = new - place, new
        print(i, 'best', round(best, 2), 'truth', np.round(q['box'][i][:2]), 'found', new)
    cv2.imwrite('/tmp/robotics/C3/films/steps.png', np.vstack([np.hstack([fr[0], fr[6]]), np.hstack([fr[10], fr[14]])])[..., ::-1])
    write_gif(fr[13:14] + fr, GIF + 'C3_part2_topic10_steps.gif', 5, 160, 'bayer:bayer_scale=4')

# FIGURE C3_part2_topic10_slide.gif
#        C3, part 2: "Renewed every time: the box slides away" | C3.10 Following one thing
#        only this one: python3 C3/C3_part2_one_thing_figures.py slide
if do('slide'):
    fr, O = scene('turns', 4, 'renew')
    print([(round(o['score'], 2), o['ok']) for o in O[::10]])
    cv2.imwrite('/tmp/robotics/C3/films/slide.png', np.vstack([fr[k] for k in (0, 30, 60, 79)])[..., ::-1])
    write_gif(fr, GIF + 'C3_part2_topic10_slide.gif', 10, 128, 'bayer:bayer_scale=4', hold_last=8, hold_first=4)

# FIGURE C3_part2_topic10_lost.gif
#        C3, part 2: "Lost, and knowing it" | C3.10 Following one thing
#        only this one: python3 C3/C3_part2_one_thing_figures.py lost
if do('lost'):
    fr, O = scene('behind', 4, 'keep')
    print([(round(o['score'], 2), o['ok'], round(o['half'])) for o in O[::10]])
    cv2.imwrite('/tmp/robotics/C3/films/lost.png', np.vstack([fr[k] for k in (0, 32, 45, 58, 79)])[..., ::-1])
    k = 45  # the still picture shows the moment when it is lost
    write_gif(fr[k:] + fr[:k], GIF + 'C3_part2_topic10_lost.gif', 10, 128, 'bayer:bayer_scale=4', hold_first=4)

# FIGURE C3_part2_topic10_views.png
#        C3, part 2: "Guess first: keep the first picture, or renew it?" | C3.10 Following one thing
#        only this one: python3 C3/C3_part2_one_thing_figures.py views
if do('views'):
    c = Cv(1240, 830, WHITE)
    a = c.arr()
    for j, (kind, n, when) in enumerate((('turns', 4, (0, 50, 100, 155)), ('behind', 4, (0, 72, 90, 155)), ('double', 5, (0, 66, 82, 155)))):
        L, q = film(kind, n), T.read(kind, n)
        for i, t in enumerate(when):
            b = q['box'][t]
            m = (b[:2] + b[2:]) / 2
            x, y = np.clip((m * 2 - [150, 118]).astype(int), 0, [960 - 300, 720 - 236])
            a[46 + j * 280 : 46 + j * 280 + 224, i * 314 : i * 314 + 298] = cv2.resize(L[t][y : y + 225, x : x + 300], (298, 224))
    c = from_arr(a)
    for j, t in enumerate(('It turns', 'It goes behind two boxes', 'A double comes near')):
        c.text(0, 34 + j * 280, t, 32, INK, True)
    cv2.imwrite(AS + 'C3_part2_topic10_views.png', c.arr()[..., ::-1])

# FIGURE C3_part2_topic10_time.png
#        C3, part 2: "Detector and tracker together" | C3.10 Following one thing
#        only this one: python3 C3/C3_part2_one_thing_figures.py time
if do('time'):
    W_, H_ = 1240, 430
    c = Cv(W_, H_, WHITE)
    X = lambda t: 190 + t * 330
    c.text(0, 130, 'Detector', 34, SENSE, True)
    c.text(0, 300, 'Tracker', 34, ACT, True)
    for y in (118, 288):
        c.line([(X(0), y), (X(3.1), y)], LINE, 3)
    for i in range(0, 63):
        c.circ(X(i / 20), 288, 6, fill=ACT)
    for t in (0.5, 1.5, 2.5):
        c.circ(X(t), 118, 15, fill=SENSE)
        c.rrect(X(t), 106, X(0.2) - X(0), 24, 6, fill=SENSE, a=0.35)
        c.arrow(X(t + 0.2), 134, X(t + 0.2), 268, SENSE, 5, 18)
    c.text(X(0.5), 84, 'looks at the picture', 29, INK, al='c')
    c.text(X(0.7) + 14, 205, 'answers 0.2 s later', 29, SENSE)
    c.text(X(0.0), 340, '20 pictures per second', 29, INK)
    # the way since the picture
    c.line([(X(1.5), 330), (X(1.7), 330)], THINK, 7)
    c.text(X(1.6), 372, 'the way since then: the tracker knows it', 29, THINK, al='c')
    c.arrow(X(0), 408, X(3.1), 408, GRY, 3, 14)
    c.text(X(3.1), 396, 'time', 27, GRY, al='r')
    cv2.imwrite(AS + 'C3_part2_topic10_time.png', c.arr()[..., ::-1])

# FIGURE C3_part2_G21_peak.png
#        C3, part 2: "The score as a formula" | C3.G21 Following one thing: comparing, filters, scores
#        only this one: python3 C3/C3_part2_one_thing_figures.py peak
if do('peak'):
    q = T.read('behind', 4)
    small = T.cut(q['im'][0], q['box'][0])
    h0, w0 = small.shape[:2]
    c = Cv(1240, 520, WHITE)
    a = c.arr()
    txt = []
    for j, i in enumerate((40, 95)):
        m = ((q['box'][i][:2] + q['box'][i][2:]) / 2).round().astype(int)
        x0, y0 = m[0] - 70 - w0 // 2, m[1] - 70 - h0 // 2
        part = q['im'][i][y0 : y0 + 140 + h0, x0 : x0 + 140 + w0]
        r = cv2.matchTemplate(part, small, cv2.TM_CCOEFF_NORMED)
        _, best, _, (u, v) = cv2.minMaxLoc(r)
        far = np.ones(r.shape, bool)
        far[max(0, v - 5) : v + 6, max(0, u - 5) : u + 6] = False
        psr = (best - r[far].mean()) / r[far].std()
        txt.append((best, psr, float(q['seen'][i])))
        x = 0 if j == 0 else 640
        a[90:380, x : x + 290] = cv2.resize(part[..., ::-1], (290, 290), interpolation=cv2.INTER_AREA)
        z = np.clip(r, 0, 1)[..., None]
        z = (np.array([255, 255, 255]) * (1 - z) + np.array([228, 87, 46]) * z).astype(np.uint8)
        a[90:380, x + 306 : x + 596] = cv2.resize(z, (290, 290), interpolation=cv2.INTER_NEAREST)
    c = from_arr(a)
    for j, (b, p, s) in enumerate(txt):
        x = 0 if j == 0 else 640
        c.text(x, 34, 'Trolley visible' if j == 0 else 'Trolley hidden', 34, INK, True)
        c.text(x, 76, 'search window', 28, GRY)
        c.text(x + 306, 76, 'score of every place', 28, GRY)
        c.rrect(x + 306, 90, 290, 290, 4, stroke=LINE, lw=2)
        c.text(x, 430, f'best score {b:.2f}', 34, ACT, True)
        c.text(x, 476, f'peak against the rest (PSR): {p:.1f}', 32, INK)
    print(txt)
    cv2.imwrite(AS + 'C3_part2_G21_peak.png', c.arr()[..., ::-1])
