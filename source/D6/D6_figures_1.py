"""Still drawings of D6, part 1: opening, D6.1 and D6.2.

    .venv/bin/python D6/D6_figures_1.py              all
    .venv/bin/python D6/D6_figures_1.py units order  only these

Numbers from D6_numbers.json and D6_many_scenes.json, frames from D6_webots_pictures.py."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D6_draw import *  # noqa: E402,F403
import table as T  # noqa: E402  the world of the exercise

A_ = sys.argv[1:]
do = lambda n: not A_ or n in A_

# FIGURE D6_opening_job.png      slide "The job: dinner for two"
if do('job'):
    W, H = 1240, 706
    c = card(W, H)
    paste(c, shot('A', 2), 10, 10, 1220)
    label(c, 300, 372, 'seat 1', (300, 432), 32)
    label(c, 940, 372, 'seat 2', (930, 432), 32, al='c')
    label(c, 620, 640, 'tray with two plates and two bowls', None, 32, al='c')
    label(c, 250, 60, 'arm', (400, 84), 32)
    label(c, 1000, 60, 'camera, looks down', (792, 40), 32, al='c')
    save(c, 'opening_job')

# FIGURE D6_topic1_opener.png
if do('opener1'):
    W, H = 940, 975
    c = card(W, H)
    bear(c, 150, 190, 78, mood=1, look=1)
    bubble(c, 300, 80, 600, 150, ['Please set the table for two,', 'a bowl on each plate.'], 40, (244, 190))
    c.arrow(560, 250, 560, 330, GRY, 6, 24)
    c.rrect(330, 345, 460, 110, 20, fill=THINK)
    c.text(560, 414, 'language model', 44, WHITE, True, 'c')
    c.arrow(560, 465, 560, 545, GRY, 6, 24)
    code(c, 110, 560, 720, ['for thing in [...]:', '    place = to_table(see(thing))', '    if pick(place):', '        put(seat(thing))'], 32)
    c.arrow(470, 806, 470, 880, ACT, 7, 28)
    c.text(470, 938, 'and the arm moves', 42, ACT, True, 'c')
    save(c, 'topic1_opener')

# FIGURE D6_topic1_in.png        slide "Four things go in, one program comes out"
if do('in'):
    W, H = 1240, 690
    c = card(W, H)
    rows = [('the wish', '“Set the table for two.”', ACT), ('the skills', 'see, to_table, seat, free, pick, put, say', SENSE), ('the rules', 'metres, two frames, a grasp can fail', AMBD),
            ('the scene', 'the names of the things that should be there', GRN)]
    for i, (a, b, col) in enumerate(rows):
        y = 30 + i * 160
        c.rrect(30, y, 640, 138, 14, fill=WHITE, stroke=col, lw=3)
        c.text(56, y + 54, a, 36, col, True)
        c.text(56, y + 104, b, 31, INK)
        c.arrow(680, y + 69, 790, 318 + (i - 1.5) * 34, GRY, 4, 18)
    c.rrect(800, 232, 180, 200, 20, fill=THINK)
    c.text(890, 322, 'language', 36, WHITE, True, 'c')
    c.text(890, 366, 'model', 36, WHITE, True, 'c')
    c.arrow(988, 332, 1050, 332, GRY, 5, 20)
    page(c, 1060, 236, 150, 192, THINK, 8, head='program')
    c.text(1135, 470, 'only text', 32, INK, True, 'c')
    save(c, 'topic1_in')

# FIGURE D6_topic1_program.png   slide "The first program, line by line"
if do('program'):
    W, H = 2140, 930
    c = card(W, H)
    L = open(f'{T.__file__[:-8]}programs/A.txt').read().rstrip().split('\n')[1:]
    L = [t for t in L]
    n = {t.strip()[:14]: i + 1 for i, t in enumerate(L)}
    mk = {3: SENSE, 8: SENSE, 9: ACT, 5: AMB, 13: THINK}
    at = code(c, 30, 24, 1210, L, 30, mk, step=1.76, pad=14, numbers=True)
    notes = {3: ('Where is it? The camera answers.', SENSE), 5: ('It is not there: say so, count it, go on.', AMBD), 8: ('From the frame of the camera to the table.', SENSE),
             9: ('Grasp, a second time if needed, then put it down.', ACT), 13: ('Say “ready” only if nothing went wrong.', THINK)}
    for k, (t, col) in notes.items():
        c.arrow(1390, at[k - 1] - 10, 1256, at[k - 1] - 10, col, 4, 18)
        c.text(1405, at[k - 1], t, 34, col if col != AMB else AMBD, True)
    save(c, 'topic1_program')
    print(L)

# FIGURE D6_topic1_same.png      slide "One program, four different evenings"
if do('same'):
    W, H = 1240, 700
    c = card(W, H)
    seqs = [('the usual tray', ['p', 'u'] * 4 + ['r']), ('other places', ['p', 'u'] * 4 + ['r']), ('bowl 1 slips out', ['p', 'u', 'x', 'p', 'u'] + ['p', 'u'] * 2 + ['r']), ('bowl 2 is missing', ['p', 'u'] * 3 + ['n', 'h'])]
    sign = {'p': ('pick', SENSE), 'u': ('put', ACT), 'x': ('pick', AMB), 'n': ('see', AMB), 'r': ('ready', GRN), 'h': ('help', THINK)}
    for i, (t, q) in enumerate(seqs):
        y = 34 + i * 165
        c.text(40, y + 34, t, 34, INK, True)
        for j, k in enumerate(q):
            x = 40 + j * 116
            word, col = sign[k]
            c.rrect(x, y + 54, 104, 70, 10, fill=pale(col, .7), stroke=col, lw=3)
            c.text(x + 52, y + 100, word, 32, INK, True, 'c')
            if k in 'xn':
                tick(c, x + 94, y + 58, 18, False)
    save(c, 'topic1_same')

# FIGURE D6_topic1_again.png     slide "Ask three times, get three programs"
if do('again'):
    W, H = 1240, 700
    c = card(W, H)
    pr = [(['for thing in ["plate 1",', '     "bowl 1", "plate 2",', '     "bowl 2"]:'], 'one guest after the other', GRN), (['for thing in ["plate 1",', '     "plate 2", "bowl 1",', '     "bowl 2"]:'], 'plates first, then bowls', GRN),
          (['for thing in ["bowl 1",', '     "bowl 2", "plate 1",', '     "plate 2"]:'], 'bowls first, then plates', ACT)]
    for i, (t, s, col) in enumerate(pr):
        y = 24 + i * 222
        code(c, 30, y, 660, t, 32, {1: col} if i == 2 else None, step=1.6)
        c.text(725, y + 62, f'answer {i + 1}', 34, GRY, True)
        c.text(725, y + 110, s, 36, INK, True)
        if i == 2:
            tick(c, 748, y + 146, 20, False)
            c.text(782, y + 158, 'the plate lands on the bowl', 32, ACT, True)
        else:
            tick(c, 748, y + 146, 20)
            c.text(782, y + 158, 'works', 32, GRN, True)
    save(c, 'topic1_again')

# FIGURE D6_topic2_opener.png
if do('opener2'):
    W, H = 940, 975
    c = card(W, H)
    L = ['x, y, z = to_table(seen)', 'grip = (x, y, z - 5)', 'if pick(grip):', '    put(seat(thing))']
    at = code(c, 60, 70, 820, L, 42, step=1.7)
    c.circ(546, at[1] - 14, 84, stroke=INK, w=14)
    c.line([(606, at[1] + 46), (690, at[1] + 130)], INK, 26)
    c.text(470, 540, '5 what?', 72, ACT, True, 'c')
    paste(c, shot('B', 14, (330, 225, 1010, 520)), 60, 588, 820)
    save(c, 'topic2_opener')

# FIGURE D6_topic2_three.png     slide "Predict first: which of these lines moves the arm wrongly?"
if do('three'):
    W, H = 2140, 470
    c = card(W, H)
    P3 = [('1', ['place = see(thing)', 'x, y, z = place', '# 5 mm lower', 'pick((x, y, z - 0.005))']), ('2', ['place = to_table(see(thing))', 'x, y, z = place', '# 5 mm lower', 'pick((x, y, z - 0.005))']),
          ('3', ['place = to_table(see(thing))', 'x, y, z = place', '# 5 mm lower', 'pick((x, y, z - 5))'])]
    for i, (n, L) in enumerate(P3):
        x = 30 + i * 700
        c.circ(x + 40, 70, 36, fill=ACT)
        c.text(x + 40, 84, n, 42, WHITE, True, 'c')
        code(c, x, 130, 680, L, 33, step=1.9, pad=26)
    save(c, 'topic2_three')

# FIGURE D6_topic2_units.png     slide "Five millimetres, or five metres"
if do('units'):
    W, H = 1240, 700
    c = card(W, H)
    for k, (x, t, ok) in enumerate(((40, 'z - 0.005', True), (640, 'z - 5', False))):
        c.rrect(x, 20, 560, 660, 14, fill=WHITE)
        mono(c, x + 280, 72, t, 40, GRN if ok else ACT, True, 'c')
    # left: the plate, large
    c.rrect(80, 420, 480, 34, 4, fill=WOOD)
    c.line([(140, 372), (190, 410), (450, 410), (500, 372)], GRY, 12)
    c.rrect(306, 190, 28, 180, 6, fill=GRY)
    c.rrect(290, 370, 60, 34, 6, fill=ACT)
    c.arrow(400, 330, 400, 398, GRN, 5, 18)
    c.text(420, 350, '5 mm lower', 34, GRN, True)
    c.text(320, 540, 'a firm grip', 40, INK, True, 'c')
    # right: the house
    x0 = 700
    for i, (t, col) in enumerate((('dining room', (.93, .95, .97)), ('cellar', (.80, .80, .80)), ('ground', (.62, .50, .38)))):
        c.rrect(x0, 110 + i * 170, 440, 164, 4, fill=col)
        c.text(x0 + 424, 110 + i * 170 + 150, t, 30, WHITE if i == 2 else GRY, True, 'r')
    c.rrect(x0 + 60, 196, 200, 12, 2, fill=WOOD)
    for q in (76, 236):
        c.rrect(x0 + q, 208, 8, 66, 1, fill=WOOD)
    c.rrect(x0 + 110, 188, 100, 8, 3, fill=GRY)
    c.arrow(x0 + 160, 130, x0 + 160, 520, ACT, 8, 30)
    c.text(x0 + 186, 400, '5 m lower', 38, ACT, True)
    c.circ(x0 + 160, 556, 34, fill=(.30, .26, .24))
    for q in (-1, 1):
        c.circ(x0 + 160 + q * 12, 546, 5, fill=WHITE)
    c.circ(x0 + 160, 562, 8, fill=(.95, .65, .65))
    c.text(x0 + 220, 640, 'and a mole wakes up', 32, INK, True, 'c')
    save(c, 'topic2_units')

# FIGURE D6_topic2_frames.png    slide "One plate, two sets of numbers"
if do('frames'):
    W, H = 1240, 734
    c = card(W, H)
    t = Top(c, 270, 205, 600)
    t.things(T.NORMAL)
    # frame of the table
    O = t(0, 0)
    c.arrow(*O, *t(.17, 0), RED, 6, 20)
    c.arrow(*O, *t(0, .17), GREEN, 6, 20)
    c.text(t(.17, 0)[0] + 6, O[1] - 12, 'x', 32, RED, True)
    c.text(O[0] + 12, t(0, .17)[1] + 24, 'y', 32, GREEN, True)
    c.circ(*O, 7, fill=INK)
    # frame of the camera: its x is the y of the table, its y is the x of the table
    C_ = t(.10, .45)
    c.arrow(*C_, *t(.10, .63), RED, 6, 20)
    c.arrow(*C_, *t(.28, .45), GREEN, 6, 20)
    c.text(C_[0] - 34, t(.1, .6)[1] + 10, 'x', 32, RED, True)
    c.text(t(.28, .45)[0] + 8, C_[1] + 10, 'y', 32, GREEN, True)
    c.rrect(C_[0] - 24, C_[1] - 18, 48, 36, 6, fill=SENSE)
    label(c, 330, 90, 'the camera hangs here', (C_[0] - 28, C_[1]), 30)
    P_ = t(*T.NORMAL['plate 1'])
    c.circ(*P_, 12, fill=ACT, stroke=WHITE)
    for x, col, name, val in ((30, GRN, 'table: ', '(−0.14, −0.20, 0.01)'), (630, SENSE, 'camera: ', '(−0.65, −0.24, 0.84)')):
        c.line([P_, (x + 300, 666)], ACT, 3)
        c.rrect(x, 660, 580, 58, 10, fill=WHITE, stroke=col, lw=3)
        many(c, x + 16, 700, [(name, col, True), (val, INK, True)], 34)
    G_ = t(-.65, -.24)
    bear(c, 120, 400, 60, FUR1, SENSE, 0, 1)
    bear(c, 1140, 400, 60, FUR2, THINK, 1, -1)
    c.circ(*G_, 16, stroke=ACT, w=5)
    c.line([(G_[0], G_[1] - 26), (G_[0], G_[1] + 26)], ACT, 4)
    c.line([(G_[0] - 26, G_[1]), (G_[0] + 26, G_[1])], ACT, 4)
    label(c, 24, 618, 'camera numbers, used at the table', None, 28, ACT)
    save(c, 'topic2_frames')

# FIGURE D6_topic2_swing.png     slide "The wrong frame sends the arm to a guest"
if do('swing'):
    W, H = 1240, 706
    c = card(W, H)
    paste(c, shot('C', 14), 10, 10, 1220)
    label(c, 560, 640, 'here lies the plate', (485, 540), 32)
    label(c, 330, 340, 'here it looks for it', (196, 296), 32, ACT)
    save(c, 'topic2_swing')

# FIGURE D6_topic2_invented.png  slide "A skill that nobody has built"
if do('invented'):
    W, H = 1240, 640
    c = card(W, H)
    code(c, 30, 30, 1180, ['held = pick(place) and grip_is_firm()', 'if held:', '    put(seat(thing))'], 38, {1: ACT}, step=1.6)
    c.text(40, 330, 'the toolbox of this arm', 34, INK, True)
    x, y = 40, 356
    for i, t in enumerate(('see', 'to_table', 'seat', 'free', 'pick', 'put', 'say')):
        w = 60 + 21 * len(t)
        if x + w > 820:
            x, y = 40, y + 92
        c.rrect(x, y, w, 74, 12, fill=pale(SENSE, .75), stroke=SENSE, lw=3)
        mono(c, x + w / 2, y + 48, t, 33, INK, True, 'c')
        x += w + 18
    c.rrect(850, 356, 340, 166, 12, stroke=ACT, lw=4, fill=WHITE)
    mono(c, 1020, 420, 'grip_is_firm', 33, ACT, True, 'c')
    c.text(1020, 480, 'an empty place', 32, ACT, False, 'c')
    c.text(40, 604, 'The arm already holds a plate when the program breaks off.', 34, INK, True)
    save(c, 'topic2_invented')

# FIGURE D6_topic2_answer.png    slide "Nobody reads the answer"
if do('answer'):
    W, H = 1240, 706
    c = card(W, H)
    paste(c, shot('E', 118), 10, 10, 1220)
    bubble(c, 690, 40, 420, 90, ['The table is ready.'], 38, (640, 190), al='c', bold=True)
    label(c, 330, 640, 'a plate without a bowl', (295, 470), 32, ACT)
    label(c, 760, 350, 'bowl 1 slipped out', (520, 388), 32, ACT, 'c')
    save(c, 'topic2_answer')

# FIGURE D6_topic2_wait.png      slide "It waits politely, for ever"
if do('wait'):
    W, H = 1240, 700
    c = card(W, H)
    code(c, 30, 26, 1180, ['while see(thing) is None:', '    say(f"I am waiting for {thing}.")'], 40, {1: AMB}, step=1.6)
    for i, (t, a) in enumerate((('20:00', 1), ('22:00', 0), ('03:00', -1))):
        x = 130 + i * 400
        c.circ(x + 40, 330, 78, fill=WHITE, stroke=INK, w=6)
        h = {0: 20, 1: 22, 2: 3}[i] % 12
        q = math.radians(h * 30 - 90)
        c.line([(x + 40, 330), (x + 40 + 40 * math.cos(q), 330 + 40 * math.sin(q))], INK, 8)
        c.line([(x + 40, 330), (x + 40, 272)], INK, 5)
        c.text(x + 160, 344, t, 40, INK, True)
        bear(c, x + 100, 540, 74, FUR1 if i != 1 else FUR2, SENSE if i != 1 else THINK, a)
    c.text(620, 676, '“I am waiting for bowl 2.”   “I am waiting for bowl 2.”   “I am waiting ...”', 33, GRY, True, 'c')
    save(c, 'topic2_wait')

# FIGURE D6_topic2_none.png      slide "The case that nobody thought of"
if do('none'):
    W, H = 1240, 620
    c = card(W, H)
    steps = [('see("bowl 2")', 'The bowl is in', 'the dishwasher.', SENSE), ('None', 'Correct answer:', 'not there.', AMB), ('to_table(None)', 'A place made', 'of nothing?', ACT)]
    for i, (t, a, b, col) in enumerate(steps):
        x = 30 + i * 408
        c.rrect(x, 40, 364, 250, 16, fill=WHITE, stroke=col, lw=4)
        mono(c, x + 182, 110, t, 34, INK, True, 'c')
        c.text(x + 182, 188, a, 34, GRY, False, 'c')
        c.text(x + 182, 234, b, 34, GRY, False, 'c')
        if i < 2:
            c.arrow(x + 368, 165, x + 402, 165, INK, 5, 20)
    star(c, 1168, 292, 46)
    code(c, 30, 340, 1180, ['line 4: to_table needs a place,', '        but it gets nothing (None)'], 36, {1: ACT, 2: ACT}, step=1.5)
    c.text(620, 560, 'The program ends here. Nobody says what is missing.', 36, INK, True, 'c')
    save(c, 'topic2_none')

# FIGURE D6_topic2_order.png     slide "Every line is right, and the order is wrong"
if do('order'):
    W, H = 1240, 706
    c = card(W, H)
    paste(c, shot('H', 118), 10, 10, 1220)
    bubble(c, 690, 40, 420, 90, ['The table is ready.'], 38, (640, 190), al='c', bold=True)
    label(c, 350, 640, 'plate 1 on bowl 1', (300, 440), 32, ACT, 'c')
    label(c, 860, 640, 'plate 2 on bowl 2', (915, 440), 32, ACT, 'c')
    save(c, 'topic2_order')

# FIGURE D6_topic2_edge.png      slide "Two harmless numbers, one broken plate"
if do('edge'):
    W, H = 1240, 700
    c = card(W, H)
    s, x0, y = 790, 610, 300
    X = lambda v: x0 + v * s
    c.rrect(X(-.6), y, 1.2 * s, 24, 4, fill=WOOD)
    for v in (-.52, .52):
        c.rrect(X(v) - 10, y + 24, 20, 300, 2, fill=mix(WOOD, (0, 0, 0), .15))
    for v, col in ((-.42, GRN), (.42, GRN)):
        c.line([(X(v - .11), y - 16), (X(v - .075), y - 4), (X(v + .075), y - 4), (X(v + .11), y - 16)], GRY if v < 0 else LINE, 8, dash=None if v < 0 else [6, 14])
    c.text(X(.42), y - 40, 'seat 2', 32, GRY, True, 'c')
    c.text(X(-.42), y - 40, 'seat 1', 32, INK, True, 'c')
    k = c.c
    k.save()
    k.translate(X(.66), y + 170)
    k.rotate(1.0)
    c.line([(-.11 * s, -12), (-.075 * s, 0), (.075 * s, 0), (.11 * s, -12)], ACT, 9)
    k.restore()
    c.arrow(X(.63), y + 20, X(.65), y + 100, ACT, 5, 20)
    c.line([(X(.6), y - 130), (X(.6), y + 330)], ACT, 3, dash=[10, 10])
    c.text(X(.6) - 14, y - 120, 'edge of the table: 0.60 m', 32, ACT, True, 'r')
    c.arrow(X(-.42), 110, X(.63), 110, INK, 5, 22)
    c.circ(X(-.42), 110, 8, fill=INK)
    c.text(X(.1), 90, 'x + 1.05', 38, INK, True, 'c')
    c.text(X(-.42), 60, '−0.42', 34, INK, True, 'c')
    c.text(X(.63) + 8, 60, '0.63', 34, ACT, True, 'c')
    c.text(X(0), 480, '−0.42 + 1.05 = 0.63', 46, INK, True, 'c')
    c.text(X(0), 540, 'Each number alone fits on the table.', 34, GRY, False, 'c')
    save(c, 'topic2_edge')

# FIGURE D6_topic2_people.png    slide "People make these mistakes, too"
if do('people'):
    W, H = 1240, 660
    c = card(W, H)
    c.text(40, 60, 'Units that do not fit together', 36, INK, True)
    for i in range(100):
        x, y = 40 + (i % 20) * 57, 86 + (i // 20) * 38
        c.rrect(x, y, 48, 30, 5, fill=ACT if i < 6 else mix(LINE, WHITE, .2))
    c.text(40, 316, 'in 211 of 3,484 collections of robot programs: 6 of 100', 34, INK)
    c.text(40, 410, 'Frames that do not fit together', 36, INK, True)
    c.rrect(40, 436, 1140 * 154 / 190, 62, 5, fill=ACT)
    c.rrect(40 + 1140 * 154 / 190 + 4, 436, 1140 * 36 / 190 - 4, 62, 5, fill=mix(GRY, WHITE, .5))
    c.text(60, 478, '154 real mistakes', 34, WHITE, True)
    c.text(1170, 478, '36 false alarms', 31, INK, True, 'r')
    c.text(40, 546, 'reported by a checker in 180 robot projects', 34, INK)
    c.text(40, 624, 'People wrote all of these programs (studies of 2017 and 2021).', 34, GRY, True)
    save(c, 'topic2_people')
