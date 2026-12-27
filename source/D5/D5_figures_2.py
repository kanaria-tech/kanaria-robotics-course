"""Still drawings of D5, part 2: D5.3 to D5.6.

    .venv/bin/python D5/D5_figures_2.py              all
    .venv/bin/python D5/D5_figures_2.py forty loop   only these"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D5_draw import *  # noqa: E402,F403

A_ = sys.argv[1:]
do = lambda n: not A_ or n in A_
WET = (0.62, 0.70, 0.76)

# FIGURE D5_topic3_opener.png
if do('opener3'):
    W, H = 940, 975
    c = card(W, H)
    c.text(50, 66, '400 cups of four weeks', 38, INK, True)
    d = random.Random(4)
    blue = set(d.sample(range(400), 20))
    for i in range(400):
        x, y = 60 + (i % 25) * 34, 100 + (i // 25) * 32
        small_cup(c, x, y, 24, BLUE_ if i in blue else RED_, .95)
    c.arrow(W / 2, 628, W / 2, 700, THINK, 8, 28)
    c.rrect(60, 716, W - 120, 150, 14, fill=WHITE, stroke=THINK, lw=4)
    for i in range(40):
        x, y = 100 + (i % 20) * 39, 762 + (i // 20) * 56
        c.rrect(x - 13, y - 14, 26, 28, 5, stroke=LINE, lw=3)
    c.text(W / 2, 925, 'Somebody has time for 40. Which ones?', 40, THINK, True, 'c')
    save(c, 'topic3_opener')

# FIGURE D5_topic3_forty.png     slide "Random cups teach little about what is rare"
if do('forty'):
    W, H = 1240, 700
    c = card(W, H)
    R = NUM['choice']
    c.text(400, 48, 'the forty cups', 31, INK, True, 'c')
    c.text(980, 48, 'blue cups grasped after it', 31, INK, True, 'c')
    for i, (k, t, sub) in enumerate((('any', 'any forty', 'by chance'), ('missed first', 'missed ones', 'first'), ('only grasped', 'only grasped', 'ones'))):
        y = 76 + i * 204
        c.rrect(20, y, W - 40, 190, 12, fill=WHITE)
        c.text(44, y + 84, t, 33, INK, True)
        c.text(44, y + 122, sub, 30, GRY)
        n = R[k]['blue_in_40'][0]
        for q in range(40):
            small_cup(c, 268 + (q % 10) * 34, y + 40 + (q // 10) * 38, 27, BLUE_ if q < n else RED_)
        A0, L = 680, 420
        v = R[k]['blue']
        c.rrect(A0, y + 62, L, 54, 6, fill=LT)
        c.rrect(A0, y + 62, max(4, L * v[0] / 100), 54, 6, fill=GRN if v[0] > 50 else ACT)
        c.line([(A0 + L * v[1] / 100, y + 89), (A0 + L * v[2] / 100, y + 89)], INK, 3)
        c.text(A0 + L + 14, y + 104, f'{v[0]:.0f}', 44, INK, True)
        c.text(A0, y + 158, f'{n:.0f} of the 40 are blue', 29, BLUE_, True)
    save(c, 'topic3_forty')

# FIGURE D5_topic3_free.png      slide "Only success gives its answer for free"
if do('free'):
    W, H = 1240, 560
    c = card(W, H)
    mm = 1.7
    for i, (t, col, at, place) in enumerate((('grasped', GRN, 171, 170), ('missed', ACT, 92, 200))):
        x = 30 + i * 605
        c.rrect(x - 8, 20, 590, 520, 14, fill=WHITE)
        c.text(x + 16, 72, t, 38, col, True)
        scene(c, x + 16, 330, mm, place, 'blue' if i else 'red', at, seed=6)
        if i == 0:
            c.text(x + 16, 440, 'The hand is around the cup.', 31, INK)
            c.text(x + 16, 482, 'The fingers feel the place: 170 mm.', 31, GRN, True)      # the hand came down at 171 mm, the label is the place of the cup
        else:
            c.text(x + 16, 440, 'The hand has closed on air.', 31, INK)
            c.text(x + 16, 482, 'Where the cup stood, it does not know.', 31, ACT, True)
    save(c, 'topic3_free')

# FIGURE D5_topic3_loop.png      slide "Who gives the answer?"
if do('loop'):
    W, H = 1240, 650
    c = card(W, H)
    L = NUM['loop']
    A = Axes(c, 90, 80, 760, 450, 0, 20, 0, 100)
    A.frame([0, 5, 10, 15, 20], [0, 25, 50, 75, 100], 'weeks with less and less light', 'grasped, of 100 cups')
    for k, t, col, dash, dy in (('a person', 'a person measures', GRN, None, 0), ('only grasped', 'only what it has grasped', SENSE, None, 0), ('own answer', 'its own answers', ACT, None, -14), ('nobody', 'it learns nothing', GRY, [12, 9], 22)):
        v = L[k]['curve']
        A.line(range(21), v, col, 6, 1, dash)
        X, Y = A(20, v[-1])
        c.text(X + 16, Y + 10 + dy, f'{L[k]["end"][0]:.0f}  ' + t, 29, col, True)
    print({k: L[k]['end'] for k in ('a person', 'only grasped', 'own answer', 'nobody')})
    save(c, 'topic3_loop')

# FIGURE D5_topic3_takeover.png  slide "When a person takes over, three moments are worth different things"
if do('takeover'):
    W, H = 1240, 560
    c = card(W, H)
    c.text(40, 54, 'one drive of the robot arm, from left to right', 31, GRY)
    seg = [(40, 430, 'the robot works', 'normal: keep some', SENSE), (430, 640, 'just before', 'here it failed:', ACT), (640, 890, 'the person drives', 'the best teacher:', GRN), (890, 1200, 'the robot works', 'normal: keep some', SENSE)]
    sub = ['', 'do not copy', 'count it more', '']
    for (a, b, t, q, col), r in zip(seg, sub):
        c.rrect(a + 3, 190, b - a - 6, 84, 8, fill=col)
        c.text((a + b) / 2, 244, t, 31, WHITE, True, 'c')
        c.text((a + b) / 2, 326, q, 29, INK, al='c')
        c.text((a + b) / 2, 362, r, 29, INK, True, 'c')
    x = np.linspace(40, 1200, 300)
    c.arrow(640, 100, 640, 182, INK, 5, 20)
    c.text(640, 90, 'the person takes over', 31, INK, True, 'c')
    c.arrow(890, 100, 890, 182, INK, 5, 20)
    c.text(905, 128, 'and gives back', 31, INK, True)
    c.rrect(40, 416, W - 80, 116, 12, fill=WHITE)
    c.text(66, 464, 'The moment of the take-over is a label, too:', 32, INK, True)
    c.text(66, 508, 'a person who watched did not trust the robot any more.', 32, INK)
    save(c, 'topic3_takeover')

# FIGURE D5_topic3_entry.png     slide "What belongs into the notebook"
if do('entry'):
    W, H = 1240, 640
    c = card(W, H)
    c.rrect(24, 20, W - 48, H - 40, 14, fill=WHITE, stroke=LINE, lw=3)
    c.text(56, 76, 'example 1,307', 38, THINK, True)
    row(c, 56, 100, 54, picture(200, 'blue', seed=5), h=48)
    c.text(940, 134, 'the picture', 32, SENSE, True)
    L = [('right answer', '200 mm', GRN), ('who said so', 'measured by a person, with a ruler', INK), ('what the robot answered', '116 mm, by version 3', ACT), ('when and where', 'week 13, canteen 4', INK), ('why it was kept', 'missed (not by chance)', INK), ('until when', 'delete after 12 months', INK)]
    for i, (a, b, col) in enumerate(L):
        y = 214 + i * 68
        c.line([(56, y - 38), (W - 56, y - 38)], LINE, 2)
        c.text(56, y + 6, a, 32, GRY)
        c.text(470, y + 6, b, 34, col, True)
    save(c, 'topic3_entry')

# FIGURE D5_topic3_people.png    slide "A robot at work also records people"
if do('people'):
    W, H = 1240, 560
    c = card(W, H)

    def person(x, y, s, col, a=1):
        c.circ(x, y - s * .62, s * .22, fill=col, a=a)
        c.rrect(x - s * .3, y - s * .36, s * .6, s * .5, s * .16, fill=col, a=a)
    c.text(40, 54, 'what the camera of a robot could send away', 31, INK, True)
    c.text(700, 54, 'what our hand needs to learn', 31, INK, True)
    c.rrect(40, 76, 580, 330, 10, fill=mix(LT, GRY, .25))
    c.rrect(40, 330, 580, 76, 4, fill=BROWN)
    for x, s, col in ((150, 210, mix(INK, WHITE, .35)), (330, 180, mix(INK, WHITE, .5)), (500, 230, mix(INK, WHITE, .25))):
        person(x, 306, s, col)
    cup(c, 330, 372, 1.3, RED_)
    row(c, 700, 215, 31, picture(200, 'red', seed=5), h=44)
    c.text(700, 304, '48 numbers and the place: 200 mm', 31, GRN, True)
    c.text(40, 460, 'Three people who only wanted a coffee.', 32, ACT, True)
    c.text(40, 504, 'Face, clothes, the time, who sits with whom.', 31, INK)
    c.text(700, 460, 'Cut the row out in the robot,', 32, INK, True)
    c.text(700, 504, 'and the people never leave it.', 32, INK, True)
    save(c, 'topic3_people')

# FIGURE D5_topic4_opener.png
if do('opener4'):
    W, H = 940, 975
    c = card(W, H)
    c.text(W / 2, 80, 'it learns from blue cups only', 42, INK, True, 'c')
    for i, (col, a, b) in enumerate(((RED_, 99, 7), (BLUE_, 5, 91))):
        x = 130 + i * 420
        small_cup(c, x + 130, 210, 130, col)
        for j, v in enumerate((a, b)):
            h = 420 * v / 100
            c.rrect(x + j * 150, 780 - h, 110, h, 6, fill=GRY if j == 0 else (GRN if v > 50 else ACT))
            c.text(x + j * 150 + 55, 764 - h, f'{v}', 46, INK, True, 'c')
            c.text(x + j * 150 + 55, 826, ('before', 'after')[j], 34, GRY, al='c')
        c.line([(x - 20, 780), (x + 280, 780)], GRY, 3)
    c.text(W / 2, 920, 'grasped, of 100 cups', 36, GRY, al='c')
    save(c, 'topic4_opener')

# FIGURE D5_topic4_shared.png    slide "Both colours use the same numbers"
if do('shared'):
    from D5_numbers import BLUE, FIRST, RED, own, learn
    W, H = 1240, 590
    c = card(W, H)
    n = learn(FIRST.copy(), own(40, 1, blue=1.), None, 8000, np.random.default_rng(1))
    alive = FIRST.forward(RED['X'])[0][0].max(0) > 0
    order = np.argsort(-np.abs(FIRST.v[0]) * alive)
    for j, (net, t) in enumerate(((FIRST, 'after the first day'), (n, 'after 40 blue cups'))):
        y0 = 50 + j * 276
        c.text(1200, y0 + 236, t, 31, INK, True, 'r')
        W0 = net.W[0][order[:3]]
        for k in range(3):
            y = y0 + 22 + k * 66
            c.text(40, y + 38, f'neuron {k + 1}', 29, GRY)
            for i in range(48):
                v = W0[k, i]
                s = min(1, abs(v) / .6)
                x = 190 + i * 20.5 + (i // 16) * 18
                c.rrect(x, y, 18.5, 52, 3, fill=mix(WHITE, PLUS if v > 0 else MINUS, s ** .7), stroke=LINE, lw=1)
        for q, t2 in enumerate(('red values', 'green values', 'blue values')):
            if j == 0:
                c.text(190 + q * 346 + 164, y0 + 4, t2, 29, GRY, al='c')
    ch = np.concatenate([np.abs(n.W[0] - FIRST.W[0]).ravel(), np.abs(n.b[0] - FIRST.b[0]), np.abs(n.v[0] - FIRST.v[0]), [abs(n.c[0] - FIRST.c[0])]])
    print('changed', (ch > 1e-9).sum(), 'of', ch.size, 'alive', alive)
    save(c, 'topic4_shared')

# FIGURE D5_topic4_mix.png       slide "Mix old pictures into the learning"
if do('mix'):
    W, H = 1240, 640
    c = card(W, H)
    R = NUM['remedies']['go on']
    ks = ['0', '5', '10', '20', '40', '100', '400']
    A = Axes(c, 90, 90, 1120, 410, 0, 7, 0, 100)
    A.frame([], [0, 25, 50, 75, 100], '', 'grasped, of 100 cups')
    for i, k in enumerate(ks):
        for j, (q, col) in enumerate((('red', RED_), ('blue', BLUE_))):
            v = R[k][q]
            X, Y = A(i + .13 + j * .37, v[0])
            c.rrect(X, Y, 56, 500 - Y, 3, fill=col)
            c.text(X + 28, Y - 10, f'{v[0]:.0f}', 29, INK, True, 'c')
        c.text(A(i + .5, 0)[0], 540, k, 33, INK, True, 'c')
    c.text(650, 590, 'old pictures of red cups, mixed with the 40 new blue ones', 31, INK, al='c')
    save(c, 'topic4_mix')

# FIGURE D5_topic4_wrong.png     slide "Old pictures can be wrong"
if do('wrong'):
    W, H = 1240, 600
    c = card(W, H)
    R = NUM['old_is_wrong']
    c.text(40, 54, 'camera pushed: grasped here, of 100 cups', 32, INK, True)
    bars(c, 20, 84, W - 40, 480, [('nothing done', R['nothing done']['here'], GRY), ('new and old mixed', R['old mixed in']['here'], ACT), ('only new pictures', R['only new']['here'], SENSE), ('one number changed', R['one number']['40']['here'], GRN)], size=32, label=320)
    print(R['one number'])
    save(c, 'topic4_wrong')

# FIGURE D5_topic4_five.png      slide "One number, five cups, by hand"
if do('five'):
    W, H = 1240, 600
    c = card(W, H)
    e = NUM['offset']['errors of robot 1']['first_five']
    x0 = 560
    c.text(40, 58, 'hand minus cup, in mm, for five measured cups', 32, INK, True)
    c.line([(x0, 84), (x0, 400)], GRY, 3)
    c.text(x0, 440, 'cup', 30, GRY, True, 'c')
    for i, v in enumerate(e):
        y = 120 + i * 62
        small_cup(c, x0 + 60, y, 40, RED_)
        c.arrow(x0, y, x0 + v * 22, y, ACT, 7, 20)
        c.text(x0 + v * 22 - 22, y + 12, f'{v}'.replace('-', '−'), 34, ACT, True, 'r')
        c.text(720, y + 11, f'cup {i + 1}', 30, GRY)
    c.text(850, 190, 'All five stand too far', 32, INK, True)
    c.text(850, 232, 'to the left, and by nearly', 32, INK, True)
    c.text(850, 274, 'the same distance.', 32, INK, True)
    c.text(850, 330, 'This is not chance.', 32, ACT, True)
    s = sum(e)
    c.rrect(30, 470, W - 60, 106, 12, fill=WHITE)
    many(c, 56, 535, [(f'({"  ".join(str(v).replace("-", "−") for v in e)}) / 5  =  '.replace('  −', ' − '), INK, False), (f'{s / 5:.1f} mm'.replace('-', '−'), ACT, True), ('      so: add ', INK, False), (f'{-s / 5:.1f} mm', GRN, True)], 36)
    save(c, 'topic4_five')

# FIGURE D5_topic4_when.png      slide "When should it learn again?"
if do('when'):
    W, H = 2140, 760
    c = card(W, H)
    groups = [('blue cups arrive', 'blue', 2200), ('the light gets weaker', 'light', 1900), ('5 of 100 cups are blue', 'few', 420)]
    names = [('never', 'never'), ('every 4 weeks', 'month'), ('every week', 'week'), ('alarm above 15', 'alarm'), ('alarm above 5', 'alarm5')]
    for i, (n, k) in enumerate(names):
        c.text(304, 166 + i * 104, n, 38, INK, True, 'r')
    for j, (t, g, top) in enumerate(groups):
        x0, w = 334 + j * 606, 350
        c.rrect(x0 - 14, 20, 592, 626, 12, fill=WHITE)
        c.text(x0 + 6, 76, t, 40, INK, True)
        T = [RUN[f'{g}_{k}']['table'] for _, k in names]
        best = min(q['missed']['median'] for q in T)
        for i, q in enumerate(T):
            m, y = q['missed'], 122 + i * 104
            c.rrect(x0, y, max(4, w * m['median'] / top), 58, 4, fill=GRN if m['median'] == best else GRY)
            c.line([(x0 + w * m['low'] / top, y + 29), (x0 + w * m['high'] / top, y + 29)], INK, 3)
            X = x0 + w * m['high'] / top + 12
            c.text(X, y + 30, num(int(m['median'] + .5)), 40, INK, True)      # half is rounded up, as in all tables
            c.text(X, y + 68, f"{q['measured']['median']:,.0f} measured", 34, GRY)
    c.text(24, 696, 'Bold: missed cups in the year, of 4,000 (middle of 30 robots; thin line: lowest to highest). Each panel has its own scale.', 36, INK)
    c.text(24, 742, 'Below it: the cups that a person has measured with a ruler. Green: the fewest missed cups in our canteen.', 36, GRY)
    save(c, 'topic4_when')

# FIGURE D5_topic5_opener.png
if do('opener5'):
    W, H = 940, 975
    c = card(W, H)
    for i, (t, col, red, blue) in enumerate((('version 1', GRY, 99, 6), ('version 2', THINK, 92, 63))):
        x = 60 + i * 430
        c.rrect(x, 60, 390, 640, 18, fill=WHITE, stroke=col, lw=5)
        c.text(x + 195, 130, t, 44, col, True, 'c')
        for j, (q, v) in enumerate(((RED_, red), (BLUE_, blue))):
            small_cup(c, x + 100, 270 + j * 240, 110, q)
            c.text(x + 185, 296 + j * 240, f'{v}', 84, INK, True)
            c.text(x + 290, 296 + j * 240, '/ 100', 32, GRY)
    c.text(W / 2, 800, 'Which one shall work tomorrow?', 46, INK, True, 'c')
    c.text(W / 2, 866, 'Tomorrow brings red and blue cups.', 38, GRY, al='c')
    save(c, 'topic5_opener')

# FIGURE D5_topic5_flips.png     slide "Better on average, and worse for some cups"
if do('flips'):
    W, H = 1240, 660
    c = card(W, H)
    G_ = NUM['gate']['one robot']
    for i, (k, t, col) in enumerate((('red', '100 red cups', RED_), ('blue', '100 blue cups', BLUE_))):
        f = G_[k]
        rep, bro, both = f['gained'], f['lost'], f['both']
        x0 = 40 + i * 610
        c.text(x0, 56, t, 36, col, True)
        kinds = [1] * both + [2] * rep + [3] * bro + [0] * (100 - both - rep - bro)
        for q in range(100):
            x, y = x0 + 26 + (q % 10) * 54, 98 + (q // 10) * 42
            z = kinds[q]
            c.circ(x, y, 15, fill={0: mix(WHITE, GRY, .35), 1: mix(WHITE, GRN, .45), 2: GRN, 3: ACT}[z])
            if z == 2:
                c.text(x, y + 10, '+', 32, WHITE, True, 'c')
            if z == 3:
                c.text(x, y + 9, '−', 32, WHITE, True, 'c')
        many(c, x0, 554, [(f'+{rep} gained', GRN, True), ('     ', INK, False), (f'−{bro} lost', ACT, True)], 34)
        print(k, f)
    c.circ(56, 612, 12, fill=mix(WHITE, GRN, .45))
    c.text(78, 622, 'both versions grasp it', 29, GRY)
    c.circ(400, 612, 12, fill=mix(WHITE, GRY, .35))
    c.text(422, 622, 'neither grasps it', 29, GRY)
    save(c, 'topic5_flips')

# FIGURE D5_topic5_exams.png     slide "Two exams, two decisions"
if do('exams'):
    W, H = 2140, 640
    c = card(W, H)

    def block(x, y, w, h, t, sub, col, fill=WHITE):
        c.rrect(x, y, w, h, 14, fill=fill, stroke=col, lw=5)
        c.text(x + w / 2, y + 58, t, 38, col if fill == WHITE else WHITE, True, 'c')
        for i, q in enumerate(sub):
            c.text(x + w / 2, y + 104 + i * 40, q, 31, INK if fill == WHITE else WHITE, al='c')
    block(40, 150, 330, 190, 'new version', ['learned from', 'work and old pictures'], THINK)
    block(520, 150, 420, 190, 'exam 1: today', ['50 cups of this week.', 'Better than the old one?'], ACT)
    block(1130, 150, 420, 190, 'exam 2: the first day', ['200 old cups. At most 2 of', '100 below the first day?'], SENSE)
    block(1740, 150, 360, 190, 'all ten canteens', ['the old version is', 'kept for the way back'], GRN)
    c.arrow(374, 245, 512, 245, INK, 6, 24)
    c.arrow(944, 245, 1122, 245, INK, 6, 24)
    c.text(1033, 226, 'yes', 32, GRN, True, 'c')
    c.arrow(1554, 245, 1732, 245, INK, 6, 24)
    c.text(1643, 226, 'yes', 32, GRN, True, 'c')
    c.arrow(730, 346, 730, 466, INK, 6, 24)
    c.text(752, 414, 'no', 32, ACT, True)
    c.text(730, 516, 'nowhere', 36, INK, True, 'c')
    c.text(730, 556, 'the old version stays', 30, GRY, al='c')
    c.arrow(1340, 346, 1340, 466, INK, 6, 24)
    c.text(1362, 414, 'no', 32, ACT, True)
    c.text(1340, 516, 'only here', 36, INK, True, 'c')
    c.text(1340, 556, 'the nine others keep theirs', 30, GRY, al='c')
    c.text(40, 78, 'Neither exam uses a cup that was used for learning.', 34, INK, True)
    save(c, 'topic5_exams')

# FIGURE D5_topic5_size.png      slide "Fifty cups can point to the wrong one"
if do('size'):
    W, H = 1240, 620
    c = card(W, H)
    R = NUM['gate']['points to the better']
    c.text(40, 54, 'Truth: the old version grasps 95 of 100, the new one 90.', 32, INK, True)
    ms = ['20', '50', '100', '200', '500']
    A = Axes(c, 90, 130, 1120, 340, 0, 5, 0, 20)
    A.frame([], [0, 5, 10, 15, 20], '', 'of 100 exams, so many prefer the worse one', yf=lambda v: f'{v}')
    for i, m in enumerate(ms):
        v = R[m]['0.95->0.9']
        X, Y = A(i + .22, v)
        c.rrect(X, Y, 126, max(3, 470 - Y), 4, fill=ACT)
        c.text(X + 63, Y - 12, f'{v:.0f}' if v >= 1 else '0.1', 36, INK, True, 'c')
        c.text(X + 63, 512, m, 34, INK, True, 'c')
    c.text(650, 566, 'cups in the exam, for each version', 31, INK, al='c')
    print(R)
    save(c, 'topic5_size')

# FIGURE D5_topic5_recorded.png  slide "Yesterday's successes are an unfair exam"
if do('recorded'):
    W, H = 1240, 560
    c = card(W, H)
    R = NUM['recordings']
    for i, (k, t, sub) in enumerate((('only_recorded_ones', 'exam with the recorded successes', 'the old version chose these cups itself'), ('all_cups', 'exam with all cups', 'a person has measured the missed ones, too'))):
        y = 34 + i * 262
        c.rrect(20, y - 12, W - 40, 248, 12, fill=WHITE)
        c.text(44, y + 34, t, 34, INK, True)
        c.text(44, y + 70, sub, 29, GRY)
        for j, (v, n, col) in enumerate((('old', 'old', GRY), ('new', 'new', THINK))):
            q = R[v][k]
            yy = y + 90 + j * 66
            c.text(170, yy + 38, n, 32, INK, True, 'r')
            c.rrect(190, yy, 860 * q[0] / 100, 52, 4, fill=col)
            c.text(204 + 860 * q[0] / 100, yy + 39, f'{q[0]:.0f}', 38, INK, True)
    print(R)
    save(c, 'topic5_recorded')

# FIGURE D5_topic5_amazon.png    slide "A real comparison: 180,000 parcels"
if do('amazon'):
    W, H = 1240, 600
    c = card(W, H)
    for i, (t, n, f, col) in enumerate((('old way to choose', 89162, 4444, GRY), ('new, learned way', 90127, 3427, THINK))):
        x0 = 40 + i * 610
        k = round(1000 * f / n)
        c.text(x0, 58, t, 36, col, True)
        for q in range(1000):
            x, y = x0 + (q % 50) * 11 + 6, 90 + (q // 50) * 18
            c.rrect(x - 4, y - 6, 8, 13, 2, fill=ACT if q < k else mix(WHITE, GRY, .35))
        c.text(x0, 504, f'{k} of 1,000 picks failed', 34, ACT, True)
        c.text(x0, 548, f'measured with {n:,} picks', 30, GRY)
        print(t, 100 * f / n)
    d, s = 4444 / 89162 - 3427 / 90127, (4444 / 89162 * (1 - 4444 / 89162) / 89162 + 3427 / 90127 * (1 - 3427 / 90127) / 90127) ** .5
    print('difference', 100 * d, '+-', 196 * s)
    save(c, 'topic5_amazon')

# FIGURE D5_topic5_stairs.png    slide "Small steps out, one large step back"
if do('stairs'):
    W, H = 2140, 620
    c = card(W, H)
    st = [('exam', ['stored cups,', 'nothing moves'], 'costs an hour'), ('shadow mode', ['it calculates beside', 'the old one'], 'costs a week'), ('one canteen', ['a person is', 'near'], 'costs a week'), ('all ten', ['the numbers are', 'watched'], '')]
    for i, (t, sub, cost) in enumerate(st):
        x, y = 40 + i * 520, 376 - i * 84
        c.rrect(x, y, 490, 160 + i * 84, 12, fill=mix(WHITE, THINK, .16 + .14 * i))
        c.text(x + 28, y + 56, f'{i + 1}  {t}', 40, INK, True)
        for j, q in enumerate(sub):
            c.text(x + 28, y + 98 + j * 36, q, 31, INK)
    c.line([(1850, 108), (1850, 40), (150, 40), (150, 330)], ACT, 6)
    c.arrow(150, 310, 150, 366, ACT, 6, 26)
    c.text(190, 96, 'one step back at any time: the old version is still there, ready to start', 36, ACT, True)
    c.text(40, 592, 'Before each step it is written down: what must be reached, what stops it, and who decides.', 32, INK)
    save(c, 'topic5_stairs')

# FIGURE D5_topic6_opener.png
if do('opener6'):
    W, H = 940, 975
    c = card(W, H)
    c.text(W / 2, 80, 'one new version', 42, THINK, True, 'c')
    c.rrect(W / 2 - 110, 110, 220, 110, 14, fill=THINK)
    c.text(W / 2, 182, 'version 2', 44, WHITE, True, 'c')
    for i in range(10):
        x, y = 100 + (i % 5) * 185, 520 + (i // 5) * 250
        c.line([(W / 2, 222), (x, y - 160)], mix(WHITE, THINK, .5), 3)
    for i in range(10):
        x, y = 100 + (i % 5) * 185, 520 + (i // 5) * 250
        house(c, x, y, 140, on=i == 0)
        small_cup(c, x, y - 40, 56, BLUE_ if i == 0 else RED_)
    c.text(W / 2, 900, 'One canteen has taught it. Ten get it.', 44, INK, True, 'c')
    save(c, 'topic6_opener')

# FIGURE D5_topic6_fleet.png     slide "Better here, worse in nine places"
if do('fleet'):
    W, H = 1240, 620
    c = card(W, H)
    for i, (k, t) in enumerate((('camera_all', 'every new version goes to all ten'), ('camera_gate', 'two exams decide'))):
        R = RUN[k]['table']
        y = 40 + i * 300
        c.text(40, y + 14, t, 34, INK, True)
        for j in range(10):
            v = R['here' if j == 0 else 'others']['median']
            house(c, 92 + j * 117, y + 158, 106, v, GRN if v >= 90 else ACT, num(int(v + .5)) if j == 0 else '', j == 0, 38)      # half is rounded up, as in all tables
        c.text(92, y + 196, 'here', 30, INK, True, 'c')
        c.text(677, y + 196, f"the nine others: on average {int(R['others']['median'] + .5)} of 100", 30, INK, True, 'c')           # one number for all nine: their average
        e = R['elsewhere']
        c.text(1200, y + 232, f'missed in the nine others in the year: {num(e["median"])} ({num(e["low"])} to {num(e["high"])})', 31, ACT if i == 0 else GRN, True, 'r')
        print(k, R['here'], R['others'], e)
    save(c, 'topic6_fleet')

# FIGURE D5_topic6_ten.png       slide "Ten robots do not see everything"
if do('ten'):
    W, H = 1240, 640
    c = card(W, H)
    d = random.Random(11)
    rare = set(d.sample(range(1000), 20))
    first = set(d.sample([i for i in range(1000) if i not in rare], 10))
    for i in range(1000):
        x, y = 44 + (i % 50) * 23.5, 90 + (i // 50) * 20
        if i in rare:
            c.rrect(x - 8, y - 8, 16, 16, 2, fill=ACT)
        elif i in first:
            c.circ(x, y, 10, fill=THINK)
        else:
            c.circ(x, y, 4.5, fill=mix(WHITE, GRY, .5))
    c.text(40, 52, '1,000 robots', 34, INK, True)
    c.rrect(40, 514, 18, 18, 2, fill=ACT)
    c.text(70, 533, '20 work at a glass counter', 31, ACT, True)
    c.circ(560, 523, 11, fill=THINK)
    c.text(584, 533, 'the first group: 10, drawn by chance', 31, THINK, True)
    F = NUM['fleet']['20 of 1000']
    c.text(40, 596, f"Only {F['seen_by_10']:.0f} of 100 such groups contain a glass counter at all.", 34, INK, True)
    save(c, 'topic6_ten')

# FIGURE D5_topic6_circle.png    slide "The whole circle"
if do('circle'):
    W, H = 1240, 800
    c = card(W, H)
    st = [('work', 'and count', SENSE), ('notice', 'an alarm rings', SENSE), ('look', 'a person finds out why', GRN), ('collect', 'and measure examples', SENSE), ('learn', 'new and old together', THINK), ('test', 'two exams, shadow', THINK), ('send out', 'a few, then all', ACT)]
    cx, cy, R1, R2 = 620, 400, 462, 316
    P_ = [(cx + R1 * np.cos(-np.pi / 2 + 2 * np.pi * i / 7), cy + R2 * np.sin(-np.pi / 2 + 2 * np.pi * i / 7)) for i in range(7)]
    for i in range(7):
        a = [-np.pi / 2 + 2 * np.pi * (i + f) / 7 for f in np.linspace(.25, .73, 12)]
        pts = [(cx + R1 * np.cos(q), cy + R2 * np.sin(q)) for q in a]
        c.line(pts[:-1], GRY, 5)
        c.arrow(*pts[-3], *pts[-1], GRY, 5, 22)
    for (x, y), (t, sub, col) in zip(P_, st):
        c.rrect(x - 143, y - 52, 286, 104, 16, fill=col)
        c.text(x, y - 6, t, 40, WHITE, True, 'c')
        c.text(x, y + 32, sub, 27, WHITE, al='c')
    c.text(cx, cy - 34, 'At every arrow', 36, INK, True, 'c')
    c.text(cx, cy + 10, 'somebody can say: stop.', 34, INK, al='c')
    c.text(cx, cy + 54, 'The old version is kept.', 34, INK, al='c')
    save(c, 'topic6_circle')
