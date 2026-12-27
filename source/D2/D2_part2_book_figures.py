"""Figures of the book chapter D2_2: single frames of the animations, still pictures of the slides, and small charts.

    DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib .venv/bin/python D2/D2_part2_book_figures.py      -> ../book/fig/D2_2/

Needs the finished animations and pictures of D2, part 2, and D2/D2_part2_numbers.json (made by D2_part2_numbers.py).
hero.jpg, the opening picture of the chapter, is the title picture of the slides.
"""
import json
import os

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'D2_2') + '/'
N = json.load(open(ROOT + '/D2/D2_part2_numbers.json'))
DENOISE = (17, 50, 0)  # frames of the film for the three pictures: step 2, step 39, step 50


# ---------------------------------------------------------------- frames and pictures: (file, frame of an animation, name in the book)
def frame(f, k=0):
    im = Image.open(os.path.join(ROOT, f))
    if k:
        im.seek(min(k, im.n_frames - 1))
    if im.mode == 'RGBA':
        w = Image.new('RGB', im.size, 'white')
        w.paste(im, mask=im.split()[3])
        im = w
    return im.convert('RGB')


FRAMES = [
    ('pictures/D2_part2_exercise_panel_experiments.png', 0, 'exercise_panel_experiments'),
    ('pictures/D2_part2_exercise_panel_run.png', 0, 'exercise_panel_run'),
    ('animations/D2_part2_simulation_copy.gif', 0, 'exercise'),
    ('animations/D2_part2_topic3_leave.gif', 0, 'topic3_leave'),
    ('pictures/D2_part2_topic3_neighbours.png', 0, 'topic3_neighbours'),
    ('pictures/D2_part2_topic3_ways.png', 0, 'topic3_ways'),
    ('animations/D2_part2_topic3_brake.gif', 0, 'topic3_brake'),
    ('animations/D2_part2_topic4_tree.gif', 0, 'topic4_tree'),
    ('pictures/D2_part2_topic4_heads.png', 0, 'topic4_heads'),
    ('animations/D2_part2_topic4_chunk.gif', 0, 'topic4_chunk'),
    ('animations/D2_part2_topic5_leader.gif', 0, 'topic5_leader'),
    ('pictures/D2_part2_topic5_maps.png', 0, 'topic5_maps'),
    ('animations/D2_part2_topic5_idle.gif', 0, 'topic5_idle'),
    ('animations/D2_part2_topic9_ten.gif', 0, 'topic9_ten'),
    ('pictures/D2_part2_G16_wish.png', 0, 'G16_wish'),
    ('pictures/D2_part2_G18_noise.png', 0, 'G18_noise'),
]
for f, k, name in FRAMES:
    im = frame(f, k)
    im.save(FIG + name + '.png', optimize=True)
    print(name, im.size)

# ---------------------------------------------------------------- charts
FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
    font_manager.fontManager.addfont(os.path.join(FONTS, f))
INK, GRY, ACT, SENSE, THINK, POW, OK = '#16202A', '#667480', '#E4572E', '#0B8A8F', '#5E50B8', '#F0A93B', '#2E9E5B'
PALE = '#E8ECF1'
plt.rcParams.update({'font.family': 'Fira Sans', 'font.size': 7.4, 'pdf.fonttype': 42, 'axes.linewidth': 0.6, 'axes.edgecolor': GRY, 'xtick.color': INK, 'ytick.color': INK, 'axes.labelcolor': INK, 'axes.titlesize': 7.6, 'axes.titleweight': 'medium'})


def clean(ax, xl='', yl='', title=''):
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
    ax.set_title(title, loc='left')
    [ax.spines[s].set_visible(False) for s in ('top', 'right')]
    ax.tick_params(length=2.5, width=0.6)


def save(fig, name):
    fig.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
    plt.close(fig)
    print(name)


