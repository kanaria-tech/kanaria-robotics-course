"""Figures of the book chapter C9: the opening picture, still pictures of the slides, single frames of the animations, charts as PDF.

.venv/bin/python C9/C9_book_figures.py            all, after the animations, the pictures and the number scripts
.venv/bin/python C9/C9_book_figures.py charts     only the charts
Output: ../book/fig/C9/
"""

import json
import os
import shutil
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'C9') + '/'
os.makedirs(OUT, exist_ok=True)
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]

FRAMES = {  # animation: frame, −1 is the last one
    'opening_one_ride': 62, 'topic1_bus': -1, 'topic2_takeover': -1, 'topic3_indicator': 78, 'topic3_position': 95, 'topic3_wider': -1, 'topic4_many_plans': 0,
    'topic4_parked_cars': -1, 'topic4_three_gaps': 89, 'topic4_unseen': 12, 'topic5_recording_and_road': -1, 'topic6_rides': -1,
}  # fmt: skip
PICTURES = (
    'topic1_standing_still topic2_roles topic2_where_to_stop topic3_layers topic3_pixels topic4_lane_change topic5_three_ways topic6_width '
    'G1_slip G2_errors G4_road_coordinates G6_two_futures G7_worst_case G8_room_in_the_lane G12_weights exercise_panel_predict exercise_panel_run exercise_panel_results'
).split()


def cut_empty(im):
    """without the empty rows at the bottom of a picture"""
    a = np.asarray(im.convert('RGB')).astype(int)
    full = np.abs(a - a[-1, 0]).max(axis=(1, 2)) > 12
    return im.crop((0, 0, im.size[0], min(im.size[1], int(np.nonzero(full)[0][-1]) + 14)))


if do('frames'):
    shutil.copy(f'{ROOT}/pictures/C9_title_picture.jpg', OUT + 'hero.jpg')
    small = lambda im, n: cut_empty(im.convert('RGB')).quantize(200, dither=Image.Dither.NONE).save(f'{OUT}{n}.png', optimize=True)
    for n, k in FRAMES.items():
        im = Image.open(f'{ROOT}/animations/C9_{n}.gif')
        im.seek(k % im.n_frames)
        small(im.copy(), n)
    for n in PICTURES:
        small(Image.open(f'{ROOT}/pictures/C9_{n}.png'), n)
    im = Image.open(f'{ROOT}/animations/C9_exercise_webots.gif')
    im.seek(20)
    im.convert('RGB').save(OUT + 'exercise_world.jpg', quality=90)

for s in ('Regular', 'Medium', 'Bold', 'Italic'):
    fm.fontManager.addfont(f'{os.path.dirname(ROOT)}/book/fonts/FiraSans-{s}.ttf')
INK, GREY, LIGHT = '#17212B', '#5F6E7B', '#D9DFE4'
S, T, A, M, G = '#0B8A8F', '#5B51B8', '#E4572E', '#F2A93B', '#2E9E5B'
plt.rcParams.update({'font.family': 'Fira Sans', 'font.size': 8, 'axes.edgecolor': GREY, 'axes.linewidth': 0.6, 'xtick.color': GREY, 'ytick.color': GREY, 'axes.labelcolor': INK,
                     'text.color': INK, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'pdf.fonttype': 42, 'axes.unicode_minus': True})  # fmt: skip
STYLE = ['-', (0, (4, 1.5)), (0, (1.1, 1.1)), (0, (6, 1.3, 1.1, 1.3))]


