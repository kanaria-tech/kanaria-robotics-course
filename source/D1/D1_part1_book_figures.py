"""Figures of the book chapter D1_1: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python D1/D1_part1_book_figures.py [frames] [charts] [panel]      -> ../book/fig/D1_1/

Needs the finished animations and pictures of D1, part 1, D1_part1_measured.json, D1_part1_numbers.json and D1_part1_webots_luck.json.
hero.jpg (the opening picture) is older and is not made here."""

import json
import math
import os
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'D1_1') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]
P = 'D1_part1_'
# (file, frame of an animation, name in the book)
FRAMES = [
    ('pictures/' + P + 'topic0_numbers.jpg', 0, 'opening_numbers.jpg'),
    ('animations/' + P + 'slide05_topic1_lift.gif', 55, 'topic1_lift.png'),
    ('animations/' + P + 'slide06_topic1_half.gif', 0, 'topic1_front.png'),
    ('pictures/' + P + 'topic1_vote.png', 0, 'topic1_vote.png'),
    ('animations/' + P + 'topic1_groups.gif', 0, 'topic1_groups.png'),
    ('pictures/' + P + 'slide11_topic1_boxes.jpg', 0, 'topic1_boxes.jpg'),
    ('pictures/' + P + 'topic1_middle.png', 0, 'topic1_middle.png'),
    ('pictures/' + P + 'slide14_topic1_mask.jpg', 0, 'topic1_mask.jpg'),
    ('pictures/' + P + 'topic1_mask2.jpg', 0, 'topic1_mask2.jpg'),
    ('pictures/' + P + 'slide17_topic4_two.jpg', 0, 'topic4_two.jpg'),
    ('pictures/' + P + 'slide18_topic4_chain.jpg', 0, 'topic4_chain.jpg'),
    ('animations/' + P + 'slide20_topic4_he.gif', 0, 'topic4_board.png'),
    ('pictures/' + P + 'topic5_model.jpg', 0, 'topic5_model.jpg'),
    ('pictures/' + P + 'slide27_topic5_icpbad.jpg', 0, 'topic5_valley.jpg'),
    ('pictures/' + P + 'slide29_topic5_sym.jpg', 0, 'topic5_handle.jpg'),
    ('animations/' + P + 'slide33_topic6_words.gif', 0, 'topic6_map.png'),
    ('pictures/' + P + 'topic6_table.jpg', 0, 'topic6_table.jpg'),
    ('pictures/' + P + 'topic6_lists.jpg', 0, 'topic6_lists.jpg'),
    ('pictures/' + P + 'topic6_hidden.jpg', 0, 'topic6_hidden.jpg'),
    ('pictures/' + P + 'topic6_printed.jpg', 0, 'topic6_printed.jpg'),
    ('pictures/' + P + 'topic6_place.jpg', 0, 'topic6_place.jpg'),
    ('animations/' + P + 'slide39_simulation_ex.gif', 35, 'exercise.png'),
    ('pictures/' + P + 'G2_normals.jpg', 0, 'G2_normals.jpg'),
    ('pictures/' + P + 'G4_axes.png', 0, 'G4_axes.png'),
    ('pictures/' + P + 'G8_spread.png', 0, 'G8_spread.png'),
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
    # two guesses of RANSAC and four rounds of ICP side by side
    for src, frames, box, out in (
        ('slide08_topic1_ransac', (20, 24), (0, 0, 802, 560), 'topic1_ransac.png'),
        ('slide25_topic5_icp', (22, 28, 40, 0), (0, 0, 802, 600), 'topic5_rounds.png'),  # still pictures: rounds 0, 1, 3 and the end
    ):
        im, ims = Image.open(f'{ROOT}/animations/{P}{src}.gif'), []
        for k in frames:
            im.seek(k)
            ims.append(white(im).crop(box))
        w, h, g = box[2] - box[0], box[3] - box[1], 40
        s = Image.new('RGB', (2 * w + g, len(ims) // 2 * (h + g) - g), 'white')
        for i, x in enumerate(ims):
            s.paste(x, ((i % 2) * (w + g), (i // 2) * (h + g)))
        save(s.resize((s.width * 3 // 4, s.height * 3 // 4), Image.Resampling.LANCZOS), out)
    print(len(FRAMES) + 2, 'pictures')

if do('panel'):      # the control panel of the exercise, from D1_shared_panel_pictures.py
    im = white(Image.open(f'{ROOT}/pictures/{P}exercise_panel_experiments.png'))     # for the slide: only experiment 1, no result
    im.crop((0, 0, im.width, round(im.width * 1.42))).save(f'{ROOT}/pictures/{P}exercise_panel_first.png', optimize=True)
    for k in ('experiments', 'run'):
        im = white(Image.open(f'{ROOT}/pictures/{P}exercise_panel_{k}.png'))
        save(im.resize((im.width * 2 // 3, im.height * 2 // 3), Image.Resampling.LANCZOS), f'exercise_panel_{k}.png')

if do('charts') or do('luck'):
    FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
    for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
        font_manager.fontManager.addfont(os.path.join(FONTS, f))
    C = dict(a='#E4572E', s='#0B8A8F', t='#5E50B5', p='#F2A93B', k='#2E9E5B', g='#667480', i='#16202A')
    plt.rcParams.update({
        'font.family': 'Fira Sans', 'font.size': 7.2, 'axes.edgecolor': C['g'], 'axes.linewidth': 0.6, 'xtick.color': C['g'], 'ytick.color': C['g'],
        'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'axes.spines.top': False, 'axes.spines.right': False, 'pdf.fonttype': 42,
        'axes.titlesize': 7.8, 'axes.titleweight': 'medium', 'axes.titlelocation': 'left', 'axes.titlecolor': C['i'], 'axes.labelcolor': C['i'],
        'legend.frameon': False, 'lines.linewidth': 1.5,
    })

    def chart(name, size, title, xl, series, xlim, ylim, xt, yt, leg=0):
        f, ax = plt.subplots(figsize=size)
        f.subplots_adjust(left=0.3 / size[0], right=1 - 0.12 / size[0], top=1 - 0.2 / size[1], bottom=(0.62 if leg else 0.42) / size[1])
        for lab, x, y, col, *st in series:
            ax.plot(x, y, color=C[col], label=lab, ls=st[0] if st else '-')
        ax.set(xlim=xlim, ylim=ylim, xlabel=xl)
        ax.set_title(title)
        ax.grid(axis='y', color='#D9DEE2', lw=0.5)
        ax.set_axisbelow(True)
        ax.set_xticks(list(xt))
        ax.set_yticks(list(yt))
        if leg:
            f.legend(loc='lower center', bbox_to_anchor=(0.5, 0), ncol=leg, handlelength=1.6, columnspacing=1.4)
        f.savefig(FIG + name + '.pdf')
        plt.close(f)
        print(name)

    # the exercise with other random numbers
    L, n = json.load(open(ROOT + '/D1/D1_part1_webots_luck.json')), (1, 3, 10, 50, 200)
    f, ax = plt.subplots(figsize=(4.0, 1.9))
    f.subplots_adjust(left=0.3 / 4, right=1 - 0.12 / 4, top=0.88, bottom=0.33)
    for d, key, label, c in ((-0.2, 'tolerance 3 mm', 'only the vote', 'a'), (0.2, 'tolerance 3 mm, second step', 'with the second step', 't')):
        v = [L[f'{key}, {k} guesses']['all_seven_of_1000'] / 10 for k in n]
        for x, q in enumerate(v):
            ax.text(x + d, q + 2, '100' if q == 100 else f'{q:.1f}', ha='center', color=C['i'], fontsize=6.2)
        ax.bar([x + d for x in range(5)], v, 0.38, color=C[c], label=label)
    ax.set(xlim=(-0.6, 4.6), ylim=(0, 112), xlabel='Guesses for the table', xticks=range(5), xticklabels=n, yticks=range(0, 101, 25))
    ax.set_title('Runs with all seven things in the box, in percent')
    ax.grid(axis='y', color='#D9DEE2', lw=0.5)
    ax.set_axisbelow(True)
    f.legend(loc='lower center', ncol=2, handlelength=1.2)
    f.savefig(FIG + 'chart_luck.pdf')
    plt.close(f)

if do('charts'):
    M = json.load(open(ROOT + '/D1/D1_part1_measured.json'))
    J = json.load(open(ROOT + '/D1/D1_part1_numbers.json'))
    n = [1, 3, 5, 10, 15, 20, 30, 50, 100]
    R = M['ransac']
    chart('chart_guesses', (2.75, 2.0), 'Searches that fail, in percent', 'Number of guesses', [(f'{int(100 * float(w))}% table', n, [R[w][f'fail_{k}'] for k in n], c) for w, c in (('0.79', 's'), ('0.5', 't'), ('0.3', 'a'))], (0, 100), (0, 100), range(0, 101, 20), range(0, 101, 25), 3)
    g = M['groups']['shares']
    k = [int(x) for x in g]
    chart('chart_step', (2.75, 2.0), 'Tables with seven correct groups, in percent', 'Step in millimetres', [('', k, [g[str(q)]['right'] for q in k], 's')], (0, 50), (0, 100), range(0, 51, 10), range(0, 101, 25))
    x = [0, 0.25, 0.5, 0.75, 1]
    chart('chart_degree', (2.75, 2.0), 'How far the hand misses, in millimetres', 'Distance from the camera to the cup (m)', [(f'{a}°', x, [1000 * q * math.tan(math.radians(a)) for q in x], c) for a, c in ((0.5, 'k'), (1, 'p'), (2, 'a'))], (0, 1), (0, 40), x, range(0, 41, 10), 3)
    h = M['he']['pictures']
    k = [int(q) for q in h]
    chart('chart_pictures', (2.75, 2.0), 'Error of the mounting in millimetres', 'Number of pictures', [('9 of 10 are better', k, [h[str(q)]['shift_mm'][1] for q in k], 'a'), ('typical', k, [h[str(q)]['shift_mm'][0] for q in k], 's')], (0, 30), (0, 6), range(0, 31, 5), range(0, 7, 2), 2)
    q = M['hesys']
    k = [5, 10, 20, 40]
    chart('chart_steady', (2.75, 2.0), 'Typical error of the mounting in millimetres', 'Number of pictures', [(l, k, [q[m][str(i)][0] for i in k], c) for m, l, c in (('board printed 1% too large', 'board', 'a'), ('one joint reads 0.2 degrees wrong', 'joint', 't'), ('noise only', 'only noise', 's'))], (0, 40), (0, 6), range(0, 41, 10), range(0, 7, 2), 3)
    c = M['icp2']['course']
    chart('chart_rounds', (2.75, 2.0), 'Mean distance to the model in millimetres', 'Round', [('9 of 10 are better', range(31), c['p90'], 'a'), ('typical', range(31), c['median'], 's')], (0, 30), (0, 60), range(0, 31, 5), range(0, 61, 20), 2)
    s = M['icp2']['start']
    k = [int(i) for i in s['both_sides']]
    chart('chart_start', (2.75, 2.0), 'Spanner found, in percent', 'Start: turned by how many degrees', [('both sides seen', k, [s['both_sides'][str(i)][0] for i in k], 's'), ('one side seen', k, [s['one_side'][str(i)][0] for i in k], 'a')], (0, 180), (0, 102), range(0, 181, 30), range(0, 101, 25), 2)
    v = M['icp3']['turn_curve']
    chart('chart_turn', (4.0, 2.0), 'Mean distance in millimetres when the model is turned', 'Turn of the model in degrees, 0 = truth', [('handle visible', range(-180, 181, 5), v['visible'], 's'), ('handle hidden', range(-180, 181, 5), v['hidden'], 'a')], (-180, 180), (0, 4), range(-180, 181, 60), range(0, 5), 2)
    t = M['ask']['thresholds']
    k = sorted((i for i in t if float(i) >= 0.1), key=float)
    chart('chart_line', (4.0, 2.0), 'Asking for “a red cup” on 40 tables', 'The line: from this score on we accept it', [('red cups found (of 38)', [float(i) for i in k], [t[i]['red_found'] for i in k], 's'), ('wrong things marked', [float(i) for i in k], [t[i]['red_wrong'] for i in k], 'a')], (0.1, 0.7), (0, 80), (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7), range(0, 81, 20), 2)
    k = sorted(t, key=float)
    chart('chart_G9b', (4.0, 2.0), 'Seven phrases, one line for all, in percent', 'The line: from this score on we accept it', [('precision', [float(i) for i in k], [100 * t[i]['found'] / (t[i]['found'] + t[i]['wrong']) for i in k], 'a'), ('recall', [float(i) for i in k], [100 * t[i]['found'] / t[i]['of'] for i in k], 's')], (0, 0.7), (0, 102), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7), range(0, 101, 25), 2)
    q = R['0.5']
    chart('chart_G1', (2.75, 2.0), 'Failed searches in percent, 50% table', 'Number of guesses', [('counted', n, [q[f'fail_{i}'] for i in n], 'a'), ('formula', n, [q[f'formula_fail_{i}'] for i in n], 's')], (0, 100), (0, 100), range(0, 101, 20), range(0, 101, 25), 2)
    c = M['icp3']['course']
    chart('chart_G7', (2.75, 2.0), 'Distance of the cup from its true place (mm)', 'Round', [('to the nearest point', range(21), c['point'][:21], 'a'), ('to the surface', range(21), c['plane'][:21], 's')], (0, 20), (0, 20), range(0, 21, 5), range(0, 21, 5), 2)
    # twelve trainings of the small network
    f, ax = plt.subplots(figsize=(4.0, 2.0))
    f.subplots_adjust(left=0.3 / 4, right=1 - 0.12 / 4, top=0.9, bottom=0.31)
    a, b = (sorted(100 * i[0] for i in J[g_]) for g_ in ('gen0', 'gen1'))
    ax.bar([i - 0.2 for i in range(1, 13)], a, 0.38, color=C['a'], label='8 sentences')
    ax.bar([i + 0.2 for i in range(1, 13)], b, 0.38, color=C['t'], label='29 sentences')
    ax.set(xlim=(0.4, 12.6), ylim=(0, 100), xlabel='Twelve trainings, sorted by result', xticks=range(1, 13), yticks=range(0, 101, 25))
    ax.set_title('Violet cups that were recognised, in percent')
    ax.grid(axis='y', color='#D9DEE2', lw=0.5)
    ax.set_axisbelow(True)
    f.legend(loc='lower center', ncol=2, handlelength=1.2)
    f.savefig(FIG + 'chart_G9.pdf')
    plt.close(f)
