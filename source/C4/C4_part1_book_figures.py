"""Figures of the book chapter C4_1: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python C4/C4_part1_book_figures.py [frames] [charts]      -> ../book/fig/C4_1/

Needs the finished animations and pictures of C4, part 1, and C4_part1_chart_data.json.
hero.jpg and night.png (the exercise in Webots) are older and are not made here."""

import json
import os
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'C4_1') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]

# pictures that are used as they are
PICTURES = [
    'opening_known.png', 'opening_example.png', 'topic1_five.png', 'topic1_beam.png', 'topic1_cells.png', 'topic1_metro.png', 'topic1_words.png', 'topic2_turn.png',
    'topic2_before_after.png', 'topic2_wrong_loop.png', 'topic3_mapfile.png', 'topic3_weigh.png', 'topic3_draw.png', 'topic3_twins.png', 'topic3_arrows.png',
    'topic4_doors.png', 'topic4_foot.png', 'topic4_rules.png', 'G2_tree.png', 'G3_line.png', 'G3_search.png', 'G4_matrix.png', 'G5_robust.png', 'G6_field.png', 'G7_turned.png',
    'G8_circles.png',
]
# (animation, place in the animation from 0 to 1, name in the book); 0 is the first frame, which shows the end of the story
FRAMES = [
    ('opening_scan', 0, 'opening_scan.png'),
    ('topic1_grid', 0, 'topic1_grid.png'),
    ('topic1_voxels', 0.5, 'topic1_points.png'),
    ('topic1_voxels', 0, 'topic1_voxels10.png'),
    ('topic2_wheels', 0, 'topic2_wheels.png'),
    ('topic2_springs', 0.35, 'topic2_springs_tight.png'),
    ('topic2_springs', 0, 'topic2_springs_relaxed.png'),
    ('topic3_run', 0.35, 'topic3_run_two.png'),
    ('topic3_run', 0, 'topic3_run_one.png'),
    ('topic3_carried', 0, 'topic3_carried.png'),
    ('topic3_tf', 0, 'topic3_tf.png'),
    ('topic4_layers', 0, 'topic4_layers.png'),
    ('topic4_person', 0, 'topic4_person.png'),
    ('topic4_motions', 0, 'topic4_motions.png'),
]
P = 'C4_part1_'


def white(im):
    im = im.convert('RGBA')
    w = Image.new('RGBA', im.size, 'white')
    w.alpha_composite(im)
    return w.convert('RGB')


def save(im, out):
    im.quantize(200, dither=Image.Dither.NONE).save(FIG + out, optimize=True)


def frame(name, at):
    im = Image.open(f'{ROOT}/animations/{P}{name}.gif')
    im.seek(min(im.n_frames - 1, int(at * im.n_frames)))
    return white(im)


if do('frames'):
    for f in PICTURES:
        save(white(Image.open(f'{ROOT}/pictures/{P}{f}')), f)
    for a, at, out in FRAMES:
        save(frame(a, at), out)
    # scan matching: the frame with the largest distance between the scans (the first guess) and the result
    im = Image.open(f'{ROOT}/animations/{P}topic2_match.gif')
    for k, out in ((22, 'topic2_match_guess.png'), (0, 'topic2_match_done.png')):
        im.seek(k)
        save(white(im), out)
    print(len(PICTURES) + len(FRAMES) + 2, 'pictures')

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
        f.savefig(FIG + name + '.pdf')  # no tight box: charts side by side keep the same size
        plt.close(f)
        print(name)

    J = json.load(open(ROOT + '/C4/C4_part1_chart_data.json'))
    c, d, k = J['cell'], J['drift'], J['cost']
    chart('chart_cell', (2.7, 1.75), 'Probability of a wall in one square (%)', 'Beams', [('', c['n'], c['p'], 'a')], (0, c['n'][-1]), (0, 100), range(0, c['n'][-1] + 1, 2), range(0, 101, 25))
    m = lambda v: [x / 100 for x in v]
    chart('chart_drift', (3.6, 2.0), 'Error of the place (m)', 'Way (m)', [('wheels only', d['s'], m(d['wheels']), 'a'), ('every scan matched with the one before', d['s'], m(d['scan']), 's', '--')], (0, 31), (0, 3), range(0, 31, 5), range(4), 2)
    chart('chart_cost', (3.6, 2.0), 'Cost of a square', 'Distance from the wall (m)', [('scaling factor 3', [0, 0.22] + k['d'], [253, 253] + k['k3'], 's'), ('scaling factor 10', [0, 0.22] + k['d'], [253, 253] + k['k10'], 'a', '--')], (0, 1), (0, 260), (0, 0.2, 0.4, 0.6, 0.8, 1), range(0, 251, 50), 2)
    xy = lambda A, i: [r[i] for r in A]
    A, B = J['basin_m'], J['basin_deg']
    chart('chart_basin_m', (2.7, 1.75), 'Right results (%)', 'First guess shifted by (m)', [('', xy(A, 0), xy(A, 1), 's')], (0, 2), (0, 102), (0, 0.5, 1, 1.5, 2), range(0, 101, 25))
    chart('chart_basin_deg', (2.7, 1.75), 'Right results (%)', 'First guess turned by (degrees)', [('', xy(B, 0), xy(B, 1), 'a')], (0, 60), (0, 102), range(0, 61, 10), range(0, 101, 25))
