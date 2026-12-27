"""Figures of the book chapter E6: the opening picture, still pictures of the slides, single frames of the animations, charts as PDF.

.venv/bin/python E6/E6_book_figures.py            all, after the pictures, the animations and the runs in Webots
.venv/bin/python E6/E6_book_figures.py charts     only the charts
Output: ../book/fig/E6/
"""

import json
import os
import shutil
import statistics as st
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'E6') + '/'
os.makedirs(OUT, exist_ok=True)
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]

FRAMES = {'opening_who_sent_it': -1, 'topic1_layers': -1, 'topic3_seal': -1, 'topic4_update': -1, 'exercise_two_runs': -1}  # animation: frame, −1 is the last one
PICTURES = (
    'topic1_four_things topic1_safety_and_security topic1_all_doors topic1_zones topic2_name_is_no_proof topic2_one_key_or_own_keys topic2_least_rights topic2_a_right_ends '
    'topic3_checksum topic3_old_command topic3_seal_first topic3_new_battery topic3_two_keys topic4_versions topic4_chain topic5_lowest_layer topic6_long_life topic6_report_clock '
    'exercise_day exercise_panel_predict exercise_panel_map G2_zones G4_clock_of_33 G5_chain_of_certificates G6_window G9_key_roles G10_way_of_a_report G11_chain_of_lines G12_dates'
).split()

if do('frames'):
    shutil.copy(f'{ROOT}/pictures/E6_title_picture.jpg', OUT + 'hero.jpg')
    shutil.copy(f'{ROOT}/pictures/E6_exercise_world.jpg', OUT + 'exercise_world.jpg')
    small = lambda im, n: im.convert('RGB').quantize(200, dither=Image.Dither.NONE).save(f'{OUT}{n}.png', optimize=True)
    for n, k in FRAMES.items():
        im = Image.open(f'{ROOT}/animations/E6_{n}.gif')
        im.seek(k % im.n_frames)
        small(im.copy(), n)
    for n in PICTURES:
        small(Image.open(f'{ROOT}/pictures/E6_{n}.png'), n)

for s in ('Regular', 'Medium', 'Bold', 'Italic'):
    fm.fontManager.addfont(f'{os.path.dirname(ROOT)}/book/fonts/FiraSans-{s}.ttf')
INK, GREY = '#17212B', '#5F6E7B'
S, T, A, M, G = '#0B8A8F', '#5B51B8', '#E4572E', '#F2A93B', '#2E9E5B'
plt.rcParams.update({'font.family': 'Fira Sans', 'font.size': 8, 'axes.edgecolor': GREY, 'axes.linewidth': 0.6, 'xtick.color': GREY, 'ytick.color': GREY, 'axes.labelcolor': INK,
                     'text.color': INK, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'pdf.fonttype': 42, 'axes.unicode_minus': True})  # fmt: skip


def finish(f, a, title, xt, name, legend=0):
    a.set_title(title, loc='left', fontsize=8, color=INK, pad=6)
    if xt:
        a.set_xlabel(xt, fontsize=7.5, color=GREY)
    a.set_axisbelow(True)
    for k in ('top', 'right'):
        a.spines[k].set_visible(False)
    a.tick_params(length=2.5, labelsize=7.5)
    f.tight_layout(pad=0.3)
    if legend:
        f.subplots_adjust(bottom=f.subplotpars.bottom + 0.10)
        f.legend(*a.get_legend_handles_labels(), loc='lower center', ncol=legend, frameon=False, fontsize=7.5, handlelength=2.3, columnspacing=1.2, borderaxespad=0.0, handletextpad=0.5)
    f.savefig(OUT + name + '.pdf')
    plt.close(f)
    print(name + '.pdf')