def ranges(ax, rows, title='', hi=100):
    """rows: (label, {mean, lo, hi}, colour, text). Bar: average. Black line: lowest to highest result."""
    for i, (label, v, col, text) in enumerate(rows):
        ax.barh(i, hi, 0.62, color=PALE)
        ax.barh(i, v['mean'], 0.62, color=col)
        ax.plot([v['lo'], v['hi']], [i, i], color=INK, lw=0.9)
        [ax.plot([q, q], [i - 0.16, i + 0.16], color=INK, lw=0.9) for q in (v['lo'], v['hi'])]
        ax.text(hi * 1.03, i, text, va='center', weight='medium')
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    ax.set_xticks([])
    [ax.spines[s].set_visible(False) for s in ('top', 'right', 'bottom', 'left')]
    ax.tick_params(axis='y', length=0)
    ax.set_xlim(0, hi * 1.16)
    ax.invert_yaxis()
    ax.set_title(title, loc='left')


# four pairs of the lap
fig, ax = plt.subplots(figsize=(3.9, 1.45))
for i, (bits, v, text) in enumerate([('0000111111110000', '+0.2', 'nearly straight'), ('0111111111000000', '+1.3', 'to the left'), ('0000000111111111', '−1.6', 'to the right'), ('0000011111111110', '−0.3', 'a little to the right')]):
    for k, b in enumerate(bits):
        ax.add_patch(plt.Rectangle((k, i), 0.93, 0.66, color='#6B737D' if b == '1' else '#A9C795', lw=0))
    ax.text(17.2, i + 0.33, v, va='center', weight='medium')
    ax.text(19.6, i + 0.33, text, va='center')
ax.text(0, -0.3, 'What the camera saw', color=SENSE, weight='medium')
ax.text(17.2, -0.3, 'What the teacher did', color=ACT, weight='medium')
ax.set_xlim(0, 26)
ax.set_ylim(3.75, -0.75)
ax.axis('off')
save(fig, 'topic3_pairs')

# mistakes multiply, and where the car is
fig, ax = plt.subplots(1, 2, figsize=(5.4, 1.85), gridspec_kw=dict(wspace=0.32))
t = np.linspace(0, 10, 201)
for p, c, s, y in ((0.99, ACT, '99% right per step', 40), (0.999, SENSE, '99.9% right per step', 97)):
    ax[0].plot(t, 100 * p ** (20 * t), color=c, lw=1.6)
    ax[0].text(4.6 if p < 0.995 else 4.2, y if p < 0.995 else 99, s, color=c, weight='medium')
ax[0].set_ylim(0, 108)
ax[0].set_xlim(0, 10)
clean(ax[0], 'seconds', '', 'Drives without a mistake (%)')
x = np.arange(9)
for v, c, s, xy in ((N['teacher']['calm'], SENSE, 'perfect teacher', (0.35, 82)), (N['teacher']['disturbed'], THINK, 'disturbed teacher', (1.7, 29)), (N['copies']['lap/0']['far'], ACT, 'the 50 copies', (4.1, 11))):
    ax[1].plot(x, v[:9], color=c, lw=1.6)
    ax[1].text(*xy, s, color=c, weight='medium')
ax[1].set_xticks(x[::2], [f'{2 * i}–{2 * i + 2}' for i in x[::2]])
ax[1].set_ylim(0, 100)
clean(ax[1], 'distance from the middle of the road (cm)', '', 'Where is the car? (% of the time)')
save(fig, 'topic3_multiply_and_where')

