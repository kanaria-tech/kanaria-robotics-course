"""Figures of the book chapter D4_1: frames of the animations, still pictures, and the charts drawn again for paper.

    .venv/bin/python D4/D4_part1_book_figures.py      -> ../book/fig/D4_1/

Needs the finished animations and pictures of D4, part 1, and the measured values in the JSON files of this folder.
"""
import json
import os

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'D4_1') + '/'


def frame(f, k=0):
    im = Image.open(os.path.join(ROOT, f))
    if k:
        im.seek(min(k, im.n_frames - 1))
    return im.convert('RGB')


# (file, frame of an animation, name in the book). The first frame of these animations shows the end.
for f, k, name in [
    ('pictures/D4_part1_opening_wires.png', 0, 'opening_wires'),
    ('animations/D4_part1_opening_restart.gif', 0, 'opening_restart'),
    ('animations/D4_part1_opening_two_seconds.gif', 0, 'opening_two_seconds'),
    ('pictures/D4_part1_topic1_four_words.png', 0, 'topic1_four_words'),
    ('animations/D4_part1_topic1_grid.gif', 50, 'topic1_grid'),
    ('animations/D4_part1_topic2_ruler.gif', 100, 'topic2_ruler_8'),
    ('animations/D4_part1_topic2_ruler.gif', 40, 'topic2_ruler_3'),
    ('animations/D4_part1_topic2_calibration.gif', 0, 'topic2_calibration'),
    ('pictures/D4_part1_topic2_two_filters.png', 0, 'topic2_two_filters'),
    ('animations/D4_part1_topic2_pruning.gif', 0, 'topic2_pruning'),
    ('pictures/D4_part1_slide24_topic2_digit.png', 0, 'topic2_digit'),
    ('pictures/D4_part1_topic4_train.png', 0, 'topic4_train'),
    ('animations/D4_part1_topic4_late.gif', 0, 'topic4_late'),
    ('animations/D4_part1_topic4_timer.gif', 0, 'topic4_timer'),
    ('animations/D4_part1_topic4_three_jobs.gif', 0, 'topic4_three_jobs'),
    ('pictures/D4_part1_topic4_camera_worst.png', 0, 'topic4_camera_worst'),
    ('animations/D4_part1_topic4_key.gif', 0, 'topic4_key'),
    ('pictures/D4_part1_topic4_sleep.png', 0, 'topic4_sleep'),
    ('pictures/D4_part1_exercise_luck.png', 0, 'exercise_luck'),
    ('pictures/D4_part1_G1_roofline.png', 0, 'G1_roofline'),
    ('pictures/D4_part1_G4_staircase.png', 0, 'G4_staircase'),
    ('pictures/D4_part1_G6_two_of_four.png', 0, 'G6_two_of_four'),
    ('pictures/D4_part1_G8_two_rules.png', 0, 'G8_two_rules'),
]:
    im = frame(f, k)
    im.save(FIG + name + '.png', optimize=True)
    print(name, im.size)

# the exercise: the push, 0.5 s later, on the floor
a = [frame('animations/D4_part1_slide38_simulation_ex1b.gif', k).crop((100, 170, 620, 507)) for k in (30, 40, 0)]
w, h = a[0].size
strip = Image.new('RGB', (3 * w + 24, h), 'white')
for i, q in enumerate(a):
    strip.paste(q, (i * (w + 12), 0))
strip.save(FIG + 'exercise.png', optimize=True)

