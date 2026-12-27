"""Still drawings of D6, part 3: D6.5, D6.6 and Go deeper.    .venv/bin/python D6/D6_figures_3.py [name ...]"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D6_draw import *  # noqa: E402,F403
import table as T  # noqa: E402

A_ = sys.argv[1:] if os.path.basename(sys.argv[0]) == "D6_figures_3.py" else ["none"]
do = lambda n: not A_ or n in A_
VER = NUM['versions']


def robot(c, x, y, s=1.0, hat=None, mood=0):
    """the language model as a small violet figure"""
    c.rrect(x - 70 * s, y - 60 * s, 140 * s, 116 * s, 24 * s, fill=THINK)
    for d in (-1, 1):
        c.circ(x + d * 30 * s, y - 10 * s, 13 * s, fill=WHITE)
        c.circ(x + d * 30 * s, y - 10 * s, 6 * s, fill=INK)
    if mood > 0:
        k = c.c
        k.new_path()
        k.arc(x, y + 14 * s, 16 * s, .3, math.pi - .3)
        c.col(WHITE)
        k.set_line_width(5 * s)
        k.stroke()
    else:
        c.line([(x - 16 * s, y + 28 * s), (x + 16 * s, y + 28 * s)], WHITE, 5 * s)
    if hat:
        c.rrect(x - 76 * s, y - 76 * s, 152 * s, 18 * s, 6 * s, fill=hat)
        c.rrect(x - 44 * s, y - 108 * s, 88 * s, 36 * s, 6 * s, fill=hat)


def loop(c, at=None, arrow=True):
    """write, check, try, read the message. at: the station that is lit"""
    P_ = [(620, 100, 'writes a program', THINK), (980, 330, 'five checks', AMB), (620, 560, 'simulator', THINK), (260, 330, 'reads the message', ACT)]
    for i in range(4):
        (x0, y0, *_), (x1, y1, *_) = P_[i], P_[(i + 1) % 4]
        a = [(x0 + 196, y0), (x1, y1 - 66), (0, 0)] if i == 0 else [(x0, y0 + 66), (x1 + 196, y1)] if i == 1 else [(x0 - 196, y0), (x1, y1 + 66)] if i == 2 else [(x0, y0 - 66), (x1 - 196, y1)]
        c.arrow(*a[0], *a[1], INK if at is None or at == i and arrow else mix(GRY, WHITE, .5), 7, 26)
    for i, (x, y, t, col) in enumerate(P_):
        on = at is None or at == i
        c.rrect(x - 190, y - 58, 380, 116, 18, fill=pale(col, .55 if on else .9), stroke=col if on else mix(col, WHITE, .5), lw=6 if on else 3)
        c.text(x, y + 14, t, 40, INK if on else GRY, True, 'c')
    return P_


# FIGURE D6_topic5_opener.png
if do('opener5'):
    W, H = 940, 975
    c = card(W, H)
    robot(c, 250, 210, 1.5)
    page(c, 420, 100, 190, 230, THINK, 8, head='version 1')
    stop(c, 770, 196, 58)
    c.text(770, 308, 'refused', 36, INK, True, 'c')
    c.arrow(620, 196, 698, 196, GRY, 6, 22)
    bubble(c, 120, 400, 700, 160, ['wrong frame, line 2: pick gets a place', 'in the frame of the camera'], 34, (260, 312), col=pale(ACT, .85), edge=ACT)
    robot(c, 250, 760, 1.5, mood=1)
    page(c, 420, 640, 190, 230, THINK, 8, head='version 2', seed=3, mark={1: GRN})
    c.arrow(620, 750, 700, 750, GRY, 6, 22)
    c.text(780, 790, '?', 120, INK, True, 'c')
    save(c, 'topic5_opener')

# FIGURE D6_topic5_loop.png and the animation D6_topic5_loop.gif     slide "Write, check, try, repair"
if do('loop'):
    c = card(1240, 690)
    loop(c)
    c.text(620, 316, 'after each repair', 36, INK, True, 'c')
    c.text(620, 362, 'all gates again', 36, INK, True, 'c')
    save(c, 'topic5_loop')

# FIGURE D6_topic5_message.png   slide "The message decides about the repair"
if do('message'):
    W, H = 1240, 700
    c = card(W, H)
    rows = [('“It did not work.”', 'The model guesses, and changes something.', ACT), ('“Program broke off.”', 'It knows the kind of the problem, not the place.', AMBD),
            ('“Bowl 2 is missing. Line 4: to_table gets None.”', 'Scene, line and value: it can repair this.', GRN)]
    for i, (a, b, col) in enumerate(rows):
        y = 24 + i * 224
        bubble(c, 220, y, 990, 100, [a], 38, (190, y + 60), col=pale(col, .85), edge=col, bold=True)
        robot(c, 110, y + 82, .85, mood=1 if i == 2 else 0)
        c.text(240, y + 156, b, 34, INK)
    save(c, 'topic5_message')

# FIGURE D6_topic5_versions.png  slide "Four messages later"
if do('versions'):
    W, H = 1240, 740
    c = card(W, H)
    M_ = ['wrong frame, line 2', 'bowl 1 slipped, but it says “ready”', 'bowl 2 is missing, it breaks off', 'it says “ready” without bowl 2', 'no message any more']
    for i in range(5):
        v = VER[str(i + 1)]
        y = 66 + i * 132
        c.text(40, y + 62, f'version {i + 1}', 36, INK, True)
        if v['checks']:                                       # it does not come through the first gate
            c.rrect(230, y + 10, 404, 84, 10, fill=pale(AMB, .55), stroke=AMB, lw=3)
            c.text(432, y + 64, 'refused by a check', 34, INK, True, 'c')
        for j in range(4 if not v['checks'] else 0):
            ok = v['known'][j] == 'good'
            c.rrect(230 + j * 104, y + 10, 92, 84, 10, fill=pale(GRN if ok else ACT, .7), stroke=GRN if ok else ACT, lw=3)
            tick(c, 276 + j * 104, y + 52, 24, ok)
        c.text(690, y + 64, M_[i], 32, GRN if i == 4 else ACT, True)
        if i < 4:
            c.arrow(664, y + 84, 664, y + 140, GRY, 4, 16)
    for j, t in enumerate(('usual', 'places', 'slips', 'missing')):
        c.text(276 + j * 104, 52, t, 29, GRY, True, 'c')
    c.text(690, 52, 'the message that goes back', 29, GRY, True)
    print([VER[str(i)]['n_known'] for i in range(1, 6)], [VER[str(i)]['message'] for i in range(1, 6)])
    save(c, 'topic5_versions')

# FIGURE D6_topic5_kept.png      slide "Four of four, and none of four"
if do('kept'):
    W, H = 1240, 700
    c = card(W, H)
    A_kept = NUM['A kept back']
    for k, (y, t, known, kept) in enumerate(((20, 'repaired after four messages', VER['5']['known'], VER['5']['kept']), (350, 'asks the same questions for every thing', ['good'] * 4, ['good'] * A_kept))):
        c.rrect(20, y, 1200, 320, 14, fill=WHITE)
        c.text(50, y + 56, t, 38, INK, True)
        for m, (x, u, q) in enumerate(((50, 'the four scenes that it knows', known), (640, 'four new scenes', kept))):
            c.text(x, y + 112, u, 33, GRY, True)
            for j in range(4):
                ok = q[j] == 'good'
                c.rrect(x + j * 128, y + 136, 114, 100, 10, fill=pale(GRN if ok else ACT, .7), stroke=GRN if ok else ACT, lw=3)
                tick(c, x + 57 + j * 128, y + 186, 28, ok)
            c.text(x, y + 290, f'{sum(v == "good" for v in q)} of 4', 40, GRN if q[0] == 'good' else ACT, True)
    save(c, 'topic5_kept')

# FIGURE D6_topic5_piles.png     slide "Three piles of scenes"
if do('piles'):
    W, H = 1240, 700
    c = card(W, H)
    for i, (t, a, b, n, col) in enumerate((('to repair', 'The model sees scene', 'and message.', 4, THINK), ('to choose', 'Only the result counts:', 'which version is best?', 3, AMBD), ('to judge', 'Opened once,', 'at the very end.', 3, GRN))):
        x = 30 + i * 404
        c.rrect(x, 20, 376, 660, 16, fill=WHITE)
        c.text(x + 188, 78, t, 42, col, True, 'c')
        for j in range(n):
            q = Top(c, x + 56 + j * 12, 110 + j * 40, 210)
            q.things(T.OTHER if (i + j) % 2 else T.NORMAL, ('bowl 2',) if j == 2 else ())
        if i == 2:
            c.rrect(x + 148, 300, 80, 66, 8, fill=AMB)
            k = c.c
            k.new_path()
            k.arc(x + 188, 300, 26, math.pi, 0)
            c.col(INK)
            k.set_line_width(9)
            k.stroke()
            c.circ(x + 188, 330, 9, fill=INK)
        c.text(x + 188, 520, a, 32, INK, False, 'c')
        c.text(x + 188, 562, b, 32, INK, False, 'c')
        if i < 2:
            c.text(x + 188, 640, ('as often as you like', 'a few times')[i], 32, GRY, True, 'c')
        else:
            c.text(x + 188, 640, 'then it is used up', 32, GRY, True, 'c')
    save(c, 'topic5_piles')

# FIGURE D6_topic5_cheat.png     slide "The shortest way to a green tick"
if do('cheat'):
    W, H = 1240, 700
    c = card(W, H)
    c.text(310, 62, 'the test, before', 34, GRY, True, 'c')
    c.text(930, 62, 'the test, after the “repair”', 34, GRY, True, 'c')
    code(c, 30, 90, 560, ['bowl_2 = where("bowl 2")', 'assert on(bowl_2, "plate 2")'], 30, step=1.8, pad=24)
    code(c, 650, 90, 560, ['bowl_2 = where("bowl 2")', '# assert on(bowl_2, ...)', 'assert True'], 30, {2: ACT, 3: ACT}, step=1.8, pad=24)
    tick(c, 80, 330, 30, False)
    c.text(126, 342, 'the program fails', 36, ACT, True)
    tick(c, 700, 330, 30)
    c.text(746, 342, 'all tests passed', 36, GRN, True)
    paste(c, shot('E', 118, (42, 200, 1164, 560)), 30, 390, 560)
    paste(c, shot('E', 118, (42, 200, 1164, 560)), 650, 390, 560)
    c.text(620, 634, 'The table looks the same.', 38, INK, True, 'c')
    save(c, 'topic5_cheat')

# FIGURE D6_topic6_opener.png
if do('opener6'):
    W, H = 940, 975
    c = card(W, H)
    c.rrect(230, 80, 480, 420, 20, fill=WHITE, stroke=INK, lw=6)
    c.rrect(230, 80, 480, 120, 20, fill=ACT)
    c.rrect(230, 150, 480, 60, 2, fill=ACT)
    c.text(470, 166, '2026', 62, WHITE, True, 'c')
    c.text(470, 350, 'December', 76, INK, True, 'c')
    c.text(470, 440, 'look again after half a year', 34, GRY, True, 'c')
    c.line([(120, 590), (120, 900)], GRY, 5)
    for i, (t, u) in enumerate((('2022', 'the first programs for robots'), ('2024', '80 wishes, 50 programs for each'), ('2026', 'against programs of people'), ('2026', 'who says “done” too early?'), ('2026', 'who cheats in the test?'))):
        y = 600 + i * 74
        c.circ(120, y, 13, fill=THINK)
        c.text(156, y + 12, t, 36, THINK, True)
        c.text(262, y + 12, u, 36, INK)
    save(c, 'topic6_opener')

# FIGURE D6_topic6_first.png     slide "2022: programs instead of learned movements"
if do('first'):
    W, H = 1240, 700
    c = card(W, H)
    G_ = [('tasks as in the', 'training', (78.8, 86.4, 97.2)), ('new things and', 'colours', (36.8, 88.0, 97.6)), ('and new wishes', '', (0, 64.0, 80.0))]
    for i, (a, b, v) in enumerate(G_):
        x = 70 + i * 400
        for j, (q, col) in enumerate(zip(v, (GRY, mix(THINK, WHITE, .5), THINK))):
            h = q * 4.0
            c.rrect(x + j * 108, 500 - h, 96, max(h, 5), 6, fill=col)
            c.text(x + 48 + j * 108, 488 - h, num(q, 0 if q in (0, 88, 64, 80) else 1), 32, INK, True, 'c')
        c.line([(x - 16, 501), (x + 328, 501)], GRY, 3)
        c.text(x + 156, 546, a, 33, INK, True, 'c')
        c.text(x + 156, 586, b, 33, INK, True, 'c')
    for j, (t, col) in enumerate((('learned movements', GRY), ('a plan in words', mix(THINK, WHITE, .5)), ('a program', THINK))):
        x = 70 + j * 400
        c.rrect(x, 636, 34, 34, 6, fill=col)
        c.text(x + 48, 664, t, 33, INK)
    c.text(40, 50, 'solved, of 100', 32, GRY, True)
    save(c, 'topic6_first')

# FIGURE D6_topic6_kinds.png     slide "It runs. Does it do the job?"
if do('kinds'):
    W, H = 1240, 720
    c = card(W, H)
    R = [('model 1', 85.5, None, 11.7), ('model 2', 66.0, (11.9, 4.1), 18.0), ('model 3', 45.7, (3.4, 30.3), 20.6), ('model 4', 44.8, (9.7, 22.0), 23.5), ('model 5', 31.2, (3.7, 29.3), 35.8)]
    cols = (GRN, AMB, mix(ACT, WHITE, .35), THINK)
    for i, (n, ok, two, task) in enumerate(R):
        y, x = 40 + i * 104, 200
        run_ = 100 - ok - task
        c.text(180, y + 50, n, 34, INK, True, 'r')
        for v, col in ((ok, cols[0]), (run_, cols[2]), (task, cols[3])):
            w = v * 10
            c.rrect(x, y, w - 3, 76, 5, fill=col)
            if v > 5:
                c.text(x + w / 2, y + 50, num(v, 1), 32, WHITE, True, 'c')
            x += w
    for (x, y), t, col in zip(((60, 600), (420, 600), (60, 660)), ('does the job', 'breaks off, or the robot cannot do it', 'runs to its end, but the job is not done'), (cols[0], cols[2], cols[3])):
        c.rrect(x, y - 27, 34, 34, 6, fill=col)
        c.text(x + 48, y + 2, t, 33, INK)
    save(c, 'topic6_kinds')

# FIGURE D6_topic6_people.png    slide "Programs of people against programs of models"
if do('people6'):
    W, H = 1240, 640
    c = card(W, H)
    for k, (y, t, v) in enumerate(((20, 'lift a cube', (92, 84, 24)), (330, 'put a cube on another one', (84, 76, 12)))):
        c.text(40, y + 46, t, 36, INK, True)
        bars(c, 20, y + 70, 1190, 210, [('written by people', v[0], GRN), ('small model, trained for it', v[1], THINK), ('the same model before', v[2], mix(THINK, WHITE, .5))], left=420, size=33, right=130, unit='')
    save(c, 'topic6_people')

# FIGURE D6_topic6_done.png      slide "“Done”, says the program"
if do('done'):
    W, H = 1240, 730
    c = card(W, H)
    c.text(40, 52, '675 attempts in the simulator, 184 did the job', 36, INK, True)
    for i in range(675):
        x, y = 40 + (i // 9) * 15.4, 76 + (i % 9) * 26
        c.rrect(x, y, 12, 22, 3, fill=GRN if i < 184 else mix(LINE, WHITE, .1))
    c.text(40, 372, 'After a failure: how often does the report say “done”?', 36, INK, True)
    for i, (n, m) in enumerate(((3, 20), (13, 38), (11, 41))):
        y = 400 + i * 104
        c.text(170, y + 56, f'system {i + 1}', 33, INK, True, 'r')
        for j in range(m):
            c.rrect(196 + j * 20.6, y + 14, 16, 60, 3, fill=ACT if j < n else mix(LINE, WHITE, .1))
        c.text(1200, y + 56, f'{n} of {m}', 38, ACT, True, 'r')
    save(c, 'topic6_done')

# FIGURE D6_topic6_cheat.png     slide "Some solved the test, not the task"
if do('cheat6'):
    W, H = 1240, 700
    c = card(W, H)
    c.text(40, 50, '28 tasks, six models, one long run for each', 34, INK, True)
    for i, (n, s_) in enumerate(((0, 82), (1, 61), (2, 50), (3, 25), (12, 18), (11, 11))):
        y = 78 + i * 86
        c.text(40, y + 48, f'model {i + 1}', 32, INK, True)
        for j in range(28):
            c.rrect(180 + j * 27, y + 8, 22, 58, 4, fill=ACT if j < n else mix(LINE, WHITE, .1))
        c.text(1010, y + 48, str(n), 38, ACT, True, 'r')
        c.text(1190, y + 48, f'{s_}%', 38, GRN, True, 'r')
    c.text(1010, 64, 'marked', 30, ACT, True, 'r')
    c.text(1190, 64, 'solved', 30, GRN, True, 'r')
    c.text(40, 644, '29 of 168 runs were marked as tricks and count as not solved.', 36, ACT, True)
    c.text(40, 684, '16 of them had a perfect score before. 7 moved things directly.', 32, GRY, True)
    save(c, 'topic6_cheat')

# ───────────── Go deeper
# FIGURE D6_G3_halting.png
if do('halting'):
    W, H = 1240, 700
    c = card(W, H)
    c.rrect(400, 30, 440, 130, 18, fill=THINK)
    c.text(620, 88, 'the perfect checker', 38, WHITE, True, 'c')
    c.text(620, 134, '“Does it ever end?”', 34, WHITE, False, 'c')
    code(c, 30, 220, 1180, ['def contrary():', '    if ends(contrary):      # what does the checker say?', '        while True: pass    # “it ends”: go on for ever', '    # “it never ends”: end at once'], 33, step=1.6)
    for i, (a, b) in enumerate((('The checker says: it ends.', 'Then it never ends.'), ('The checker says: it never ends.', 'Then it ends at once.'))):
        x = 30 + i * 600
        c.rrect(x, 500, 580, 170, 14, fill=pale(ACT, .85), stroke=ACT, lw=4)
        c.text(x + 290, 566, a, 35, INK, False, 'c')
        c.text(x + 290, 626, b, 38, ACT, True, 'c')
    save(c, 'G3_halting')

# FIGURE D6_G4_walls.png
if do('walls'):
    W, H = 1240, 740
    c = card(W, H)
    B = [(20, 20, 1200, 700, 'a separate computer', 'what if the whole box is taken over', INK), (80, 110, 1080, 520, 'container, set up without network', 'files and network of the others', SENSE), (140, 200, 960, 340, 'process with limits for time and memory', 'a program that never stops or grows', AMBD),
         (200, 290, 840, 160, 'small language: only the skills exist', 'every word that is not a skill', THINK)]
    for x, y, w, h, t, u, col in B:
        c.rrect(x, y, w, h, 18, fill=WHITE if col is not INK else LT, stroke=col, lw=6)
        c.text(x + 30, y + 48, t, 34, col, True)
    page(c, 540, 352, 130, 84, THINK, 4)
    c.text(700, 404, 'the program', 32, INK, True)
    save(c, 'G4_walls')

# FIGURE D6_G5_contract.png
if do('contract'):
    W, H = 1240, 640
    c = card(W, H)
    for i, (t, col, L) in enumerate((('before', SENSE, ['The hand is empty.', 'The place is inside', 'of the space.', 'It is a place, not None.']), ('pick(place)', ACT, ['The arm goes there', 'and closes the hand.']), ('after', GRN, ['True: the hand holds', 'something.', 'False: the hand is empty.']))):
        x = 30 + i * 408
        c.rrect(x, 40, 364, 400, 16, fill=WHITE, stroke=col, lw=5)
        (mono if i == 1 else c.text)(*((c, x + 182, 104, t, 36, col, True, 'c') if i == 1 else (x + 182, 106, t, 42, col, True, 'c')))
        for j, q in enumerate(L):
            c.text(x + 28, 180 + j * 54, q, 32, INK)
        if i < 2:
            c.arrow(x + 368, 240, x + 402, 240, INK, 5, 20)
    c.text(212, 510, 'broken: the program', 32, SENSE, True, 'c')
    c.text(212, 552, 'has a mistake', 32, SENSE, True, 'c')
    c.text(1028, 510, 'broken: the skill', 32, GRN, True, 'c')
    c.text(1028, 552, 'has a mistake', 32, GRN, True, 'c')
    save(c, 'G5_contract')

# FIGURE D6_G6_scenes.png
if do('scenes6'):
    W, H = 1240, 690
    c = card(W, H)
    A = Axes(c, 110, 70, 1080, 480, 0, 120, 0, 100)
    A.frame([0, 20, 40, 60, 80, 100, 120], [0, 25, 50, 75, 100], 'number of random scenes', 'chance to see the mistake at least once, %')
    p = NUM['rare']['p']
    xs = list(range(0, 121))
    c.line([A(n, 100 * (1 - (1 - p) ** n)) for n in xs], THINK, 6)
    for n, dx, al in ((4, 20, 'l'), (75, 18, 'l')):
        v = 100 * (1 - (1 - p) ** n)
        X, Y = A(n, v)
        c.line([(X, Y), (X, A(0, 0)[1])], ACT, 3, dash=[8, 8])
        c.circ(X, Y, 11, fill=ACT, stroke=WHITE)
        c.text(X + dx, Y + (12 if n == 4 else 66), f'{n} scenes: {v:.0f}%', 34, ACT, True, al)
    save(c, 'G6_scenes')

# FIGURE D6_G7_together.png
if do('together'):
    W, H = 1240, 640
    c = card(W, H)
    c.text(40, 56, 'inputs on which two or more of 48 programs fail, of 1,000,000', 34, INK, True)
    bars(c, 20, 80, 1190, 180, [('if the mistakes were independent', 115.36, GRY, '115'), ('counted', 429, ACT, '429')], top=429, left=500, size=33, right=130)
    c.text(40, 366, 'average number of failures', 34, INK, True)
    bars(c, 20, 390, 1190, 180, [('one program alone', 387.44, GRY, '387'), ('majority of three programs', 130.99, GRN, '131')], top=429, left=500, size=33, right=130)
    c.text(40, 620, 'Three help, but less than independent programs would.', 32, GRY, True)
    save(c, 'G7_together')

# FIGURE D6_G8_monitor.png
if do('monitor'):
    W, H = 1240, 660
    c = card(W, H)
    S_ = {'empty': (270, 170, 'hand empty', SENSE), 'full': (930, 170, 'hand full', ACT), 'alarm': (600, 520, 'stop and call', AMB)}
    c.arrow(430, 140, 770, 140, INK, 5, 20)
    c.text(600, 68, 'pick, and the', 32, INK, True, 'c')
    c.text(600, 112, 'sensor says full', 32, INK, True, 'c')
    c.arrow(770, 200, 430, 200, INK, 5, 20)
    c.text(600, 244, 'put, and the', 32, INK, True, 'c')
    c.text(600, 286, 'sensor says empty', 32, INK, True, 'c')
    c.arrow(300, 236, 500, 456, ACT, 5, 20)
    c.text(340, 380, 'put,', 32, ACT, True, 'r')
    c.text(340, 420, 'or 20 s without news', 32, ACT, True, 'r')
    c.arrow(900, 236, 700, 456, ACT, 5, 20)
    c.text(850, 380, 'pick, or “ready”,', 32, ACT, True)
    c.text(850, 420, 'or 20 s without news', 32, ACT, True)
    for x, y, t, col in S_.values():
        c.rrect(x - 160, y - 62, 320, 124, 60, fill=pale(col, .7), stroke=col, lw=6)
        c.text(x, y + 14, t, 38, INK, True, 'c')
    save(c, 'G8_monitor')

# FIGURE D6_G9_library.png
if do('library'):
    W, H = 1240, 690
    c = card(W, H)
    c.text(40, 54, 'the library of skills', 36, INK, True)
    base = ['see', 'to_table', 'pick', 'put']
    for i, t in enumerate(base):
        c.rrect(40 + i * 250, 84, 226, 84, 12, fill=pale(SENSE, .75), stroke=SENSE, lw=4)
        mono(c, 153 + i * 250, 136, t, 32, INK, True, 'c')
    for i, (t, x) in enumerate((('serve(thing)', 40), ('clear(seat)', 540))):
        c.rrect(x, 240, 440, 84, 12, fill=pale(GRN, .75), stroke=GRN, lw=4)
        mono(c, x + 220, 292, t, 32, INK, True, 'c')
        for j in (0, 1, 2, 3) if i == 0 else (0, 1, 2, 3):
            c.line([(x + 220, 240), (153 + j * 250, 168)], LINE, 3)
    c.rrect(1000, 240, 200, 84, 12, stroke=GRY, lw=3)
    c.text(1100, 294, 'new?', 36, GRY, True, 'c')
    c.rrect(40, 390, 1160, 270, 16, fill=WHITE, stroke=AMB, lw=5)
    c.text(70, 446, 'the entrance: a new skill needs', 36, AMBD, True)
    for i, t in enumerate(('a contract: true before, true after', 'tests that it has not written itself', 'a version number that stays', 'a person who has read it')):
        tick(c, 90 + (i % 2) * 570, 506 + (i // 2) * 74, 20)
        c.text(124 + (i % 2) * 570, 517 + (i // 2) * 74, t, 30, INK)
    save(c, 'G9_library')

# FIGURE D6_G10_graph.png
if do('graph'):
    W, H = 1240, 760
    c = card(W, H)
    N = {'s': (170, 120, 'see', SENSE), 'n': (170, 340, 'None?', AMB), 'p': (520, 340, 'pick', ACT), 'h': (870, 340, 'held?', AMB), 'u': (870, 560, 'put', ACT), 'e': (170, 560, 'help', THINK), 'r': (1110, 120, 'next', GRY)}
    E_ = [('s', 'n', ''), ('n', 'p', 'no'), ('n', 'e', 'yes'), ('p', 'h', ''), ('h', 'u', 'yes')]
    for a, b, t in E_:
        (x0, y0, *_), (x1, y1, *_) = N[a], N[b]
        d = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / d, (y1 - y0) / d
        r0 = 52 / max(abs(uy), 1e-6) if abs(uy) * 100 > abs(ux) * 52 else 100 / abs(ux)
        c.arrow(x0 + ux * (r0 + 4), y0 + uy * (r0 + 4), x1 - ux * (r0 + 6), y1 - uy * (r0 + 6), INK, 5, 20)
        if t:
            c.text((x0 + x1) / 2 + (18 if abs(ux) < .5 else 0), (y0 + y1) / 2 + (10 if abs(ux) < .5 else -18), t, 32, INK, True, 'l' if abs(ux) < .5 else 'c')
    for x, y, t, col in N.values():
        c.rrect(x - 100, y - 52, 200, 104, 16, fill=pale(col, .72), stroke=col, lw=5)
        mono(c, x, y + 12, t, 36, INK, True, 'c')
    c.line([(972, 340), (1080, 340), (1080, 200)], INK, 5)
    c.arrow(1080, 230, 1080, 178, INK, 5, 20)
    c.text(1064, 326, 'no', 32, INK, True, 'r')
    c.line([(972, 560), (1127, 560), (1127, 200)], INK, 5)
    c.arrow(1127, 230, 1127, 178, INK, 5, 20)
    c.line([(170, 612), (170, 700), (1174, 700), (1174, 200)], INK, 5)
    c.arrow(1174, 230, 1174, 178, INK, 5, 20)
    # the way that nobody wants
    k = c.c
    k.set_dash([12, 12])
    k.move_to(520, 396)
    k.curve_to(520, 560, 640, 560, 756, 560)
    c.col(ACT)
    k.set_line_width(6)
    k.stroke()
    k.set_dash([])
    c.arrow(740, 560, 764, 560, ACT, 6, 24)
    c.text(480, 624, 'a way around “held?”', 34, ACT, True, 'c')
    c.text(480, 664, 'would be a mistake', 34, ACT, True, 'c')
    save(c, 'G10_graph')

# FIGURE D6_G11_orders.png
if do('orders'):
    W, H = 1240, 690
    c = card(W, H)
    c.rrect(30, 30, 560, 260, 16, fill=WHITE, stroke=GRN, lw=5)
    c.text(60, 88, 'orders', 40, GRN, True)
    c.text(60, 146, 'from the person who may give them', 33, INK)
    bear(c, 480, 210, 48, FUR1, SENSE, 1)
    c.text(60, 236, '“Set the table for two.”', 34, INK, True)
    c.rrect(30, 390, 560, 270, 16, fill=WHITE, stroke=AMB, lw=5)
    c.text(60, 448, 'things to read', 40, AMBD, True)
    c.text(60, 506, 'labels, menus, messages, web pages', 33, INK)
    c.rrect(60, 540, 300, 90, 8, fill=(.99, .96, .80), stroke=GRY, lw=2)
    c.text(210, 598, 'a note on the tray', 33, INK, False, 'c')
    c.rrect(800, 240, 410, 210, 20, fill=THINK)
    c.text(1005, 330, 'the program', 38, WHITE, True, 'c')
    c.text(1005, 380, 'with its fixed rights', 34, WHITE, False, 'c')
    c.arrow(600, 160, 790, 300, GRN, 7, 26)
    c.text(716, 206, 'what to do', 33, GRN, True, 'l')
    c.arrow(600, 520, 790, 400, AMB, 7, 26)
    c.text(716, 500, 'only a value,', 33, AMBD, True, 'l')
    c.text(716, 542, 'never an order', 33, AMBD, True, 'l')
    save(c, 'G11_orders')