# many copies
C = N['copies']
fig, ax = plt.subplots(1, 2, figsize=(5.4, 1.7), gridspec_kw=dict(wspace=0.5, width_ratios=[1.15, 1]))
ax[0].plot(range(11), C['lap/0']['alive'], color=ACT, lw=1.6, marker='o', ms=2.6)
[ax[0].axvline(q, color=GRY, lw=0.6, ls=(0, (3, 2))) for q in (2, 5, 8)]
ax[0].text(2.1, 8, 'push', color=GRY)
ax[0].text(5.1, 8, 'push', color=GRY)
ax[0].text(8.1, 8, 'push', color=GRY)
ax[0].set_ylim(0, 106)
ax[0].set_xlim(0, 10.2)
ax[0].set_xticks(range(0, 11, 2))
clean(ax[0], 'seconds', '', 'Still on the road (%), one perfect lap')
if 'rounds/3' in C:
    ranges(ax[1], [('only the lap' if r == 0 else f'after {r} round' + 's' * (r > 1), C[f'rounds/{r}'], THINK if r else ACT, str(round(C[f'rounds/{r}']['mean']))) for r in range(4)], 'Exams on the road (%)')
save(fig, 'topic3_copies')

# five lessons
fig, ax = plt.subplots(figsize=(4.3, 1.55))
ranges(ax, [(l, C[k], c, str(round(C[k]['mean']))) for l, k, c in (('1 perfect lap', 'lap/0', ACT), ('3 perfect laps', 'laps3/0', ACT), ('1 lap, 1 round of corrections', 'rounds/1', THINK), ('1 lap, 3 rounds', 'rounds/3', THINK), ('1 disturbed lap', 'wobble/0', SENSE))], 'Exams on the road (%)')
save(fig, 'topic3_lessons')

# the tree: twenty trainings, and fewer steps
fig, ax = plt.subplots(1, 2, figsize=(5.4, 1.5), gridspec_kw=dict(wspace=0.45))
T = N['tree']
ranges(ax[0], [('one answer,\nsquared error', T['average'], ACT, '52%'), ('diffusion,\n50 steps', T['diffusion'], THINK, '0%')], 'Two kinds of network')
ranges(ax[1], [(f'{k} step' + 's' * (k != '1'), T['few'][k], ACT if int(k) < 3 else POW if k == '3' else THINK, f"{T['few'][k]['mean']:.1f}%" if T['few'][k]['mean'] < 10 else f"{T['few'][k]['mean']:.0f}%") for k in ('1', '2', '3', '5', '10', '20')], 'Diffusion with larger steps')
save(fig, 'topic4_twenty')

# the length of a piece
fig, ax = plt.subplots(1, 2, figsize=(5.4, 1.75), gridspec_kw=dict(wspace=0.38))
P = N['pieces']
ks = ('1', '5', '10', '15', '20')
sec = {'1': '0.05 s', '5': '0.25 s', '10': '0.5 s', '15': '0.75 s', '20': '1 s', '30': '1.5 s'}
for j, (key, c, l) in enumerate((('calm', SENSE, 'without pushes'), ('push', ACT, 'with three pushes'))):
    for i, k in enumerate(ks):
        v = P[key][k]
        X = i + (j - 0.5) * 0.4
        ax[0].bar(X, v['mean'], 0.36, color=c, label=l if i == 0 else None)
        if v['hi'] - v['lo'] > 5:
            ax[0].plot([X, X], [v['lo'], v['hi']], color=INK, lw=0.9)
            [ax[0].plot([X - 0.07, X + 0.07], [q, q], color=INK, lw=0.9) for q in (v['lo'], v['hi'])]
ax[0].set_xticks(range(5), [sec[k] for k in ks])
ax[0].set_ylim(0, 128)
ax[0].set_yticks([0, 25, 50, 75, 100])
ax[0].legend(frameon=False, loc='upper left', bbox_to_anchor=(-0.02, 1.04), ncol=2, handlelength=0.9, columnspacing=1.2, fontsize=7)
clean(ax[0], 'length of a piece', '', 'The car: drives on the road (%)')
ranges(ax[1], [(sec[k], P['pause'][k], ACT if k in '15' else POW if k == '10' else THINK, f"{P['pause'][k]['mean']:.1f}" if k == '30' else f"{P['pause'][k]['mean']:.0f}") for k in ('1', '5', '10', '20', '30')], 'The pause: good tries (%)')
save(fig, 'topic4_blind_pause')

