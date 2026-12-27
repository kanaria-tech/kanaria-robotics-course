"""Figures of the book chapter E1_2: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python E1/E1_part2_book_figures.py [frames] [charts]      -> ../book/fig/E1_2/

Needs the finished animations and pictures of E1, part 2, and the number files E1_part2_*.json.
hero.jpg (the title picture) is older and is not made here."""

import json
import os
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'E1_2') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]
P = 'E1_part2_'

PICTURES = {'opening_hall': 'opening_hall', 'exercise_panel_first': 'exercise_panel_first', 'exercise_panel_run': 'exercise_panel_run'}
# (animation, place in the animation from 0 to 1, name in the book); 0 is the first frame, which shows the end of the story
FRAMES = [
    ('slide07_topic3_match', 0, 'topic3_match'),
    ('slide08_topic3_auction', 0, 'topic3_auction'),
    ('slide11_topic3_routes', 0, 'topic3_routes'),
    ('slide14_topic4_conf', 0, 'topic4_conflicts'),
    ('slide16_topic4_space', 0, 'topic4_space'),
    ('slide18_topic4_prio', 0.45, 'topic4_order'),
    ('topic4_halls', 0, 'topic4_halls'),
    ('slide22_topic4_late', 0, 'topic4_late'),
    ('topic4_manners', 0, 'topic4_manners'),
    ('slide26_topic6_base', 0, 'topic6_base'),
    ('slide30_topic6_lift', 0, 'topic6_lift'),
    ('slide33_simulation_sim2', 0, 'exercise'),
]


def white(im):
    im = im.convert('RGBA')
    w = Image.new('RGBA', im.size, 'white')
    w.alpha_composite(im)
    return w.convert('RGB')


def save(im, out):
    im.quantize(200, dither=Image.Dither.NONE).save(FIG + out + '.png', optimize=True)


def frame(name, at):
    im = Image.open(f'{ROOT}/animations/{P}{name}.gif')
    im.seek(min(im.n_frames - 1, int(at * im.n_frames)))
    return white(im)


if do('frames'):
    for a, b in PICTURES.items():
        save(white(Image.open(f'{ROOT}/pictures/{P}{a}.png')), b)
    for a, at, out in FRAMES:
        save(frame(a, at), out)
    print(len(PICTURES) + len(FRAMES), 'pictures')

