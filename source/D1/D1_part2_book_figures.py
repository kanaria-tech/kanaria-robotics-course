"""Figures of the book chapter D1_2: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python D1/D1_part2_book_figures.py [frames] [panel] [charts]      -> ../book/fig/D1_2/

Needs the finished animations and pictures of D1, part 2, D1_part2_measured.json and D1_part2_measured_deeper.json.
hero.jpg (the opening picture) is made by D1_part2_title_picture_and_animations_grasps_3d.py hero."""

import json
import os
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'D1_2') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]
P = 'D1_part2_'
# (file, frame of an animation, name in the book)
FRAMES = [
    ('pictures/' + P + 'topic0_fingers.png', 0, 'opening_fingers.png'),
    ('pictures/' + P + 'topic0_three.jpg', 0, 'opening_three.jpg'),
    ('pictures/' + P + 'topic2_can.png', 0, 'topic2_can.png'),
    ('animations/' + P + 'slide06_topic2_cone.gif', 0, 'topic2_cone.png'),
    ('pictures/' + P + 'topic2_push.png', 0, 'topic2_push.png'),
    ('animations/' + P + 'topic2_line.gif', 0, 'topic2_line.png'),
    ('pictures/' + P + 'topic2_answer.png', 0, 'topic2_answer.png'),
    ('pictures/' + P + 'topic2_count.png', 0, 'topic2_count.png'),
    ('pictures/' + P + 'topic2_contacts.png', 0, 'topic2_contacts.png'),
    ('animations/' + P + 'slide09_topic2_hammer.gif', 0, 'topic2_hammer.png'),
    ('pictures/' + P + 'topic2_twist.png', 0, 'topic2_twist.png'),
    ('pictures/' + P + 'topic2_room_answer.png', 0, 'topic2_room.png'),
    ('pictures/' + P + 'topic2_cup.jpg', 0, 'topic2_cup.jpg'),
    ('animations/' + P + 'slide11_topic2_sample.gif', 0, 'topic2_sample.png'),
    ('pictures/' + P + 'topic2_marks.png', 0, 'topic2_marks.png'),
    ('pictures/' + P + 'topic3_chain.png', 0, 'topic3_chain.png'),
    ('animations/' + P + 'slide15_topic3_rc.gif', 0, 'topic3_compare.png'),
    ('animations/' + P + 'slide18_topic3_shake.gif', 0, 'topic3_shake.png'),
    ('pictures/' + P + 'topic3_net.png', 0, 'topic3_net.png'),
    ('animations/' + P + 'slide24_topic7_pick.gif', 30, 'topic7_pick.png'),
    ('pictures/' + P + 'slide25_topic7_glass.jpg', 0, 'topic7_glass.jpg'),
    ('pictures/' + P + 'topic7_light.png', 0, 'topic7_light.png'),
    ('animations/' + P + 'slide27_topic7_cloth.gif', 0, 'topic7_cloth.png'),
    ('pictures/' + P + 'topic7_fold.png', 0, 'topic7_fold.png'),
    ('animations/' + P + 'slide30_simulation_ex2.gif', 60, 'exercise.png'),
    ('pictures/' + P + 'ex_sets.png', 0, 'ex_sets.png'),
    ('pictures/' + P + 'ex_cake.png', 0, 'ex_cake.png'),
    ('pictures/' + P + 'G11_wrench.png', 0, 'G11_wrench.png'),
    ('pictures/' + P + 'G12_ball.png', 0, 'G12_ball.png'),
    ('pictures/' + P + 'G13_ring.png', 0, 'G13_ring.png'),
    ('pictures/' + P + 'G14_maps.png', 0, 'G14_maps.png'),
    ('pictures/' + P + 'G15_scores.jpg', 0, 'G15_scores.jpg'),
    ('pictures/' + P + 'G18_states.png', 0, 'G18_states.png'),
    ('pictures/' + P + 'G18_crossing.png', 0, 'G18_crossing.png'),
    ('pictures/' + P + 'G19_edge.png', 0, 'G19_edge.png'),
    ('pictures/' + P + 'G19_hang.png', 0, 'G19_hang.png'),
]


