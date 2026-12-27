"""Figures of the book chapter A6: the opening picture, still pictures of the slides, single frames of the animations, charts as PDF.

.venv/bin/python A6/A6_book_figures.py            all, after the animations, the pictures and the number scripts
.venv/bin/python A6/A6_book_figures.py charts     only the charts
Output: ../book/fig/A6/
"""

import json
import os
import shutil
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'A6') + '/'
os.makedirs(OUT, exist_ok=True)
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]

FRAMES = {  # animation: frame, −1 is the last one
    'opening_three_arms': -1, 'topic1_three_rests': -1, 'topic1_motor_bowl': -1, 'topic1_sticks': 80, 'topic2_speed_and_push': 28, 'topic2_state': -1,
    'topic3_shower': -1, 'topic3_late_look': 60, 'topic3_ages': -1, 'topic5_two_pushes': -1,
}  # fmt: skip
PICTURES = (
    'topic2_read_curve topic3_map_one topic3_map_three topic3_slow_loop topic4_four_kinds topic4_shaking topic4_three_zones topic4_waterbed topic5_point_of_no_return '
    'topic5_start_map topic6_one_test topic6_margins topic6_random_arms G1_line G1_cart G2_pole_map G2_poles_arm G3_open_loop G3_distance G4_two_poles '
    'G5_bowl_with_rim G5_safe_and_true G6_caught G9_gear_play exercise_panel_predict exercise_panel_run exercise_panel_map'
).split()

if do('frames'):
    shutil.copy(f'{ROOT}/pictures/A6_title_picture.jpg', OUT + 'hero.jpg')
    shutil.copy(f'{ROOT}/pictures/A6_exercise_world.jpg', OUT + 'exercise_world.jpg')
    small = lambda im, n: im.convert('RGB').quantize(200, dither=Image.Dither.NONE).save(f'{OUT}{n}.png', optimize=True)
    for n, k in FRAMES.items():
        im = Image.open(f'{ROOT}/animations/A6_{n}.gif')
        im.seek(k % im.n_frames)
        small(im.copy(), n)
    for n in PICTURES:
        small(Image.open(f'{ROOT}/pictures/A6_{n}.png'), n)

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


def bars(name, title, labels, values, col, xt='', size=(2.72, 2.0), fmt='{:.1f}'):
    f, a = plt.subplots(figsize=size)
    r = a.bar(range(len(values)), values, color=col, width=0.62)
    a.bar_label(r, [fmt.format(v) for v in values], fontsize=8, padding=2)
    a.set_xticks(range(len(values)), labels)
    a.set_yticks([])
    a.spines['left'].set_visible(False)
    a.set_ylim(0, max(values) * 1.14)
    finish(f, a, title, xt, name, size)