# noise to movement: three moments of the film
f = 'animations/D2_part2_topic4_denoise.gif'
n = Image.open(os.path.join(ROOT, f)).n_frames
print('frames of the film', n)
DEN = [frame(f, k) for k in DENOISE]
w, h = DEN[0].size
page = Image.new('RGB', (3 * w + 24, h), 'white')
[page.paste(im, (i * (w + 12), 0)) for i, im in enumerate(DEN)]
page.resize((page.width * 2 // 3, page.height * 2 // 3), Image.LANCZOS).save(FIG + 'topic4_denoise.png', optimize=True)

# demonstrations against successes; numbers of arXiv 2610.37170
fig, ax = plt.subplots(figsize=(3.4, 1.75))
D = ('12', '25', '50', '100', '200')
for v, c, l, y in (((1, 11, 18, 37, 35), THINK, 'ACT', 36), ((16, 28, 27, 30, 29), SENSE, 'π0.5, large model', 28.2), ((2, 4, 21, 14, 15), POW, 'SmolVLA, small model', 15)):
    ax.plot(range(5), v, color=c, lw=1.6, marker='o', ms=3)
    ax.text(4.12, y, l, color=c if c != POW else '#B9770E', va='center', weight='medium')
ax.set_xticks(range(5), D)
ax.set_ylim(0, 40)
clean(ax, 'number of demonstrations', '', 'Successes in 40 tests')
save(fig, 'topic4_many')

# places
fig, ax = plt.subplots(figsize=(3.9, 1.45))
Q = N['places']
ranges(ax, [('1 place', Q['k1'], ACT, '47'), ('3 places', Q['k3'], SENSE, '82'), ('5 places', Q['k5'], SENSE, '93'), ('10 places', Q['k10'], SENSE, '99'), ('20 places', Q['k20'], OK, '100')], 'Always 60 demonstrations: share of the table that works (%)')
save(fig, 'topic5_places')


# ranges of a test
def wilson(k, n, z=1.96):
    p = k / n
    m, q = (p + z * z / (2 * n)) / (1 + z * z / n), z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return 100 * (m - q), 100 * (m + q)


fig, ax = plt.subplots(figsize=(4.2, 1.5))
for i, n in enumerate((10, 20, 50, 100, 500)):
    a, b = wilson(0.8 * n, n)
    ax.barh(i, b - a, 0.46, left=a, color=POW)
    ax.plot(80, i, 'o', color='white', mec=INK, mew=0.9, ms=4.4)
    ax.text(103, i, f'{a:.0f} to {b:.0f}%', va='center', weight='medium')
ax.set_yticks(range(5), [f'{int(0.8 * n)} of {n}' for n in (10, 20, 50, 100, 500)])
ax.set_xticks([40, 60, 80, 100], ['40%', '60%', '80%', '100%'])
ax.set_xlim(40, 100)
ax.invert_yaxis()
clean(ax)
ax.spines['left'].set_visible(False)
ax.tick_params(axis='y', length=0)
save(fig, 'topic9_ranges')

# Go deeper: the fitted lines of Lin and others (2025)
fig, ax = plt.subplots(figsize=(3.2, 1.75))
x = np.linspace(1, 32, 200)
for b, c, col, l, y in ((1.068, 0.579, SENSE, 'pour water', 19.5), (1.263, 0.683, ACT, 'arrange a mouse', 6)):
    ax.plot(x, 100 * np.minimum(1, b * x**-c), color=col, lw=1.6)
    ax.text(21, y, l, color=col, weight='medium')
ax.set_ylim(0, 104)
ax.set_xlim(0, 32)
ax.set_xticks([1, 8, 16, 24, 32])
clean(ax, 'training pairs of place and object', '', 'Gap to a perfect score (%)')
save(fig, 'G20_law')