def white(im):
    if im.mode in ('RGBA', 'P'):
        im = im.convert('RGBA')
        w = Image.new('RGBA', im.size, 'white')
        w.alpha_composite(im)
        im = w
    return im.convert('RGB')


def save(im, out):
    if out.endswith('.jpg'):
        im.save(FIG + out, quality=90)
    else:
        im.quantize(160, dither=Image.Dither.NONE).save(FIG + out, optimize=True)


if do('frames'):
    for src, frame, out in FRAMES:
        im = Image.open(os.path.join(ROOT, src))
        im.seek(frame)
        save(white(im), out)
    # shape control: two steps side by side
    im, ims = Image.open(f'{ROOT}/animations/{P}G20_shape.gif'), []
    for k in (20, 47):  # the last frames of step 0 and of step 4
        im.seek(k)
        ims.append(white(im).crop((0, 0, 1060, 640)))
    s = Image.new('RGB', (2 * 1060 + 30, 640), 'white')
    for i, x in enumerate(ims):
        s.paste(x, (i * 1090, 0))
    save(s, 'G20_shape.png')
    print(len(FRAMES) + 1, 'pictures')

if do('panel'):      # the control panel of the exercise, from D1_shared_panel_pictures.py
    im = Image.open(f'{ROOT}/pictures/{P}exercise_panel_experiments.png').convert('RGB')     # for the slide: only experiment 1, no result
    im.crop((0, 0, im.width, round(im.width * 1.36))).save(f'{ROOT}/pictures/{P}exercise_panel_first.png', optimize=True)
    for k in ('experiments', 'run'):
        im = Image.open(f'{ROOT}/pictures/{P}exercise_panel_{k}.png').convert('RGB')
        im.resize((im.width * 2 // 3, im.height * 2 // 3), Image.Resampling.LANCZOS).save(FIG + f'exercise_panel_{k}.png')

if do('charts'):
    FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
    for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
        font_manager.fontManager.addfont(os.path.join(FONTS, f))
    C = dict(a='#E4572E', s='#0B8A8F', t='#5E50B5', p='#F2A93B', k='#2E9E5B', g='#667480', i='#16202A', l='#A9B8C2')
    plt.rcParams.update({
        'font.family': 'Fira Sans', 'font.size': 7.2, 'axes.edgecolor': C['g'], 'axes.linewidth': 0.6, 'xtick.color': C['g'], 'ytick.color': C['g'],
        'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'axes.spines.top': False, 'axes.spines.right': False, 'pdf.fonttype': 42,
        'axes.titlesize': 7.8, 'axes.titleweight': 'medium', 'axes.titlelocation': 'left', 'axes.titlecolor': C['i'], 'axes.labelcolor': C['i'],
        'legend.frameon': False, 'lines.linewidth': 1.5,
    })

    def frame(size, title, xl, leg):
        f, ax = plt.subplots(figsize=size)
        f.subplots_adjust(left=0.3 / size[0], right=1 - 0.12 / size[0], top=1 - 0.2 / size[1], bottom=(0.62 if leg else 0.42) / size[1])
        ax.set_title(title)
        ax.set_xlabel(xl)
        ax.grid(axis='y', color='#D9DEE2', lw=0.5)
        ax.set_axisbelow(True)
        return f, ax

    def end(f, name, leg):
        if leg:
            f.legend(loc='lower center', bbox_to_anchor=(0.5, 0), ncol=leg, handlelength=1.6, columnspacing=1.4)
        f.savefig(FIG + name + '.pdf')
        plt.close(f)
        print(name)

    def chart(name, size, title, xl, series, xlim, ylim, xt, yt, leg=0, names=None, log=False):
        f, ax = frame(size, title, xl, leg)
        for lab, x, y, col, *st in series:
            ax.plot(x, y, color=C[col], label=lab, ls=st[0] if st else '-', marker='o' if log else None, ms=2.6)
        if log:
            ax.set_xscale('log')
            ax.minorticks_off()
        ax.set(xlim=xlim, ylim=ylim)
        ax.set_xticks(list(xt), names)
        ax.set_yticks(list(yt))
        end(f, name, leg)

    p = lambda v: [100 * q for q in v]
    M = json.load(open(ROOT + '/D1/D1_part2_measured.json'))
    N = json.load(open(ROOT + '/D1/D1_part2_measured_deeper.json'))
    r = M['robust']
    chart('chart_room', (4.0, 2.0), 'Grasps that still work, in percent', 'Typical error of the hand to the side (mm)', [('angle and heavy middle', r['errors'], p(r['mid']['mean']), 'a'), ('also room', r['errors'], p(r['room']['mean']), 's')], (0, 12), (60, 101), range(0, 13, 2), range(60, 101, 10), 2)
    k = [30, 100, 300, 1000, 3000, 10000, 40000]
    L = M['learn']
    chart('chart_learn', (4.0, 2.1), 'Good grasp on a new shape, in percent', 'Number of examples', [('best of ten trainings', k, [100 * L[str(q)]['high'] for q in k], 'l'), ('mean', k, [100 * L[str(q)]['mean'] for q in k], 't'), ('worst of ten', k, [100 * L[str(q)]['low'] for q in k], 'l', '--')], (25, 50000), (0, 100), k, range(0, 101, 25), 3, [f'{q:,}' for q in k], True)
    q = M['reach']['by_number']
    f, ax = frame((2.75, 2.1), 'Things that two fingers can reach, in percent', 'Things in the box', 0)
    v = [round(100 * q[i]['mean']) for i in q]
    ax.bar(range(len(q)), v, color=C['s'], width=0.7)
    for i, y in enumerate(v):
        ax.text(i, y + 2, str(y), ha='center', color=C['i'])
    ax.set(ylim=(0, 112))
    ax.set_xticks(range(len(q)), list(q))
    ax.set_yticks([0, 25, 50, 75, 100])
    end(f, 'chart_heap', 0)
    a = N['pads']['longest_arm_mm']
    x = sorted(float(i) for i in a)
    key = {float(i): i for i in a}
    chart('chart_G13', (2.75, 2.0), 'Longest arm for the hammer, in millimetres', 'Push of each finger (N)', [('', x, [a[key[i]] for i in x], 't')], (0, 120), (0, 160), range(0, 121, 20), range(0, 161, 40))
    q = N['shifts']
    k = [1, 3, 10, 30, 100]
    chart('chart_G14', (2.75, 2.1), 'Errors that the grasp survives, in percent', 'Number of random errors n', [('winner', k, [100 * q[f'n{i}']['mean'] for i in k], 't'), ('mark for room', k, [100 * q['room']['mean']] * 5, 's'), ('best possible', k, [100 * q['best']['mean']] * 5, 'g')], (0.9, 110), (80, 100), k, range(80, 101, 5), 3, [str(i) for i in k], True)
    q = N['coverage']
    x = [100 * (i + 1) / 30 for i in range(30)]
    chart('chart_G16', (2.75, 2.1), 'Good choices, in percent', 'Answered shapes in percent', [(n, x[2:], p(q[i]['curve'][2:]), c) for i, n, c in (('40000', '40,000 examples', 't'), ('3000', '3,000', 's'), ('300', '300', 'a'))], (0, 100), (50, 100), range(0, 101, 20), range(50, 101, 10), 3)
    q = N['picks']['worlds']
    k = [1, 2, 3, 4, 5]
    chart('chart_G17', (2.75, 2.1), 'Things that are held, in percent', 'Number of tries', [('all failures by chance', k, p(q['0.0']['after']), 'k'), ('5% never held', k, p(q['0.05']['after']), 'a')], (0.8, 5.2), (90, 100.4), k, range(90, 101, 2), 2)
    q = N['shape']['error_mm']
    k = list(range(16))
    chart('chart_G20', (4.0, 2.0), 'Error of the ten marks in millimetres', 'Step', [('corrected matrix', k, q['updated_0mm'][:16], 't'), ('fixed matrix', k, q['fixed_0mm'][:16], 'a'), ('corrected, noise 1 mm', k, q['updated_1mm'][:16], 'g', '--')], (0, 15), (0, 140), range(0, 16, 5), range(0, 141, 35), 3)