def barh(names, series, title, name, size, hi, legend=0):
    """series: [(label, values, colour)]"""
    f, a = plt.subplots(figsize=size)
    w = 0.7 / len(series)
    for i, (label, v, col) in enumerate(series):
        y = [k + (i - (len(series) - 1) / 2) * w for k in range(len(names))]
        a.barh(y, v, w * 0.92, color=col, label=label)
        for yy, q in zip(y, v):
            a.text(q + hi * 0.012, yy, f'{q:g}', va='center', fontsize=7.5, color=INK)
    a.set_yticks(range(len(names)), names, color=INK)
    a.invert_yaxis()
    a.set_xlim(0, hi)
    a.xaxis.set_visible(False)
    a.spines['bottom'].set_visible(False)
    a.tick_params(axis='y', length=0)
    finish(f, a, title, '', name, legend)


if do('charts'):
    R = json.load(open(ROOT + '/E6/E6_webots_runs.json'))
    TR = json.load(open(ROOT + '/E6/E6_webots_traces.json'))
    J = json.load(open(ROOT + '/E6/E6_numbers.json'))
    mid = lambda s, k: int(st.median(r[k] for r in R[s].values()) + 0.5)
    n = len(R['1 as delivered'])
    barh(['No check', 'List of names', 'Checksum', 'Seal with a key'], [('', [mid(s, 'wrong') for s in ('1 as delivered', '2 names', '3 checksum', '3 key')], A)],
         f'Wrong commands accepted in one run (median of {n} days)', 'topic3_groups', (4.4, 1.55), 190)
    four = ['1 as delivered', '5 only the checks', '6 lowest layer', '5 checks and lowest layer']
    barh(['No protection', 'Only the checks', 'Only the lowest layer', 'Both'],
         [('days without a touch', [sum(r['touches'] == 0 for r in R[s].values()) for s in four], S), ('days with tea in time', [sum(r['end'] == 'arrived' for r in R[s].values()) for s in four], M)],
         f'Days out of {n}', 'topic5_result', (4.6, 2.3), n * 1.1, 2)
    f, a = plt.subplots(figsize=(4.5, 2.0))
    for s, col, lab, ls in (('5 only the checks', A, 'only the checks', '-'), ('5 checks and lowest layer', S, 'checks and lowest layer', (0, (5, 1.5)))):
        q = [p for p in TR[s + ' | day 1']['track'] if 30 <= p[0] <= 42]
        a.plot([p[0] for p in q], [p[4] for p in q], color=col, lw=1.4, label=lab, ls=ls)
    a.set_xlim(30, 42), a.set_ylim(0, 1.6)
    finish(f, a, 'Speed of the cart in m/s, day 1', 'Time in s', 'topic5_sleeve', 2)
    L = TR['5 checks and lowest layer | day 1']['lines']
    t = [k * 0.1 for k in range(471)]
    f, a = plt.subplots(figsize=(4.5, 1.9))
    a.plot(t, [sum(1 for q in L if q[2] and x - 2.001 <= q[0] <= x + 0.001) for x in t], color=A, lw=1.4, label='refused messages in the last 2 s')
    a.plot([0, 47], [10, 10], color=GREY, lw=1.0, ls=(0, (4, 1.5)), label='limit: call a person')
    a.set_xlim(0, 47), a.set_ylim(0, 25)
    finish(f, a, 'Refused messages in the last two seconds, day 1', 'Time in s', 'topic5_notice', 2)
    f, a = plt.subplots(figsize=(3.9, 1.8))
    ks = ['2', '3', '4', '5', '10']
    v = [J['alarm'][k]['intervals_in_8_hours'] for k in ks]
    a.bar(ks, v, 0.6, color=S)
    for i, q in enumerate(v):
        a.text(i, q + 15, f'{q:.0f}' if q > 20 or q < 0.01 else f'{q:.1f}', ha='center', fontsize=7.5)
    a.set_ylim(0, 960)
    a.yaxis.set_visible(False)
    a.spines['left'].set_visible(False)
    finish(f, a, 'Two-second intervals that reach the limit, in eight hours', 'Limit: refused messages within two seconds', 'G11_alarm')
