"""Figures of the book chapter E1_1: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python E1/E1_part1_book_figures.py [frames] [charts]      -> ../book/fig/E1_1/

Needs the finished animations and pictures of E1, part 1, and the number files E1_part1_*.json.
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
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'E1_1') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]
P = 'E1_part1_'

# picture -> name in the book
PICTURES = {
    'opening_team': 'opening_team', 'slide16_topic2_rules': 'topic2_rules', 'slide32_topic5_clique': 'topic5_group', 'topic1_pieces': 'topic1_pieces',
    'topic5_angle': 'topic5_angle', 'G2_nets': 'G2_nets', 'G6_fold': 'G6_fold', 'G8_ellipses': 'G8_ellipses', 'G10_partners': 'G10_partners',
    'exercise_panel_first': 'exercise_panel_first', 'exercise_panel_run': 'exercise_panel_run',
}
# (animation, place in the animation from 0 to 1, name in the book); 0 is the first frame, which shows the end of the story
FRAMES = [
    ('slide04_opening_two', 0, 'opening_two'),
    ('topic1_boss', 0, 'topic1_boss'),
    ('topic1_radio', 0, 'topic1_radio'),
    ('slide11_topic1_gossip', 0, 'topic1_gossip'),
    ('slide18_topic2_miss', 0.75, 'topic2_one_rule_less'),
    ('topic2_agree', 0, 'topic2_agree'),
    ('slide24_topic2_chain', 0, 'topic2_row'),
    ('topic2_ants', 0, 'topic2_ants'),
    ('topic2_show', 0, 'topic2_show'),
    ('topic5_explore', 0.4, 'topic5_explore'),
    ('topic7_door', 0.45, 'topic7_corridor'),
    ('topic7_strangers', 0, 'topic7_strangers'),
    ('slide45_simulation_sim1', 0, 'exercise'),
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
    # the two maps before and after the meeting, and four moments of the formation
    for k, out in ((0.05, 'topic5_maps_before'), (0.9, 'topic5_maps_after')):
        save(frame('slide30_topic5_meet', k), out)
    for i, k in enumerate((0.02, 0.27, 0.52, 0.77)):
        save(frame('topic2_form', k).crop((300, 80, 940, 670)), f'topic2_form_{i + 1}')  # without the titles
    print(len(PICTURES) + len(FRAMES) + 6, 'pictures')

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

    def bars(name, size, title, xl, labels, series, top, fmt='{:g}', leg=0, fs=7.2):
        f, ax = figure(size, title, xl, leg)
        w = 0.76 / len(series)
        for i, (lab, y, col) in enumerate(series):
            x = [k - 0.38 + w * (i + 0.5) for k in range(len(labels))]
            ax.bar(x, y, w * 0.96, color=[C[c] for c in col] if len(col) > 1 else C[col], label=lab)
            for a, b in zip(x, y):
                ax.text(a, b + top * 0.02, fmt.format(b), ha='center', va='bottom', color=C['i'], fontsize=fs)
        ax.set(ylim=(0, top), xlim=(-0.6, len(labels) - 0.4))
        ax.set_yticks([])
        ax.spines['left'].set_visible(False)
        ax.set_xticks(range(len(labels)), labels)
        finish(f, name, leg)

    J = json.load(open(ROOT + '/E1/E1_part1_numbers.json'))
    L = json.load(open(ROOT + '/E1/E1_part1_corridor_learning.json'))
    O = json.load(open(ROOT + '/E1/E1_part1_exploration_offices.json'))
    pc = lambda v: [100 * x for x in v]
    col = lambda A, i: [r[i] for r in A]
    n = list(range(1, 101))
    W, H = (3.6, 2.0), (2.7, 1.8)
    chart('chart_all_work', H, 'Days on which all robots work (%)', 'Robots in the team', [('', n, pc([0.98**k for k in n]), 'a')], (0, 100), (0, 102), range(0, 101, 20), range(0, 101, 25))
    bars('chart_gossip', H, 'Rounds until all 40 robots know it', 'Messages that get lost', [f'{100 * r[0]:.0f}%' for r in J['gossip']], [('', col(J['gossip'], 1), 's')], 27, '{:.1f}')
    chart('chart_range', W, 'Fields in which the net is in one piece (%)', 'Range of the radio (m)', [(f'{k} robots', col(J['conn'][k], 0), pc(col(J['conn'][k], 1)), c, *st) for k, c, *st in (('20', 'a'), ('60', 's', '--'))], (1, 6), (0, 102), range(1, 7), range(0, 101, 25), 2)
    bars('chart_guides', H, 'Seconds until the last robot arrives', 'Guides', ['0', '1', '3', '5'], [('', [60, 58, 48, 30], 'lsss')], 69)
    bars('chart_wrong_guide', H, 'Robots that arrive (of 10)', 'Right guides against one wrong one', ['0', '1', '3'], [('', [0, 0, 9.8], 'aas')], 11.5)
    B = J['cons']['bad']
    chart('chart_step', H, 'Step too large: three neighbours (°C)', 'Round', [('', range(31), col(B, 0)[:31], 'a'), ('', range(31), col(B, 9)[:31], 's'), ('', range(31), col(B, 1)[:31], 't')], (0, 30), (5, 32), range(0, 31, 5), range(5, 31, 5))
    chart('chart_liar', W, 'What the nine healthy robots say, average (°C)', 'Round', [('average of all five values', range(61), J['liar']['mean'][:61], 'a'), ('without the highest and the lowest', range(61), J['liar']['trim'][:61], 's', '--')], (0, 60), (0, 62), range(0, 61, 10), range(0, 61, 20), 2)
    bars('chart_row', (4.6, 2.0), 'Lowest speed of each robot (m/s)', 'Place in the row', [str(i) for i in range(1, 9)], [('looks only at the one in front', J['chain_front']['vmin'], 'a'), ('also hears the first one', J['chain_leader']['vmin'], 's')], 0.78, '{:.2f}', 2, 6)
    k = [1, 2, 3, 4, 6, 8, 12]
    chart('chart_team_size', H, 'Times faster than one robot', 'Robots', [('', k, k, 'g', '--'), ('', k, [O[str(i)]['faster'] for i in k], 's')], (0, 12), (0, 12.2), range(0, 13, 2), range(0, 13, 2))
    p = [70, 84.5, 92.7, 96.7, 98.6]
    bars('chart_echo', H, '“There is a wall” (%)', 'Echoes of one measurement', ['0', '1', '2', '3', '4'], [('', p, 'saaaa')], 114, '{:.0f}')
    T = [r for r in J['team'] if r[0] <= 100]
    chart('chart_common', H, 'Error of the average (m)', 'Robots that measure', [('', col(T, 0), col(T, 3), 's'), ('', col(T, 0), col(T, 4), 'a', '--')], (0, 100), (0, 1.5), range(0, 101, 20), (0, 0.5, 1, 1.5))
    x = [50 * i for i in range(41)]
    chart('chart_learning', W, 'Tests in which both arrive (%)', 'Rounds of practice', [('two separate learners', x, pc(L['ind'][:41]), 'a'), ('one brain for both', x, pc(L['joint'][:41]), 't', '--')], (0, 2000), (0, 102), range(0, 2001, 500), range(0, 101, 25), 2)
    bars('chart_partners', (4.6, 2.0), 'Pairs in which both arrive (%)', '', ['its own\npartner', 'stranger,\nsame custom', 'stranger,\nother custom', 'after 20\npartners', 'rule that\nall know'], [('', [100, 93, 50, 92, 97], 'ksast')], 114)
    bars('chart_repair', W, 'Robots that arrive within 60 seconds (of 10)', 'Messages that get lost', ['none', '50%', '80%', '90%'], [('where the neighbour was', [10, 6.1, 1.8, 2.3], 'a'), ('where the neighbour is now', [10, 10, 10, 8.0], 's')], 11.6, leg=2)
    S = J['string']
    m = [i for i, w in enumerate(S['w']) if w <= 3]
    chart('chart_swing', W, 'Part of a swing that is passed on', 'Frequency of the swing (rad/s)', [('', [S['w'][i] for i in m], [S['front'][i] for i in m], 'a'), ('', [0, 3], [1, 1], 'g', '--')], (0, 3), (0, 1.5), (0, 0.5, 1, 1.5, 2, 2.5, 3), (0, 0.5, 1, 1.5))