# the control panel of the exercise, from D4_shared_panel_pictures.py
for k in ('first', 'run'):
    im = frame(f'pictures/D4_part1_exercise_panel_{k}.png')
    im = im.resize((im.width * 2 // 3, im.height * 2 // 3), Image.LANCZOS).quantize(200, dither=Image.Dither.NONE)
    im.save(f'{FIG}exercise_panel_{k}.png', optimize=True)
    print('exercise_panel_' + k, im.size)

# the four kinds of computer in one row
b = [Image.open(f'{ROOT}/pictures/D4_part1_slide06_topic1_b{i}.png').convert('RGBA') for i in (1, 2, 3, 4)]
H0 = 320
b = [q.resize((int(q.width * H0 / q.height), H0), Image.LANCZOS) for q in b]
row = Image.new('RGBA', (sum(q.width for q in b) + 3 * 20, H0), (255, 255, 255, 255))
x = 0
for q in b:
    row.alpha_composite(q, (x, 0))
    x += q.width + 20
row.convert('RGB').save(FIG + 'topic1_boards.png', optimize=True)

# ---------------------------------------------------------------- charts
M1 = json.load(open(HERE + '/D4_part1_detector_quantisation.json'))
ML = json.load(open(HERE + '/D4_part1_detector_on_laptop.json'))
M2 = json.load(open(HERE + '/D4_shared_small_network_experiments.json'))
FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
    font_manager.fontManager.addfont(os.path.join(FONTS, f))
S, T, A, P, G, K, INK = '#0B8A8F', '#5B4FB5', '#E4572E', '#D98E1F', '#667480', '#2E9E5B', '#16202A'
plt.rcParams.update({
    'font.family': 'Fira Sans', 'font.size': 7.4, 'pdf.fonttype': 42, 'axes.linewidth': 0.6, 'axes.edgecolor': G, 'text.color': INK,
    'axes.labelcolor': G, 'xtick.color': G, 'ytick.color': G, 'xtick.major.width': 0.5, 'ytick.major.width': 0.5, 'lines.linewidth': 1.1,
    'axes.spines.top': False, 'axes.spines.right': False, 'legend.frameon': False, 'axes.axisbelow': True,
})


def save(fig, name):
    fig.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
    plt.close(fig)
    print(name)


def label(ax, xs, vs, fmt='{:.0f}', d=1.0, **o):
    for x_, v in zip(xs, vs):
        ax.text(x_, v + d, fmt.format(v), ha='center', va='bottom', weight='medium', color=INK, **o)


def bare(ax):
    ax.spines['left'].set_visible(False)
    ax.set_yticks([])
    ax.tick_params(axis='x', length=0)


# energy (Horowitz 2014; one 8-bit multiply-and-add = 0.23 pJ)
fig, ax = plt.subplots(figsize=(4.5, 1.5))
names = ['multiply and add, 8 bits', 'fetch 8 bits, memory on the chip', 'multiply and add, 32 bits', 'fetch 8 bits, main memory', 'fetch 32 bits, main memory']
v = [1, 1.25 / 0.23, 4.6 / 0.23, 162.5 / 0.23, 650 / 0.23]
ax.barh(names, [max(q, 1.06) for q in v], 0.6, color=P)
for i, q in enumerate(v):
    ax.text(max(q, 1.06) * 1.15, i, f'{q:,.0f}', va='center', weight='medium')
ax.set_xscale('log')
ax.set_xlim(1, 12000)
ax.set_xticks([1, 10, 100, 1000], ['1', '10', '100', '1,000'])
ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
ax.invert_yaxis()
ax.tick_params(axis='y', length=0, labelcolor=INK)
save(fig, 'topic1_energy')

# error of the rounding, and speed of the long sum
fig, (a, b) = plt.subplots(1, 2, figsize=(4.9, 1.5), gridspec_kw=dict(width_ratios=[1.45, 1], wspace=0.12))
e = [1.1, 2.3, 4.6, 9.6, 20.4, 48.1]
a.bar(range(6), e, 0.62, color=A)
label(a, range(6), e, '{:.0f}%')
a.set_xticks(range(6), ['8 bits', '7', '6', '5', '4', '3 bits'])
a.set_ylim(0, 56)
a.set_title('typical error of a weight', fontsize=7.4, color=G)
bare(a)
for i, (n, q, c) in enumerate((('32-bit decimals', (46.6, 20.4), G), ('8-bit whole numbers', (171.7, 82.8), T))):
    xs = [k + (i - 0.5) * 0.36 for k in range(2)]
    b.bar(xs, q, 0.34, color=c, label=n)
    label(b, xs, q, d=3)
b.set_xticks(range(2), ['server', 'laptop'])
b.set_ylim(0, 290)
b.legend(loc='upper right', handlelength=1, borderpad=0, labelspacing=0.3)
b.set_title('billion products per second', fontsize=7.4, color=G)
bare(b)
save(fig, 'topic2_error_and_speed')

# the three detectors on two computers
fig, ax = plt.subplots(1, 2, figsize=(4.9, 1.5), gridspec_kw=dict(wspace=0.1))
D = ('nano', 'tiny', 's')
srv = ([M1[d]['float']['ms'] for d in D], [M1[d]['channel']['ms'] for d in D])
lap = ([9.4, 13.9, 48.2], [10.0, 23.6, 84.8])
for a, q, t in ((ax[0], srv, 'server'), (ax[1], lap, 'laptop')):
    for i, (n, c) in enumerate((('32-bit decimals', G), ('8-bit whole numbers', T))):
        xs = [k + (i - 0.5) * 0.36 for k in range(3)]
        a.bar(xs, q[i], 0.34, color=c, label=n)
        label(a, xs, q[i], d=max(q[0] + q[1]) * 0.015)
    a.set_xticks(range(3), ['YOLOX-nano', 'YOLOX-tiny', 'YOLOX-s'])
    a.set_ylim(0, max(q[0] + q[1]) * 1.13)
    a.set_title(f'milliseconds for one picture, {t}', fontsize=7.4, color=G)
    bare(a)
ax[0].legend(loc='upper left', handlelength=1, borderpad=0, labelspacing=0.3)
save(fig, 'topic2_two_computers')
print('server', srv)

# rounding after or during the training
fig, ax = plt.subplots(figsize=(3.9, 1.5))
for i, (n, q, c) in enumerate((('rounded after the training', M2['bits']['after'][:5], A), ('trained with rounding', M2['bits']['during'][:5], K))):
    xs = [k + (i - 0.5) * 0.36 for k in range(5)]
    ax.bar(xs, q, 0.34, color=c, label=n)
    label(ax, xs, q, d=0.4)
ax.set_xticks(range(5), ['8 bits', '6', '5', '4', '3 bits'])
ax.set_ylim(70, 107)
ax.legend(loc='upper right', handlelength=1, borderpad=0, ncols=2, bbox_to_anchor=(1, 1.06))
bare(ax)
save(fig, 'topic2_practice')

# answer of the teacher
fig, ax = plt.subplots(figsize=(2.7, 1.25))
p = [100 * q for q in M2['soft']['p']]
ax.bar(range(10), p, 0.7, color=T)
label(ax, range(10), p, d=0.6)
ax.set_xticks(range(10))
ax.set_ylim(0, 31)
bare(ax)
save(fig, 'topic2_teacher')

# worst delay on a Raspberry Pi 5 (Giacomossi et al. 2026, Table 4)
fig, ax = plt.subplots(figsize=(3.9, 1.5))
for i, (n, q, c) in enumerate((('ordinary kernel', (8.626, 1.848, 0.443), G), ('PREEMPT_RT', (9.015, 0.224, 0.197), S))):
    xs = [k + (i - 0.5) * 0.36 for k in range(3)]
    ax.bar(xs, q, 0.34, color=c, label=n)
    label(ax, xs, q, '{:.1f}', d=0.12)
ax.axhline(4, color=A, lw=0.8, ls='--')
ax.text(2.45, 4.15, 'time for one round: 4 ms', color=A, ha='right')
ax.set_xticks(range(3), ['ordinary program', 'real-time priority', 'with deadline'])
ax.set_ylim(0, 10.4)
ax.legend(loc='upper right', handlelength=1, borderpad=0)
bare(ax)
save(fig, 'topic4_pi5')

# G2: signal-to-noise ratio, measured and formula
import math
fig, ax = plt.subplots(figsize=(3.3, 1.45))
bits = [8, 7, 6, 5, 4, 3, 2]
snr = [39.0, 32.8, 26.7, 20.3, 13.8, 6.4, 0.35]
form = [10 * math.log10(0.450**2 / ((2.232 / (2 ** (b - 1) - 1)) ** 2 / 12)) for b in bits]
ax.plot(bits, form, color=G, ls='--', label='formula $s^2/12$')
ax.plot(bits, snr, 'o', color=S, ms=3.4, label='measured')
ax.set_xlabel('bits')
ax.set_ylabel('dB')
ax.set_xticks(bits)
ax.legend(loc='upper left', handlelength=1.6, borderpad=0)
save(fig, 'G2_noise')
print('formula', [round(q, 1) for q in form])

# G8: always safe use of the processor (labels rounded down: just above the limit a job can be late)
fig, ax = plt.subplots(figsize=(3.3, 1.35))
n = list(range(1, 11))
ax.plot(n, [100 * k * (2 ** (1 / k) - 1) for k in n], 'o-', color=S, ms=3)
ax.axhline(100 * math.log(2), color=G, ls='--', lw=0.8)
ax.text(10, 62.5, 'ln 2 = 69.3%', ha='right', color=G)
for k in (1, 2, 3):
    ax.text(k + 0.15, 100 * k * (2 ** (1 / k) - 1) + 1.2, f'{math.floor(1000 * k * (2 ** (1 / k) - 1)) / 10:g}%', weight='medium')
ax.set_ylim(60, 106)
ax.set_xticks(n)
ax.set_xlabel('number of jobs')
ax.set_ylabel('use, %')
save(fig, 'G8_bound')
