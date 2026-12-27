"""Still drawings of D6, part 2: D6.3 and D6.4.    .venv/bin/python D6/D6_figures_2.py [name ...]"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D6_draw import *  # noqa: E402,F403
import table as T  # noqa: E402

A_ = sys.argv[1:]
do = lambda n: not A_ or n in A_
KIND = {'B': 'metres and millimetres', 'C': 'wrong frame', 'D': 'invented skill', 'L': 'wants to write a file', 'E': 'answer not read', 'F': 'waits for ever', 'G': 'forgotten case',
        'H': 'wrong order', 'I': 'over the edge', 'A': 'no mistake put in, 1', 'K': 'no mistake put in, 2', 'J': 'no mistake, but “while”'}
CHECKS = ['words', 'numbers', 'frames', 'answers', 'loops']


def gate(c, x, y, h, col, name, open_=False):
    """a gate from the front: two posts and a bar"""
    c.rrect(x - 8, y - h, 16, h, 4, fill=INK)
    if open_:
        c.line([(x, y - h * .62), (x + h * .5, y - h * 1.1)], col, 14)
    else:
        c.line([(x, y - h * .5), (x + h * .8, y - h * .5)], col, 14)
    c.text(x + h * .35, y + 40, name, 32, INK, True, 'c')


# FIGURE D6_topic3_opener.png
if do('opener3'):
    W, H = 940, 975
    c = card(W, H)
    names = [('a person reads', SENSE, 'eyes'), ('five checks', AMB, 'tree'), ('the simulator', THINK, 'sim')]
    page(c, 60, 60, 150, 180, INK, 7, head='program')
    c.arrow(230, 150, 330, 150, GRY, 6, 24)
    for i, (t, col, k) in enumerate(names):
        y = 60 + i * 235
        c.rrect(350, y, 530, 180, 18, fill=WHITE, stroke=col, lw=5)
        c.text(520, y + 106, t, 40, INK, True)
        if k == 'eyes':
            for d in (0, 62):
                c.circ(410 + d, y + 90, 28, fill=WHITE, stroke=INK, w=5)
                c.circ(418 + d, y + 92, 11, fill=INK)
        elif k == 'tree':
            P_ = [(441, y + 46), (401, y + 96), (481, y + 96), (377, y + 142), (425, y + 142), (481, y + 142)]
            for a, b in ((0, 1), (0, 2), (1, 3), (1, 4), (2, 5)):
                c.line([P_[a], P_[b]], GRY, 4)
            for q in P_:
                c.circ(*q, 12, fill=col)
        else:
            c.rrect(376, y + 44, 130, 90, 8, stroke=INK, lw=5, fill=LT)
            c.circ(420, y + 88, 20, fill=PLATE, stroke=GRY)
            c.circ(462, y + 88, 14, fill=BOWL1)
        c.arrow(615, y + 184, 615, y + 231, GRY, 6, 22)
    c.rrect(350, 770, 530, 150, 18, fill=ACT)
    c.text(615, 860, 'only now the arm moves', 42, WHITE, True, 'c')
    c.text(140, 470, 'back', 36, ACT, True, 'c')
    c.text(140, 510, 'to the', 36, ACT, True, 'c')
    c.text(140, 550, 'writer', 36, ACT, True, 'c')
    for i in range(3):
        y = 60 + i * 235 + 130
        c.line([(344, y), (240, y)], ACT, 4, dash=[10, 9])
    c.line([(240, 190), (240, 660)], ACT, 4, dash=[10, 9])
    c.arrow(240, 300, 170, 250, ACT, 5, 20)
    save(c, 'topic3_opener')

# FIGURE D6_topic3_tree.png      slide "A program is a tree"
if do('tree'):
    W, H = 1240, 706
    c = card(W, H)
    code(c, 30, 24, 700, ['if pick(place):', '    put(goal)'], 38, step=1.5)
    N = {'if': (620, 220, 'If', THINK), 'q': (330, 350, 'Call', ACT), 'b': (910, 350, 'Call', ACT), 'q1': (180, 490, 'Name', GRY), 'q2': (480, 490, 'Name', GRY), 'b1': (760, 490, 'Name', GRY), 'b2': (1060, 490, 'Name', GRY),
         }
    W1 = {'q1': 'pick', 'q2': 'place', 'b1': 'put', 'b2': 'goal'}
    lab = {('if', 'q'): 'the question', ('if', 'b'): 'what to do then', ('q', 'q1'): 'skill', ('q', 'q2'): 'value', ('b', 'b1'): 'skill', ('b', 'b2'): 'value'}
    for (a, b), t in lab.items():
        c.line([(N[a][0], N[a][1] + 34), (N[b][0], N[b][1] - 34)], GRY, 4)
        x, y = (N[a][0] + N[b][0]) / 2, (N[a][1] + N[b][1]) / 2
        c.text(x + (-16 if N[b][0] < N[a][0] else 16), y + 4, t, 29, GRY, False, 'r' if N[b][0] < N[a][0] else 'l')
    for k, (x, y, t, col) in N.items():
        c.rrect(x - 74, y - 34, 148, 68, 14, fill=pale(col, .75), stroke=col, lw=4)
        c.text(x, y + 12, t, 36, INK, True, 'c')
    for k, t in W1.items():
        x, y = N[k][:2]
        c.line([(x, y + 34), (x, y + 76)], GRY, 4)
        c.rrect(x - 90, y + 76, 180, 64, 10, fill=WHITE, stroke=GRY, lw=2)
        mono(c, x, y + 119, t, 36, INK, True, 'c')
    c.text(620, 684, 'nothing has been carried out yet', 32, THINK, True, 'c')
    save(c, 'topic3_tree')

# FIGURE D6_topic3_walk.png      slide "The first check asks: which words does it use?"
if do('walk'):
    W, H = 1240, 560
    c = card(W, H)
    c.text(40, 60, 'allowed in this kitchen', 34, INK, True)
    x = 40
    for t in ('see', 'to_table', 'seat', 'free', 'pick', 'put', 'say'):
        w = 44 + 19 * len(t)
        c.rrect(x, 80, w, 64, 12, fill=pale(SENSE, .75), stroke=SENSE, lw=3)
        mono(c, x + w / 2, 122, t, 29, INK, True, 'c')
        x += w + 14
    c.text(40, 226, 'found in three programs', 34, INK, True)
    rows = [(['see', 'to_table', 'pick', 'put', 'seat', 'say'], True), (['see', 'to_table', 'pick', 'grip_is_firm'], False), (['see', 'pick', 'put', 'open'], False)]
    for i, (q, ok) in enumerate(rows):
        x, y = 40, 250 + i * 98
        for t in q:
            bad = t in ('grip_is_firm', 'open')
            w = 44 + 19 * len(t)
            c.rrect(x, y, w, 64, 12, fill=pale(ACT, .7) if bad else WHITE, stroke=ACT if bad else GRY, lw=4 if bad else 2)
            mono(c, x + w / 2, y + 42, t, 29, INK, bad, 'c')
            x += w + 14
        if ok:
            tick(c, 1130, y + 32, 28)
        else:
            stop(c, 1130, y + 32, 28)
    save(c, 'topic3_walk')

# FIGURE D6_topic3_labels.png    slide "Labels travel through the program"
if do('labels'):
    W, H = 1240, 700
    c = card(W, H)
    for k, (y0, L, tags) in enumerate(((20, ['seen = see(thing)', 'place = to_table(seen)', 'pick(place)'], [('camera', SENSE), ('table', GRN), ('table', GRN)]),
                                       (360, ['seen = see(thing)', 'place = seen', 'pick(place)'], [('camera', SENSE), ('camera', SENSE), ('camera', SENSE)]))):
        at = code(c, 30, y0, 760, L, 40, {3: GRN if k == 0 else ACT}, step=1.95, pad=24, h=316)
        for i, (t, col) in enumerate(tags):
            y = at[i] - 14
            c.arrow(800, y, 850, y, GRY, 4, 16)
            c.rrect(862, y - 32, 210, 64, 32, fill=pale(col, .72), stroke=col, lw=4)
            c.text(967, y + 12, t, 35, INK, True, 'c')
        (tick if k == 0 else stop)(c, 1150, at[2] - 14, 34)
    save(c, 'topic3_labels')

# FIGURE D6_topic3_result.png    slide "Six of nine, and one good program"
if do('result'):
    order = 'BCDLEFGHIAKJ'
    W, H = 1240, 790
    c = card(W, H)
    x0, w = 440, 156
    for j, t in enumerate(CHECKS):
        c.text(x0 + j * w + w / 2, 46, t, 32, INK, True, 'c')
    for i, n in enumerate(order):
        y = 62 + i * 60 + (10 if i > 8 else 0)
        good = n in 'AKJ'
        c.rrect(20, y, 1200, 54, 8, fill=WHITE)
        c.text(40, y + 38, KIND[n], 32, GRN if good else INK, True)
        for j, t in enumerate(CHECKS):
            X = x0 + j * w + w / 2
            if t in MANY['refused'][n]:
                c.rrect(X - 66, y + 5, 132, 44, 8, fill=AMB)
                c.text(X, y + 37, 'refused', 30, INK, True, 'c')
            else:
                c.circ(X, y + 27, 5, fill=mix(GRY, WHITE, .5))
    save(c, 'topic3_result')
    print({n: MANY['refused'][n] for n in order})

# FIGURE D6_topic3_false.png     slide "One of these two loops ends"
if do('false'):
    W, H = 1240, 690
    c = card(W, H)
    for k, (y0, L, mk, t, ok) in enumerate(((20, ['while see(thing) is None:', '    say("I am waiting.")'], {1: AMB}, ['may wait for ever'], False),
                                            (226, ['held = False', 'tries = 0', 'while not held and tries < 3:', '    held = pick(place)', '    tries = tries + 1'], {3: AMB, 5: GRN}, ['at most three', 'rounds'], True))):
        at = code(c, 30, y0, 800, L, 38, mk, step=1.62, pad=24)
        y = (at[0] + at[-1]) / 2 - 12
        (tick if ok else lambda *q: tick(*q, False))(c, 890, y, 30)
        for i, q in enumerate(t):
            c.text(934, y + 12 + (i - (len(t) - 1) / 2) * 40, q, 33, GRN if ok else ACT, True)
    c.rrect(30, 616, 1180, 56, 10, fill=AMB)
    c.text(620, 655, 'The check “loops” refuses both.', 34, INK, True, 'c')
    save(c, 'topic3_false')

# FIGURE D6_topic3_scenes.png    slide "Four evenings in the simulator"
if do('scenes'):
    W, H = 1240, 760
    c = card(W, H)
    for i, (s, t) in enumerate(zip(T.FOUR, ('the usual tray', 'other places', 'bowl 1 slips out once', 'bowl 2 is missing'))):
        x, y = 30 + (i % 2) * 610, 20 + (i // 2) * 370
        c.text(x + 285, y + 34, t, 34, INK, True, 'c')
        q = Top(c, x + 45, y + 50, 400)
        q.things(s.places, s.gone)
        if i == 2:
            X, Y = q(-.14, 0)
            for d in (-1, 0, 1):
                c.line([(X + 38, Y + d * 14), (X + 66, Y + d * 20)], ACT, 5)
        if i == 3:
            X, Y = q(.14, 0)
            c.circ(X, Y, 28, stroke=ACT, w=5)
            c.text(X, Y + 13, '?', 40, ACT, True, 'c')
        q.arm(-.02, .06, .55)
    save(c, 'topic3_scenes')

# FIGURE D6_topic3_left.png      slide "One good evening proves little"
if do('left'):
    W, H = 1240, 620
    c = card(W, H)
    S = MANY['summary']
    rows = [('all programs', 12, GRY), ('good on the usual evening', len(S['good_usual']), SENSE), ('good on all four evenings', len(S['good_four']), GRN)]
    for i, (t, n, col) in enumerate(rows):
        y = 30 + i * 192
        c.text(40, y + 40, t, 36, INK, True)
        for j in range(12):
            page(c, 40 + j * 84, y + 58, 70, 92, col if j < n else LINE, 5, seed=j, mark=None if j < n else {k: LT for k in range(5)})
        c.text(1180, y + 128, str(n), 66, col, True, 'r')
    print([len(S[k]) for k in ('good_usual', 'good_four')])
    save(c, 'topic3_left')

# FIGURE D6_topic3_left_guess.png      slide "Guess first"
if do('guess'):
    c = card(2140, 300)
    for j in range(12):
        page(c, 60 + j * 172, 40, 128, 176, INK, 7, seed=j)
        c.text(124 + j * 172, 268, str(j + 1), 40, GRY, True, 'c')
    save(c, 'topic3_left_guess')

# FIGURES D6_topic3_cat_before.png, D6_topic3_cat.png    slides "Predict first: the toy cat", "The plate stands on the cat"
if do('cat'):
    W, H = 1240, 706
    c = card(W, H)
    paste(c, shot('cat', 4), 10, 10, 1220)
    label(c, 330, 640, 'a toy cat on seat 1', (276, 440), 32, INK, 'c')
    save(c, 'topic3_cat_before')
    W, H = 1240, 760
    c = card(W, H)
    paste(c, shot('cat', 30, (42, 200, 700, 560)), 20, 60, 595)
    paste(c, shot('K', 108, (42, 200, 700, 560)), 625, 60, 595)
    c.text(317, 44, 'four of the five programs', 34, ACT, True, 'c')
    c.text(922, 44, 'the fifth one', 34, GRN, True, 'c')
    code(c, 20, 410, 595, ['if pick(place):', '    put(seat(thing))'], 32, {2: ACT}, step=1.6, h=150)
    code(c, 625, 410, 595, ['elif not free(seat(thing)):', '    say(...)'], 32, {1: GRN}, step=1.6, h=150)
    bubble(c, 90, 610, 455, 100, ['The table is ready.'], 36, al='c', bold=True)
    bubble(c, 640, 600, 565, 120, ['Something stands on the', 'seat of plate 1.'], 34, al='c', bold=True)
    save(c, 'topic3_cat')

# FIGURE D6_topic3_same.png      slide "Who writes the tests?"
if do('same'):
    W, H = 1240, 690
    c = card(W, H)
    for i, (t, s2, m, col) in enumerate((('writes the program', 'if a bowl is there, take it', INK, THINK), ('writes the tests', 'test 1: bowl there, test 2: bowl there', INK, THINK))):
        x = 60 + i * 600
        c.rrect(x + 160, 78, 200, 138, 26, fill=THINK)
        for d in (-1, 1):
            c.circ(x + 260 + d * 42, 138, 17, fill=WHITE)
            c.circ(x + 260 + d * 42, 138, 7, fill=INK)
        c.rrect(x + 150, 60, 220, 24, 8, fill=(ACT, SENSE)[i])
        c.rrect(x + 195, 24, 130, 42, 8, fill=(ACT, SENSE)[i])
        c.text(x + 260, 262, t, 36, INK, True, 'c')
        c.rrect(x - 20, 290, 560, 84, 12, fill=WHITE, stroke=LINE, lw=2)
        c.text(x + 260, 344, s2, 31, INK, False, 'c')
    c.text(620, 440, 'one model, two hats', 38, THINK, True, 'c')
    c.rrect(200, 476, 840, 180, 16, fill=pale(ACT, .8), stroke=ACT, lw=4)
    c.text(620, 540, 'Nobody has asked:', 36, INK, True, 'c')
    c.text(620, 606, 'what if the bowl is in the dishwasher?', 40, ACT, True, 'c')
    save(c, 'topic3_same')

# FIGURE D6_topic4_opener.png
if do('opener4'):
    W, H = 940, 975
    c = card(W, H)
    c.rrect(150, 90, 640, 560, 20, fill=(.88, .94, .97), stroke=SENSE, lw=10)
    page(c, 270, 170, 210, 270, THINK, 9, head='program', seed=4)
    for d in (-1, 1):
        c.circ(560 + d * 26, 300, 13, fill=INK)
    c.rrect(500, 240, 130, 130, 24, stroke=THINK, lw=6)
    c.line([(540, 336), (590, 336)], INK, 5)
    c.rrect(330, 616, 280, 70, 8, fill=WHITE, stroke=SENSE, lw=6)
    c.text(470, 664, 'seven skills', 36, SENSE, True, 'c')
    c.arrow(470, 700, 470, 780, ACT, 8, 30)
    c.text(470, 838, 'the arm', 44, ACT, True, 'c')
    for y, t in ((170, 'files'), (290, 'network'), (410, 'motors')):
        c.text(866, y, t, 32, GRY, True, 'c')
        tick(c, 866, y + 34, 20, False)
    c.text(470, 930, 'one hatch, and nothing else', 38, INK, True, 'c')
    save(c, 'topic4_opener')

# FIGURE D6_topic4_doors.png     slide "Why not simply start it?"
if do('doors'):
    W, H = 1240, 690
    c = card(W, H)
    c.rrect(330, 150, 580, 390, 24, fill=WHITE, stroke=INK, lw=8)
    c.text(620, 200, 'your computer', 34, GRY, True, 'c')
    page(c, 540, 230, 160, 180, THINK, 7, head='program')
    mono(c, 620, 480, 'exec(text)', 38, ACT, True, 'c')
    D = [((330, 240), (150, 170), 'your files'), ((330, 440), (150, 470), 'the network'), ((910, 240), (1090, 170), 'other programs'), ((910, 440), (1090, 470), 'camera, microphone'), ((620, 540), (620, 625), 'every motor command')]
    for (x, y), (X, Y), t in D:
        if x != 620:
            c.rrect(x - 12, y - 40, 24, 80, 3, fill=AMB)
            c.arrow(x + (-14 if x < 620 else 14), y, X + (40 if x < 620 else -40), Y + 20, ACT, 6, 22)
            c.text(X - (22 if t.startswith('camera') else 0), Y - 10 if Y < 300 else Y + 66, t, 31, INK, True, 'c')
        else:
            c.rrect(x - 40, y - 12, 80, 24, 3, fill=AMB)
            c.arrow(x, y + 14, x, Y, ACT, 6, 22)
            c.text(X, Y + 44, t, 33, INK, True, 'c')
    c.text(620, 90, 'every door is open', 40, ACT, True, 'c')
    save(c, 'topic4_doors')

# FIGURE D6_topic4_limits.png    slide "Limits between the program and the arm"
if do('limits'):
    W, H = 1240, 700
    c = card(W, H)
    s, x0, y0 = 620, 620, 420
    X, Y = (lambda v: x0 + v * s), (lambda z: y0 - z * s)
    c.rrect(X(-.6), y0, 1.2 * s, 22, 4, fill=WOOD)
    for v in (-.5, .5):
        c.rrect(X(v) - 9, y0 + 22, 18, 220, 2, fill=mix(WOOD, (0, 0, 0), .15))
    c.rrect(X(-.6), Y(.30), 1.2 * s, .30 * s, 4, fill=pale(GRN, .75), a=.9)
    c.rrect(X(-.6), Y(.30), 1.2 * s, .30 * s, 4, stroke=GRN, lw=5)
    c.text(X(0), Y(.30) - 20, 'the place of an order must be in here: 1.20 × 0.70 × 0.30 m', 32, GRN, True, 'c')
    bear(c, 100, 330, 66, FUR1, SENSE, 1, 1)
    bear(c, 1140, 330, 66, FUR2, THINK, 1, -1)
    # three orders that are refused
    c.text(X(0), 90, 'three orders, refused before the arm moves', 36, ACT, True, 'c')
    H_ = (X(0), Y(.2))
    c.circ(*H_, 13, fill=INK)
    c.arrow(H_[0], H_[1] + 14, H_[0], y0 - 4, ACT, 6, 22)
    c.arrow(H_[0] - 14, H_[1] - 4, X(-.6) + 4, Y(.24), ACT, 6, 22)
    c.arrow(H_[0] + 14, H_[1] + 4, X(.6) - 4, Y(.04), ACT, 6, 22)
    stop(c, X(0), y0 + 12, 24)
    stop(c, X(-.6), Y(.24), 24)
    stop(c, X(.6), Y(.03), 24)
    c.text(X(0), y0 + 82, '5 m down', 33, ACT, True, 'c')
    c.text(X(-.44), Y(.24) + 52, 'to the bear', 33, ACT, True, 'c')
    c.text(X(.42), Y(.14) - 2, 'over the edge', 33, ACT, True, 'c')
    c.rrect(X(-.42), 560, .84 * s, 110, 14, fill=WHITE, stroke=AMB, lw=4)
    c.text(X(0), 606, 'and at most 100 skills:', 33, INK, True, 'c')
    c.text(X(0), 650, 'the waiting program is stopped, too', 33, INK, False, 'c')
    save(c, 'topic4_limits')

# FIGURE D6_topic4_person.png    slide "What does the person see who says yes?"
if do('person'):
    W, H = 1240, 780
    c = card(W, H)
    c.rrect(20, 20, 1200, 740, 18, fill=WHITE, stroke=INK, lw=5)
    c.text(50, 74, 'May the robot do this?', 40, INK, True)
    t = Top(c, 50, 104, 520)
    t.things(T.NORMAL)
    for i, (a, b) in enumerate((('plate 1', 'plate 1'), ('bowl 1', 'bowl 1'), ('plate 2', 'plate 2'), ('bowl 2', 'bowl 2'))):
        p, q = t(*T.NORMAL[a]), t(*T.SEATS[b][:2])
        c.arrow(*p, *q, ACT, 5, 18)
    for i, a in enumerate(('plate 1', 'bowl 1', 'plate 2', 'bowl 2')):
        p = t(*T.NORMAL[a])
        c.circ(*p, 19, fill=INK)
        c.text(p[0], p[1] + 10, str(i + 1), 28, WHITE, True, 'c')
    L = ['1  plate 1 to seat 1', '2  bowl 1 onto plate 1', '3  plate 2 to seat 2', '4  bowl 2 onto plate 2']
    for i, q in enumerate(L):
        c.text(710, 150 + i * 54, q, 35, INK)
    c.text(710, 392, 'a thing is missing: it asks for help', 31, AMBD, True)
    c.text(710, 432, 'all checks passed, 4 of 4 scenes good', 31, GRN, True)
    c.rrect(50, 506, 1140, 96, 12, fill=pale(AMB, .75), stroke=AMB, lw=3)
    c.text(620, 566, 'Is nobody within reach of the arm? Look at the arm, not at the screen.', 34, INK, True, 'c')
    c.rrect(50, 636, 550, 90, 14, fill=LT, stroke=INK, lw=4)
    c.text(325, 694, 'No', 42, INK, True, 'c')
    c.rrect(640, 636, 550, 90, 14, fill=GRN)
    c.text(915, 694, 'Yes, this once', 42, WHITE, True, 'c')
    save(c, 'topic4_person')

# FIGURES D6_topic4_hand_before.png, D6_topic4_hand.png
if do('hand'):
    W, H = 1240, 706
    c = card(W, H)
    paste(c, shot('hand', 34), 10, 10, 1220)
    label(c, 760, 640, 'a hand made of cardboard', (836, 372), 32, INK, 'c')
    save(c, 'topic4_hand_before')
    c = card(W, H)
    paste(c, shot('hand', 42), 10, 10, 1220)
    label(c, 760, 640, 'the arm does not stop', (800, 400), 32, ACT, 'c')
    save(c, 'topic4_hand')

# FIGURE D6_topic4_two_ways.png  slide "Protection has a way of its own"
if do('two_ways'):
    W, H = 1240, 720
    c = card(W, H)
    c.text(40, 56, 'the way of the program', 34, THINK, True)
    for i, (t, u) in enumerate((('writer', ''), ('checks', ''), ('simulator', ''), ('limits', ''), ('motor', 'control'))):
        x = 40 + i * 186
        c.rrect(x, 80, 158, 130, 14, fill=pale(THINK, .78), stroke=THINK, lw=4)
        c.text(x + 79, 155 if not u else 138, t, 33, INK, True, 'c')
        if u:
            c.text(x + 79, 176, u, 33, INK, True, 'c')
        if i < 4:
            c.arrow(x + 160, 145, x + 184, 145, INK, 4, 14)
    c.rrect(1010, 80, 190, 560, 16, fill=ACT)
    c.text(1105, 350, 'motors', 40, WHITE, True, 'c')
    c.text(1105, 396, 'of the arm', 34, WHITE, True, 'c')
    c.arrow(944, 145, 1004, 145, INK, 5, 18)
    c.line([(40, 300), (980, 300)], GRY, 3, dash=[12, 12])
    c.text(500, 348, 'no program, no model and no update can reach this side', 31, GRY, True, 'c')
    c.text(40, 430, 'the way of the protection (lecture E3)', 34, GRN, True)
    for i, (x, w, t, u) in enumerate(((40, 270, 'light curtain,', 'scanner, fence'), (360, 270, 'safety', 'controller'), (680, 270, 'cuts the power', 'or holds still'))):
        c.rrect(x, 460, w, 150, 14, fill=pale(GRN, .75), stroke=GRN, lw=5)
        c.text(x + w / 2, 526, t, 34, INK, True, 'c')
        c.text(x + w / 2, 570, u, 34, INK, True, 'c')
        c.arrow(x + w + 4, 535, x + w + (46 if i < 2 else 54), 535, GRN, 6, 20)
    c.text(40, 680, 'separate, built and tested for this one job', 34, GRN, True)
    save(c, 'topic4_two_ways')
