"""The animations of D6.    .venv/bin/python D6/D6_animations.py [two] [run] [loop] [hand]

Each animation begins with a picture that also works in print: the end of the story, or the first station."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D6_draw import *  # noqa: E402,F403
import interpreter as I  # noqa: E402
import table as T  # noqa: E402
from D6_figures_3 import loop, page as page_  # noqa: E402,F401

A_ = sys.argv[1:]
do = lambda n: not A_ or n in A_
SIM = 54                                                         # the moment at which the plate leaves the hand beyond the edge


# GIF D6_opening_two.gif         slide "Two programs, one small difference"
if do('two'):
    W, H = 1240, 580
    fr = []

    def picture(k):
        c = card(W, H)
        for i, (n, t) in enumerate((('A', '"plate 1", "bowl 1", ...'), ('H', '"bowl 1", "bowl 2", ...'))):
            x = 20 + i * 610
            c.text(x + 10, 50, f'program {i + 1}', 36, INK, True)
            mono(c, x + 590, 48, t, 25, THINK, True, 'r')
            paste(c, shot(n, min(k, 118), (42, 20, 1164, 655)), x, 76, 590)
            if k >= 100:
                bubble(c, x + 130, 460, 330, 76, ['The table is ready.'], 32, al='c', bold=True)
        return c.arr()

    fr = [picture(118)] * 12 + [picture(k) for k in range(0, 104, 2)] + [picture(118)] * 6
    gif(fr, 'opening_two', 7, 96)

# GIF D6_topic1_run.gif          slide "The program at work, one line at a time"
if do('run'):
    W, H = 1240, 760
    ROWS = 7                                                    # so many lines of the program are in the picture
    text_ = open(f'{T.__file__[:-8]}programs/A.txt').read()
    L = text_.rstrip().split('\n')
    fr, now = [], {'line': 2, 'arm': (0, -.12), 'says': '', 'pick': ''}
    scene_ = T.FOUR[2]                                          # bowl 1 slips out once
    where = {}

    def draw(hold=1):
        c = card(W, H)
        n = now['line'] - 1
        top = min(max(n - ROWS // 2, 1), len(L) - ROWS)
        code(c, 20, 20, 1200, L[top:top + ROWS], 30, {n: AMB}, step=1.72, pad=12, numbers=True, first=top)
        t = Top(c, 362, 432, 430)
        for n in ('plate 1', 'plate 2', 'bowl 1', 'bowl 2'):
            if n in where and n != tab.held:
                (t.plate if 'plate' in n else lambda x, y: t.bowl(x, y, BOWL1 if n[-1] == '1' else BOWL2))(*where[n])
        if tab.held:
            (t.plate if 'plate' in tab.held else lambda x, y: t.bowl(x, y, BOWL1 if tab.held[-1] == '1' else BOWL2))(*now['arm'])
        t.arm(*now['arm'])
        if now['pick']:
            c.text(180, 540, 'pick answers', 32, GRY, True, 'c')
            c.text(180, 600, now['pick'], 48, GRN if now['pick'] == 'True' else ACT, True, 'c')
        if now['says']:
            bubble(c, 892, 520, 334, 100, [now['says']], 30, (866, 500), al='c', bold=True)
        fr.extend([c.arr()] * hold)

    class Body(T.Body):
        def go(self, x, y, z):
            x0, y0 = now['arm']
            for k in (.5, 1):
                now['arm'] = (x0 + (x - x0) * k, y0 + (y - y0) * k)
                draw()

        def leave(self, thing, x, y, z):
            where[thing] = (x, y)

        def says(self, s):
            now['says'] = s
            draw(2)
            if 'ready' not in s:
                now['says'] = ''

    tab = T.Table(scene_, Body())
    where.update({k: v[:2] for k, v in tab.at.items()})

    def watch(n):
        now['line'] = n
        now['pick'] = ''
        draw()

    skills = tab.skills()
    pick, kind = skills['pick']

    def told(place):                                            # the answer of pick stays in the picture until the next line
        a = pick(place)
        now['pick'] = str(a)
        draw(1 if a else 3)
        return a

    skills['pick'] = told, kind
    I.Interpreter(skills, 1000, watch).run(I.read(text_))
    print('lines carried out', len(fr))
    gif([fr[-1]] * 6 + fr + [fr[-1]] * 6, 'topic1_run', 5, 64)

# GIF D6_topic5_loop.gif         slide "Write, check, try, repair"
if do('loop'):
    fr = []
    words = [('version 1', 'version 2'), ('wrong frame, line 2', 'all five passed'), ('', 'good in 2 of 4 scenes'), ('use to_table first', 'bowl 1 slipped out')]
    for rnd in range(2):
        for at in range(4):
            if rnd == 0 and at == 2:                                     # version 1 never reaches the simulator
                continue
            c = card(1240, 690)
            loop(c, at, arrow=not (rnd == 0 and at == 1))
            c.text(620, 250, f'round {rnd + 1}', 34, GRY, True, 'c')
            c.text(620, 304, words[at][rnd], 34, INK, True, 'c')
            if rnd == 0 and at == 1:
                stop(c, 620, 400, 22)
                c.arrow(784, 330, 462, 330, ACT, 7, 26)
            if rnd == 1 and at in (1, 2):
                (tick if at == 1 else stop)(c, 620, 400, 22)
            fr += [c.arr()] * 3
    c = card(1240, 690)
    loop(c)
    c.text(620, 316, 'after each repair', 36, INK, True, 'c')
    c.text(620, 362, 'all gates again', 36, INK, True, 'c')
    gif([c.arr()] * 3 + fr, 'topic5_loop', 2, 64)

# GIF D6_topic4_hand.gif         slide "No program stops"
if do('hand'):
    fr = []
    for k in [42] * 8 + list(range(24, 60)):
        c = card(1240, 706)
        paste(c, shot('hand', k), 10, 10, 1220)
        if k == 42:
            label(c, 760, 640, 'the arm does not stop', (800, 400), 32, ACT, 'c')
        fr.append(c.arr())
    gif(fr, 'topic4_hand', 9, 96)

# GIF D6_topic3_sim.gif          slide "What the text cannot show"
if do('sim'):
    fr = []
    for k in [SIM] * 8 + list(range(40, 76)):
        c = card(1240, 706)
        paste(c, shot('I', k), 10, 10, 1220)
        if k == SIM:
            label(c, 700, 640, 'the plate is beyond the edge', (1040, 446), 32, ACT, 'c')
        fr.append(c.arr())
    gif(fr, 'topic3_sim', 9, 96)