def finish(f, a, title, xt, name, size, n=0, ncol=3):
    a.set_title(title, loc='left', fontsize=8, color=INK, pad=6)
    a.set_xlabel(xt, fontsize=7.5, color=GREY)
    a.set_axisbelow(True)
    for k in ('top', 'right'):
        a.spines[k].set_visible(False)
    a.tick_params(length=2.5, labelsize=7.5)
    f.tight_layout(pad=0.3)
    if n > 1:
        f.subplots_adjust(bottom=f.subplotpars.bottom + (0.115 * -(-n // ncol) + 0.02) * 2.3 / size[1])
        f.legend(*a.get_legend_handles_labels(), loc='lower center', ncol=ncol, frameon=False, fontsize=7.5, handlelength=2.3, columnspacing=1.2, borderaxespad=0.0, handletextpad=0.5)
    f.savefig(OUT + name + '.pdf')
    plt.close(f)
    print(name + '.pdf')


def chart(name, title, x, series, xt='Time (s)', size=(2.72, 2.3), xlim=None, ylim=None, ncol=3, line=None, yticks=None, xticks=None):
    """series: (label, y values, colour). Each curve has its own line style, so that the chart can be read without colours. line: a height with a thin green line"""
    f, a = plt.subplots(figsize=size)
    if line is not None:
        a.axhline(line, color=G, lw=0.9, ls=(0, (3, 2)), zorder=1)
    for i, (lab, y, col) in enumerate(series):
        a.plot(x, y, color=col, lw=1.4, ls=STYLE[i % 4], label=lab)
    a.grid(axis='y', color=LIGHT, lw=0.5)
    a.set_xlim(*(xlim or (x[0], x[-1])))
    if ylim:
        a.set_ylim(*ylim)
    if yticks is not None:
        a.set_yticks(yticks)
    if xticks is not None:
        a.set_xticks(xticks)
    finish(f, a, title, xt, name, size, len(series), ncol)


if do('charts'):
    load = lambda n: json.load(open(f'{ROOT}/C9/C9_{n}.json'))
    N, R = load('numbers'), load('rides')

    # the way until the car stands: two parts
    sp = ['30 km/h', '50 km/h', '90 km/h', '120 km/h']
    v = [N['stop'][f'{k}, 0.5 s, 7'] for k in sp]
    size = (2.72, 2.3)
    f, a = plt.subplots(figsize=size)
    a.bar(range(4), [q[0] for q in v], color=T, width=0.62, label='reacting')
    a.bar(range(4), [q[1] for q in v], bottom=[q[0] for q in v], color=A, width=0.62, label='braking', hatch='////', edgecolor='white', lw=0)
    for i, q in enumerate(v):
        a.text(i, q[2] + 2, f'{q[2]:.0f} m', ha='center', fontsize=8)
    a.set_xticks(range(4), [k.split()[0] for k in sp])
    a.set_yticks([])
    a.spines['left'].set_visible(False)
    a.set_ylim(0, 108)
    finish(f, a, 'Way until the car stands, dry road', 'Speed (km/h)', 'topic1_stop', size, 2)

    # the highest speed from which the car stands within its view
    x = np.linspace(1, 40, 80)
    top = lambda d, r: (-r + np.sqrt(r * r + 2 * d / 7)) * 7 * 3.6
    assert abs(top(10, 0.5) - 32) < 0.6 and abs(top(10, 1.5) - 19) < 0.6
    chart('topic4_sight', 'Highest speed (km/h)', x, [('reaction 0.5 s', top(x, 0.5), S), ('reaction 1.5 s', top(x, 1.5), A)], 'Free view (m)', xlim=(0, 40), ylim=(0, 80), ncol=2)

    # what a careful car costs
    g = ['3.0', '3.5', '4.0', '4.5', '5.0', '5.5', '6.0', '7.0', '8.0']
    size = (3.7, 2.4)
    f, a = plt.subplots(figsize=size)
    a.plot([R['gap' + k]['wait'] for k in g], [R['gap' + k]['hard'] for k in g], '-o', color=A, lw=1.4, ms=3.6)
    for k in g:
        if k != '7.0':
            q = R['gap' + k]
            a.annotate(f'{float(k):g} s', (q['wait'], q['hard']), xytext=(5, 2) if q['hard'] > 5 else (-2, 5), textcoords='offset points', fontsize=7.5)
    a.grid(axis='y', color=LIGHT, lw=0.5)
    a.set_xlim(0, 25)
    a.set_ylim(0, 60)
    finish(f, a, 'Rides in which the driver behind brakes hard (%)', 'Average waiting time (s)', 'topic4_cost', size)

    t = [0.05 * i for i in range(len(N['yaw']['90']))]
    chart('G1_yaw', 'Turning rate after a step of the steering (°/s)', t, [(f'{k} km/h', N['yaw'][k], c) for k, c in (('30', S), ('90', T), ('120', A))], ylim=(0, 8), xlim=(0, 2))
    c = N['lane_curves']
    t = [0.1 * i for i in range(len(c['feedback']))]
    names = (('feedback', 'errors only', A), ('with feedforward', 'bend known', G), ('feedforward, 0.3 s late', 'known, 0.3 s late', T))
    chart('G2_lane', 'Distance from the middle of the lane (m)', t, [(b, c[k], q) for k, b, q in names], ylim=(-1, 0.2), xlim=(0, 8), ncol=2, line=0)
    x = list(range(1, 11))
    chart('G3_column', 'Largest loss of speed (km/h)', x, [('2 s, quick', N['column_long']['dip'], G), ('0.8 s, lazy', N['column_short']['dip'], A)], 'Place in the row', ylim=(0, 16), ncol=2, xticks=[1, 4, 7, 10])
    x = np.linspace(2, 9, 60)
    W = lambda q, g: (np.exp(q * g / 3600) - 1) / (q / 3600) - g
    assert abs(W(700, 6) - 5.4) < 0.1 and abs(W(1400, 6) - 17.9) < 0.1
    chart('G5_wait', 'Average waiting time (s)', x, [('400', W(400, x), G), ('700', W(700, x), S), ('1,400 cars per hour', W(1400, x), A)], 'Gap that we ask for (s)', ylim=(0, 40), xlim=(2, 9))
print(len(os.listdir(OUT)), 'files in book/fig/C9')