if do('charts'):
    FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
    for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
        font_manager.fontManager.addfont(os.path.join(FONTS, f))
    C = dict(a='#E4572E', s='#0B8A8F', t='#5E50B5', p='#F2A93B', k='#2E9E5B', g='#667480', i='#16202A', l='#A9B5BF')
    plt.rcParams.update({
        'font.family': 'Fira Sans', 'font.size': 7.2, 'axes.edgecolor': C['g'], 'axes.linewidth': 0.6, 'xtick.color': C['g'], 'ytick.color': C['g'],
        'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'axes.spines.top': False, 'axes.spines.right': False, 'pdf.fonttype': 42,
        'axes.titlesize': 7.8, 'axes.titleweight': 'medium', 'axes.titlelocation': 'left', 'axes.titlecolor': C['i'], 'axes.labelcolor': C['i'],
        'legend.frameon': False, 'lines.linewidth': 1.5,
    })

    def figure(size, title, xl, leg):
        f, ax = plt.subplots(figsize=size)
        f.subplots_adjust(left=0.34 / size[0], right=1 - 0.12 / size[0], top=1 - 0.2 / size[1], bottom=(0.62 if leg else 0.42) / size[1])
        ax.set_title(title)
        ax.set_xlabel(xl)
        ax.set_axisbelow(True)
        return f, ax

    def finish(f, name, leg):
        if leg:
            f.legend(loc='lower center', bbox_to_anchor=(0.5, 0), ncol=leg, handlelength=1.6, columnspacing=1.4)
        f.savefig(FIG + name + '.pdf')  # no tight box: charts side by side keep the same size
        plt.close(f)
        print(name)

    def chart(name, size, title, xl, series, xlim, ylim, xt, yt, leg=0):
        f, ax = figure(size, title, xl, leg)
        for lab, x, y, col, *st in series:
            ax.plot(x, y, color=C[col], label=lab, ls=st[0] if st else '-')
        ax.set(xlim=xlim, ylim=ylim)
        ax.grid(axis='y', color='#D9DEE2', lw=0.5)
        ax.set_xticks(list(xt))
        ax.set_yticks(list(yt))
        finish(f, name, leg)

    def bars(name, size, title, xl, labels, series, top, fmt='{:.0f}', leg=0, fs=7.2):
        f, ax = figure(size, title, xl, leg)
        w = 0.76 / len(series)
        for i, (lab, y, col) in enumerate(series):
            x = [k - 0.38 + w * (i + 0.5) for k in range(len(labels))]
            ax.bar(x, y, w * 0.96, color=[C[c] for c in col] if len(col) > 1 else C[col], label=lab)
            for a, b in zip(x, y):
                ax.text(a, b + top * 0.02, fmt.format(b + 1e-6), ha='center', va='bottom', color=C['i'], fontsize=fs)
        ax.set(ylim=(0, top), xlim=(-0.6, len(labels) - 0.4))
        ax.set_yticks([])
        ax.spines['left'].set_visible(False)
        ax.set_xticks(range(len(labels)), labels)
        finish(f, name, leg)

    load = lambda n: json.load(open(f'{ROOT}/E1/{P}{n}.json'))
    J, M, T, Q = load('numbers'), load('warehouse_many_starts'), load('ten_robots'), load('paths')
    W, H = (3.6, 2.0), (2.7, 1.8)
    pc = lambda k, n: 100 * (J[f'halls{n}'][k][0] - 1)
    bars('chart_rule', W, 'More metres than the best plan (%)', 'Robots, and as many boxes', ['3', '10', '50'],
         [('one robot after the other', [pc('turn', n) for n in (3, 10, 50)], 'p'), ('nearest pair first', [pc('greedy', n) for n in (3, 10, 50)], 'a')], 38, leg=2)
    K, names = ('jobs_turn', 'bid_free', 'bid_aged'), ['oldest first', 'best price', 'with ageing']
    bars('chart_boxes', H, 'Boxes delivered in 600 steps', '', names, [('', [M[k]['boxes'][0] for k in K], 's')], 170)
    bars('chart_wait', H, 'Longest wait, open orders included (steps)', '', names, [('', [M[k]['longest'][0] for k in K], 'a')], 700)
    N = [1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]
    v = lambda k: [M[f'{k}{n}']['boxes'][0] for n in N]
    chart('chart_curve', (4.2, 2.3), 'Boxes delivered in 600 steps', 'Robots in the hall',
          [('booked and one-way', N, v('fullboth'), 's'), ('one-way', N, v('fullsigns'), 'p', '-.'), ('booked', N, v('booked'), 't', '--'), ('one-way with a gap', N, v('oneway'), 'a', ':')],
          (0, 24), (0, 300), range(0, 25, 4), range(0, 301, 50), 4)
    r = [i / 4 for i in range(0, 153)]
    chart('chart_lift', W, 'Average wait for the lift (minutes)', 'Rides per hour', [('', r, [x / 40 * 1.5 / (2 * (1 - x / 40)) for x in r], 'a')], (0, 40), (0, 15), range(0, 41, 5), range(0, 16, 3))
    bars('chart_lift_help', W, 'Average wait with 36 jobs per hour (seconds)', '', ['as it is', 'ride of 75 s', 'half the rides', 'second lift'], [('', [405, 113, 37, J['two_lifts'][0]], 'asss')], 470)
    m = range(241)
    drive = lambda k: [12] + [c[0] for c in J[k]['curve'][:240]]  # minute 0, and then the state at the end of each minute
    chart('chart_battery', W, 'Robots that drive (of twelve)', 'Minutes after the start',
          [('all start full', m, drive('charge_full'), 'a'), ('first charges spread', m, drive('charge_spread'), 's', '--')], (0, 240), (0, 12.5), range(0, 241, 60), range(0, 13, 3), 2)
    B, names = ('bid_near', 'bid_free', 'bid_aged'), ['as delivered', '+ free_in', '+ free_in, age']
    bars('chart_bid_boxes', H, 'Boxes delivered in 600 steps', '', names, [('', [M[k]['boxes'][0] for k in B], 's')], 170)
    bars('chart_bid_wait', H, 'Longest wait, open orders included (steps)', '', names, [('', [M[k]['longest'][0] for k in B], 'a')], 700)
    R = (1, 8, 16, 24, 32, 40)
    bars('chart_push', W, 'Goals reached in 600 steps', 'Robots on 79 road cells', [str(k) for k in R], [('', [Q[f'pibt {k}']['reached'][0] for k in R], 's')], 890)

    # three aisles of E1.G15: a circle is a robot, a dashed ring is its goal
    f, axes = plt.subplots(3, 1, figsize=(3.7, 3.0), height_ratios=(2.1, 3, 3))
    f.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01, hspace=0.05)
    for ax, title, side, goal_a in ((axes[0], '1  No side place: no plan exists', None, 8), (axes[1], '2  Side place near A: B must plan first', 2, 8), (axes[2], '3  Side place near B: a plan exists, but no order finds it', 6, 6)):
        for x, y in [(k, 0) for k in range(9)] + ([(side, 1)] if side else []):
            ax.add_patch(plt.Rectangle((x, y), 1, 1, fc='white', ec=C['l'], lw=0.8))
        for x, col in ((goal_a, 't'), (0, 'a')):
            ax.add_patch(plt.Circle((x + 0.5, 0.5), 0.36, fc='none', ec=C[col], lw=1.1, ls=(0, (2.2, 1.4))))
        for x, col, name in ((1, 't', 'A'), (7, 'a', 'B')):
            ax.add_patch(plt.Circle((x + 0.5, 0.5), 0.36, fc=C[col], ec='none'))
            ax.text(x + 0.5, 0.47, name, color='white', ha='center', va='center', fontsize=7)
        ax.set(xlim=(-0.2, 9.2), ylim=(-0.1, 2.9 if side else 2), aspect='equal')
        ax.axis('off')
        ax.text(0, 2.12 if side else 1.25, title, fontsize=7.4, color=C['i'], va='bottom')
    finish(f, 'chart_aisles', 0)