if do('charts'):
    load = lambda n: json.load(open(f'{ROOT}/A6/{n}.json'))
    J, J1, J2, J3 = load('A6_slide_data'), load('A6_chart_data'), load('A6_go_deeper_data'), load('A6_more_data')
    three = lambda q: [('empty', q[0], S), ('0.5 kg', q[1], T), ('1 kg', q[2], A)]
    chart('topic1_how_strong', 'Angle beside the top (°)', [i * 0.05 for i in range(120)], [('P = 2', J1['upright_2'], A), ('P = 3', J1['upright_3'], M), ('P = 5', J1['upright_5'], G)], ylim=(-10, 120))
    chart('topic1_load', 'Angle of the arm that gets 1 kg (°)', J['sum_t'], [('P and D', J['sum'][0], A), ('P, I and D', J['sum'][1], S)], ylim=(-14, 2), line=0)
    chart('topic2_damping', 'Angle above the target (°)', J['damp_t'], [('D = 0.5', J['damp'][0], A), ('D = 3', J['damp'][1], G), ('D = 15', J['damp'][2], T)], ylim=(-15, 20), line=0)
    chart('topic2_three_loads', 'Angle after the push (°)', J['push_t'], three(J['push']), 'Time after the push (s)', ylim=(-8, 4), xlim=(0, 1.6), line=0)
    chart('topic2_sum', 'Angle with 1 kg after the push (°)', J['ki_t'], [('I = 40', J['ki'][0], S), ('I = 200', J['ki'][1], A)], 'Time after the push (s)', ylim=(-26, 26), xlim=(0, 4), line=0)
    chart('topic3_energy', 'Energy per swing (J/rad²)', J['en_ms'], [('in: P and I', J['en_in'], A), ('out: D and friction', J['en_out'], T)], 'Age of the data (ms)', ylim=(-100, 250), ncol=2)
    chart('topic3_let_go', 'Angle of the empty hand (°)', J['let_t'], [('', J['let'], S)], 'Time after the push (s)', ylim=(-14, 14), xlim=(0, 3.5), line=0, xticks=[0, 1, 2, 3])
    bars('topic4_noise', 'Jumps of the torque (Nm)', ['Strength 1', 'Strength 3', '1, with filter'], J['noise'], S)
    bars('topic4_known', 'How far the hand sinks (°)', ['knows nothing', 'guesses 0.8 kg', 'knows 1 kg'], [abs(v) for v in J['known']], T)
    chart('topic5_windup', 'Angle of the arm, target 45° (°)', J3['windup_t'], [('stops adding', J3['windup'][0], G), ('goes on adding', J3['windup'][1], A)], 'Time after the push (s)', ylim=(20, 80), xlim=(0, 3), ncol=2, line=45)
    bars('topic6_thousand', 'How many of 1,000 different arms work', ['0.25', '0.35', '0.5', '0.7', '1', '1.4', '2', '3', '4'], [90, 272, 556, 926, 1000, 981, 894, 680, 476], G, 'Strength of all corrections', (3.7, 2.1), '{:,.0f}')
    chart('topic6_rule', 'Our rule, data 70 ms old: angle (°)', J3['full_t'], three(J3['full_rule']), size=(3.7, 2.3), ylim=(-33, 16), line=0)
    chart('topic6_every_month', 'Past the target after the push (°)', J['age'], three([[v[i] for v in J['age_past']] for i in range(3)]), 'Age of the data (ms)', ylim=(0, 5), xlim=(20, 50))
    x = [v[0] for v in J2['loop_time']]
    chart('G2_loop_time', 'Largest |λ| of the arm of A2', x, [('largest eigenvalue', [v[1] for v in J2['loop_time']], T), ('limit', [1] * len(x), A)], 'Loop time (ms)', xlim=(0, 120), ylim=(0.6, 1.6), ncol=2)
    chart('G3_waterbed', 'ln of (angle with ÷ without control)', J['S_f'], [('strength 1', J['S_ln'][0], A), ('strength 3', J['S_ln'][1], T)], 'Frequency (Hz), linear', xlim=(0, 25), ylim=(-4, 2), ncol=2, line=0)
    k = [i for i, v in enumerate(J['T_f']) if v <= 12]
    chart('G7_allowed_error', 'Error of the model that is allowed', [J['T_f'][i] for i in k], [('strength 1', [J['T_allow'][0][i] for i in k], A), ('strength 3', [J['T_allow'][1][i] for i in k], T)], 'Frequency (Hz)', xlim=(0, 12), ylim=(0, 5), ncol=2)
    chart('G9_play', 'Straight up, strength 2 (°)', J3['play_t'], [('1° of play', [v - 90 for v in J3['G9_90_play']], A), ('no play', [v - 90 for v in J3['G9_90_none']], T)], ylim=(-4, 2), xlim=(0, 3), ncol=2)
    chart('G9_dry_friction', 'Beside the target (°)', J3['dry_t'], [('I = 0', J3['dry_0'], A), ('I = 40', J3['dry_40'], S)], ylim=(-2, 1), xlim=(1, 39.8), ncol=2, line=0)
print(len(os.listdir(OUT)), 'files in book/fig/A6')
