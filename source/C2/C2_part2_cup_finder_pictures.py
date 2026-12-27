"""Pictures of the results of the cup finder.   .venv/bin/python C2/C2_part2_cup_finder_pictures.py found | photos | rooms
Before: C2_part2_synthetic_images_make.py and C2_part2_cup_finder_training_runs.py"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C2_part2_synthetic_images import *
from canvas2d import *
import json, pickle

do = do_(sys.argv[1:])
R_ = json.load(open(ROOT + '/C2/C2_part2_cup_finder_results.json'))['runs']
save_png = lambda c, n: (cv2.imwrite(AS + n, c.arr()[..., ::-1]), print(n))

# FIGURE C2_part2_topic5_found.jpg
#        C2, part 2, "Result: the varied pictures win" | topic C2.5 | four of the 800 stand-in photos of the test, both networks of start number 0
if do('found'):
    import C2_part2_cup_finder_network as net

    N = pickle.load(open('/tmp/robotics/C2/cup_networks.pkl', 'rb'))
    big, small = Scene(296, 296, 3), Scene(64, 64, 2)
    look, cam = np.array([0.02, 0.005, 0.0]), np.array([0.045, -1.15, 0.985])
    v = look - cam
    D = np.linalg.norm(v)
    C = Cam(look, D, math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(v[2] / D)), 39.5, 296, 296)
    a = np.full((640, 1240, 3), 255, np.uint8)
    P = []
    for i, seed in enumerate((905, 907, 902, 901)):
        im, p = big.sample(np.random.default_rng(seed), 'real')
        s, p2 = small.sample(np.random.default_rng(seed), 'real')
        assert np.allclose(p, p2)
        q = [np.asarray(net.pred(N[k], s[None]))[0] / 4 for k in ('clean', 'random')]
        P.append((p, *q))
        for j in (0, 1):
            y, x = 38 + 318 * j, 4 + 312 * i
            a[y : y + 280, x : x + 296] = im[8:288]
    c = from_arr(a)
    for j, (t, col) in enumerate((('trained with clean pictures', ACT), ('trained with varied pictures', SENSE))):
        y0 = 38 + 318 * j
        c.text(4, y0 - 9, t, 29, col, True)
        for i, w in enumerate(P):
            e = np.hypot(*(w[1 + j] - w[0])) * 100
            pt = lambda z: (lambda u: (4 + 312 * i + u[0], y0 + u[1] - 8))(C([z[0], z[1], 0.045]))
            t_, f_ = pt(w[0]), pt(w[1 + j])
            c.circ(*t_, 26, stroke=WHITE, w=4)
            [c.line([(f_[0] - 14, f_[1] + k * 14), (f_[0] + 14, f_[1] - k * 14)], WHITE, 9) for k in (-1, 1)]
            [c.line([(f_[0] - 13, f_[1] + k * 13), (f_[0] + 13, f_[1] - k * 13)], col, 6) for k in (-1, 1)]
            c.rrect(4 + 312 * i + 6, y0 + 236, 104, 38, 8, fill=WHITE, a=0.92)
            c.text(4 + 312 * i + 58, y0 + 264, f'{e:.0f} cm', 28, col, True, 'c')
            print(t, 'picture', i, 'error', round(e, 1), 'cm')
    c.circ(960, 18, 13, stroke=INK, w=4)
    c.text(982, 28, 'cup', 27, INK)
    c.text(1236, 28, 'cross: answer', 27, INK, False, 'r')
    cv2.imwrite(AS + 'C2_part2_topic5_found.jpg', c.arr()[..., ::-1], [1, 93])


def chart(c, box, test, title, legend=True):
    """median error over the number of photos, one dot for each of the five runs, logarithmic"""
    x0, y0, w_, h_ = box
    X = {0: x0 + 0.08 * w_, 20: x0 + 0.36 * w_, 100: x0 + 0.65 * w_, 400: x0 + 0.93 * w_}
    Y = lambda v: y0 + h_ - (math.log10(v) - math.log10(0.5)) / (math.log10(50) - math.log10(0.5)) * h_
    c.text(x0 - 60, y0 - 50, title, 33, INK, True)
    for v in (0.5, 1, 2, 5, 10, 20, 50):
        c.line([(x0, Y(v)), (x0 + w_, Y(v))], LINE, 2)
        c.text(x0 - 12, Y(v) + 9, f'{v:g}', 26, GRY, False, 'r')
    [c.text(x, y0 + h_ + 38, str(n), 28, INK, False, 'c') for n, x in X.items()]
    c.text(x0 + w_, y0 + h_ + 76, 'photos used for training', 27, GRY, False, 'r')
    for names, col, dx in ((((20, 'photos 20'), (100, 'photos 100'), (400, 'photos 400')), ACT, -9), (((0, 'random'), (20, 'random and photos 20'), (100, 'random and photos 100'), (400, 'random and photos 400')), SENSE, 9)):
        pts = []
        for n, k in names:
            v = [q[test][0] for q in R_[k]]
            pts.append((X[n] + dx, Y(np.median(v))))
            [c.circ(X[n] + dx, Y(z), 8, fill=col, a=0.55) for z in v]
        c.line(pts, col, 6)


# FIGURE C2_part2_topic5_photos.png
#        C2, part 2, "A few photos help a lot" | topic C2.5
if do('photos'):
    c = Cv(1240, 640)
    c.rrect(1, 1, 1238, 638, 18, fill=LT)
    chart(c, (90, 110, 1110, 420), 'real', 'Typical error in cm, on 800 new photos of the same room')
    c.text(860, 150, 'photos alone', 32, ACT, True)
    c.text(140, 520, '6,000 invented pictures and photos', 32, SENSE, True)
    save_png(c, 'C2_part2_topic5_photos.png')

# FIGURE C2_part2_topic5_rooms.png
#        C2, part 2, "Now the robot moves to another room" | topic C2.5
if do('rooms'):
    c = Cv(1240, 640)
    for x, t, n in ((0, 'real', 'The same room: error in cm'), (630, 'room2', 'Another room: error in cm')):
        c.rrect(x + 1, 1, 608, 638, 18, fill=LT)
        chart(c, (x + 84, 100, 500, 430), t, n)
    c.text(410, 235, 'photos alone', 30, ACT, True)
    c.text(100, 520, 'invented and photos', 30, SENSE, True)
    save_png(c, 'C2_part2_topic5_rooms.png')
