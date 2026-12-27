"""Figures of the book chapter D2_1: single frames of the animations, still pictures of the slides, and small charts.

    DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib .venv/bin/python D2/D2_part1_book_figures.py      -> ../book/fig/D2_1/   (macOS; the drawing helpers need Cairo)

Needs the finished animations and pictures of D2, part 1, and the .json files with the results next to this script.
hero.jpg, the opening picture of the chapter, is the title picture of the slides.
"""
import json
import math
import os

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from PIL import Image

from D2_shared_drawing_helpers import heat

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'D2_1') + '/'
J = lambda f: json.load(open(f'{ROOT}/D2/D2_part1_{f}.json'))
TAB, NET, CMP, MOD, DOG, DEEP = (J(f) for f in ('table_learning', 'deep_rl_results', 'comparisons_and_offline', 'world_model_many', 'half_dog_results', 'deeper_numbers'))

# ---------------------------------------------------------------- frames and pictures: (file, frame of an animation, name in the book)
FRAMES = [
    ('pictures/D2_part1_exercise_panel_experiments.png', 0, 'exercise_panel_experiments'),
    ('pictures/D2_part1_exercise_panel_map.png', 0, 'exercise_panel_map'),
    ('animations/D2_part1_opening_weak.gif', 26, 'opening_weak'),
    ('animations/D2_part1_topic1_loop.gif', 20, 'topic1_loop'),
    ('pictures/D2_part1_topic1_state.png', 0, 'topic1_state'),
    ('pictures/D2_part1_topic1_dials.png', 0, 'topic1_dials'),
    ('pictures/D2_part1_topic1_cell.png', 0, 'topic1_cell'),
    ('animations/D2_part1_topic1_step.gif', 0, 'topic1_step'),
    ('animations/D2_part1_topic1_policy.gif', 0, 'topic1_policy'),
    ('pictures/D2_part1_topic2_terrain.png', 0, 'topic2_terrain'),
    ('animations/D2_part1_topic2_dog.gif', 0, 'topic2_dog'),
    ('animations/D2_part1_topic6_fit.gif', 0, 'topic6_fit'),
    ('pictures/D2_part1_topic6_netmap.png', 0, 'topic6_netmap'),
    ('animations/D2_part1_topic7_says.gif', 0, 'topic7_says'),
    ('animations/D2_part1_topic7_boat.gif', 0, 'topic7_boat'),
    ('pictures/D2_part1_topic7_hand.png', 0, 'topic7_hand'),
    ('pictures/D2_part1_topic7_offline.png', 0, 'topic7_offline'),
    ('animations/D2_part1_topic8_imagined.gif', 74, 'topic8_imagined'),
    ('animations/D2_part1_topic8_mpc.gif', 14, 'topic8_plans'),
    ('animations/D2_part1_exercise.gif', 0, 'exercise'),
    ('pictures/D2_part1_G1_sweeps.png', 0, 'G1_sweeps'),
]
for f, k, name in FRAMES:
    im = Image.open(os.path.join(ROOT, f))
    if k:
        im.seek(min(k, im.n_frames - 1))
    if im.mode == 'RGBA':
        w = Image.new('RGB', im.size, 'white')
        w.paste(im, mask=im.split()[3])
        im = w
    im.convert('RGB').save(FIG + name + '.png', optimize=True)
    print(name, im.size)
im = Image.open(ROOT + '/animations/D2_part1_topic6_pg.gif')
im.seek(0)
W, H = im.size
page = Image.new('RGB', (W, 2 * H + 16), 'white')
for i, k in enumerate((22, 0)):
    im.seek(k)
    page.paste(im.convert('RGB'), (0, i * (H + 16)))
page.save(FIG + 'topic6_throws.png', optimize=True)

# ---------------------------------------------------------------- charts
FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
    font_manager.fontManager.addfont(os.path.join(FONTS, f))
INK, GRY, ACT, SENSE, THINK, POW, OK = '#16202A', '#667480', '#E4572E', '#0B8A8F', '#5E50B8', '#F0A93B', '#2E9E5B'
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


def bars(ax, labels, values, col, fmt='{}', top=1.18):
    ax.bar(range(len(values)), values, 0.66, color=col)
    [ax.text(i, v + max(values) * 0.025, fmt.format(v), ha='center', weight='medium') for i, v in enumerate(values)]
    ax.set_xticks(range(len(values)), labels)
    ax.set_yticks([])
    ax.spines['left'].set_visible(False)
    ax.tick_params(axis='x', length=0)
    ax.set_ylim(0, max(values) * top)


def hbars(ax, labels, values, cols, fmt='{}'):
    ax.barh(range(len(values)), values, 0.62, color=cols)
    [ax.text(v + max(values) * 0.012, i, fmt.format(v), va='center', weight='medium') for i, v in enumerate(values)]
    ax.set_yticks(range(len(values)), labels)
    ax.set_xticks([])
    ax.spines['bottom'].set_visible(False)
    ax.tick_params(axis='y', length=0)
    ax.invert_yaxis()


# patience: two charts
fig, (a, b) = plt.subplots(1, 2, figsize=(5.9, 1.65), gridspec_kw={'wspace': 0.16})
t = np.arange(41) * 0.05
for g, c in ((0.5, ACT), (0.8, POW), (0.95, THINK), (0.99, SENSE)):
    a.plot(t, g ** np.arange(41), color=c, lw=1.5)
[a.text(x, y, s, color=c, weight='medium') for x, y, s, c in ((0.115, 0.27, '0.5', ACT), (0.33, 0.27, '0.8', '#B87400'), (0.95, 0.45, 'γ = 0.95', THINK), (1.3, 0.83, '0.99', SENSE))]
clean(a, 'seconds after the first reward', '', 'How much does a point count if it comes later?')
a.set_xlim(0, 2)
a.set_ylim(0, 1.03)
k = ['0.3', '0.4', '0.5', '0.6', '0.7', '0.8', '0.95', '0.99']
bars(b, k, [TAB['pat'][q]['good'] for q in k], THINK)
clean(b, 'patience γ', '', 'How many of 50 arms have learned the swing?')
b.tick_params(axis='x', length=0)
save(fig, 'topic1_patience')

# the table at three ages
z = np.load(ROOT + '/D2/intermediate/e8.npz')
fig, axs = plt.subplots(1, 3, figsize=(5.9, 1.75), gridspec_kw={'wspace': 0.06})
for ax, n in zip(axs, (100, 300, 1000)):
    q = z['q'][list(z['n']).index(n)]
    v = q.max(1).reshape(36, 25)
    seen = (np.abs(q) > 0).any(1).reshape(36, 25)
    im = heat((v + 20) / 20)
    im[~seen] = (0.90, 0.92, 0.93)
    untried = seen & (v == 0)  # the arm was here, but an action is still untried: the zero is the start value and no experience
    im[untried] = 1
    ax.imshow(im.transpose(1, 0, 2)[::-1], aspect='auto', interpolation='nearest')
    i, j = np.nonzero(untried)
    ax.scatter(i, 24 - j, s=0.5, color=GRY, lw=0)
    ax.set_xticks([0, 17.5, 35], ['hanging', 'standing', 'hanging'])
    ax.set_yticks([])
    ax.tick_params(length=0)
    [ax.spines[s].set_visible(False) for s in ax.spines]
    lab = ax.get_xticklabels()
    lab[0].set_ha('left')
    lab[2].set_ha('right')
    ax.set_title(f'{n:,} rounds ({n * 6 // 60} minutes)', loc='left')
axs[0].set_ylabel('speed')
save(fig, 'topic1_table')

# random moves, two single arms, and the spread of 50 arms
T = np.arange(51) * 2
fig, (a, c1, b) = plt.subplots(1, 3, figsize=(5.95, 1.65), gridspec_kw={'wspace': 0.17})
for key, c, s, x, y in (('base', THINK, '10% random', 22, 79), ('cur0', SENSE, 'no random', 46, 42), ('cur100', ACT, 'only random', 45, 16)):
    a.plot(T, 100 * np.array(TAB[key]['mean']), color=c, lw=1.5)
    a.text(x, y, s, color=c, weight='medium')
clean(a, 'minutes of practice', '', 'Up in the exam (%), mean')
for d, c in zip(TAB['lives'][:2], (THINK, POW)):
    c1.plot(T, 100 * np.array(d), color=c, lw=1.1)
c1.text(8, 90, 'two single arms', color=INK, weight='medium')
clean(c1, 'minutes of practice', '', 'Learning goes backwards')
B = TAB['base']
b.fill_between(T, 100 * np.array(B['q10']), 100 * np.array(B['q90']), color='#C9C4EA', lw=0)
b.plot(T, 100 * np.array(B['mean']), color=INK, lw=1.5)
b.text(31, 60, 'mean', color=INK, weight='medium', ha='right')
b.text(98, 5, '80% of the arms', color=THINK, weight='medium', ha='right')
clean(b, 'minutes of practice', '', '50 arms with 10% random')
for ax in (a, c1, b):
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
save(fig, 'topic1_learning')

# twelve half dogs with and without the clock
fig, ax = plt.subplots(figsize=(4.4, 1.6))
for key, c in (('noclock', ACT), ('clock', SENSE)):
    for d in DOG[key]:
        ax.plot(d['minutes'], d['speed'], color=c, lw=0.6, alpha=0.75)
ax.text(47, 0.98, 'with the clock', color=SENSE, weight='medium', ha='right')
ax.text(110, 0.19, 'without the clock', color=ACT, weight='medium', ha='right')
clean(ax, 'minutes of practice', 'speed (m/s)')
ax.set_xlim(0, 112)
ax.set_ylim(0, 1.2)
save(fig, 'topic2_clock')

# teacher and student
fig, ax = plt.subplots(figsize=(4.7, 1.5))
ax.set_xlim(0, 100)
ax.set_ylim(0, 32)
ax.axis('off')


def bx(x, y, w, t1, t2, c):
    ax.add_patch(FancyBboxPatch((x, y), w, 10, boxstyle='round,pad=0,rounding_size=1.2', fc=c, ec='none'))
    ax.text(x + w / 2, y + 6.4, t1, color='white', ha='center', va='center', weight='medium')
    ax.text(x + w / 2, y + 2.9, t2, color='white', ha='center', va='center', fontsize=6.4)


def ar(x0, y0, x1, y1, c=GRY, ls='-'):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle='-|>', mutation_scale=8, color=c, lw=1.3, ls=ls, shrinkA=0, shrinkB=0))


for y, r in ((21, (('The simulator', 'knows everything', '#22303C'), ('Teacher', 'learns by trying', THINK), ('walks', 'in the simulator', ACT))), (1, (('Real sensors', 'and a memory', SENSE), ('Student', 'copies the teacher', THINK), ('walks', 'in the real world', ACT)))):
    [bx(i * 36, y, 27, *q) for i, q in enumerate(r)]
    [ar(28 + i * 36, y + 5, 35 + i * 36, y + 5) for i in (0, 1)]
ar(49.5, 20, 49.5, 12, THINK, '--')
ax.text(52, 16, '“Here I would do this”', color=THINK, weight='medium', va='center')
save(fig, 'topic2_teacher')

# DQN against the table, and what the two ideas are worth
fig, ax = plt.subplots(figsize=(4.6, 1.35))
v = [28.0] + [round(NET[q]['median'], 1) for q in ('dqn', 'dqn_no_memory', 'dqn_no_slow', 'dqn_neither')]
hbars(ax, ['Table', 'DQN', 'DQN, only the newest 64', 'DQN without slow copy', 'DQN without both'], v, [GRY, SENSE, '#7FB9BC', '#F0A090', ACT], '{:.1f}')
clean(ax)
ax.spines['bottom'].set_visible(False)
ax.tick_params(axis='y', length=0)
save(fig, 'topic6_dqn')

# bell curves; PPO limit; SAC
fig, (a, b, c3) = plt.subplots(1, 3, figsize=(5.95, 1.55), gridspec_kw={'wspace': 0.2})
x = np.linspace(-2, 2, 300)
for m, w, c, s, tx, ty in ((0.2, 0.8, '#B87400', 'early', -1.55, 0.36), (1.35, 0.25, THINK, 'late', 0.42, 1.25)):
    a.plot(x, np.exp(-0.5 * ((x - m) / w) ** 2) / (w * math.sqrt(2 * math.pi)), color=c, lw=1.5)
    a.text(tx, ty, s, color=c, weight='medium')
clean(a, 'torque (Nm)', '', 'How often is it tried?')
a.set_yticks([])
r = np.linspace(0.4, 1.6, 200)
b.plot(r, np.minimum(r, 1.2), color=SENSE, lw=1.5)
b.plot(r, -np.maximum(r, 0.8), color=ACT, lw=1.5)
b.axhline(0, color=GRY, lw=0.5)
[b.plot([q, q], [-1.6, 1.6], color=GRY, lw=0.5, ls=':') for q in (0.8, 1.2)]
b.text(0.42, 1.2, 'good\naction', color=SENSE, weight='medium', va='center', linespacing=1.0)
b.text(0.42, -1.3, 'bad\naction', color=ACT, weight='medium', va='center', linespacing=1.0)
b.set_xticks([0.4, 0.8, 1.2, 1.6])
b.set_ylim(-1.75, 1.75)
clean(b, 'how often: new / old', '', 'PPO: gain of the learner')
x = np.linspace(-90, 90, 400)
V = 0.9 * np.exp(-(((x + 40) / 20) ** 2)) + np.exp(-(((x - 40) / 20) ** 2))
for T_, c, s, tx, ty in ((0.4, '#B87400', 'hot', -45, 0.0135), (0.05, THINK, 'cold', 2, 0.07)):
    p = np.exp(V / T_)
    p /= p.sum() * (x[1] - x[0])
    c3.plot(x, p, color=c, lw=1.5)
    c3.text(tx, ty * (1 if T_ < 0.1 else 1.9), s, color=c, weight='medium')
c3.set_yticks([])
c3.set_xticks([-90, -40, 0, 40, 90])
clean(c3, 'direction (degrees)', '', 'SAC in front of a tree')
save(fig, 'topic6_three_curves')

# three methods
fig, ax = plt.subplots(figsize=(4.4, 1.7))
for key, c, s, tx, ty in (('sac', THINK, 'SAC', 0.8, 91), ('dqn', SENSE, 'DQN', 8.5, 79), ('ppo', ACT, 'PPO', 40, 60)):
    m = np.array(NET[key]['minutes'])
    ax.fill_between(m, 100 * np.array(NET[key]['q10']), 100 * np.array(NET[key]['q90']), color=c, alpha=0.14, lw=0)
    ax.plot(m, 100 * np.array(NET[key]['mean']), color=c, lw=1.5)
    ax.text(tx, ty, s, color=c, weight='medium')
clean(ax, 'minutes of practice', 'arm is up (% of the exam)')
ax.set_xlim(0, 60)
ax.set_ylim(0, 100)
save(fig, 'topic6_three_methods')

# preferences, old recordings
fig, (a, b) = plt.subplots(1, 2, figsize=(5.9, 1.5), gridspec_kw={'wspace': 0.12})
k = ['5', '10', '20', '50', '100', '200', '-1']
bars(a, k[:-1] + ['true\nreward'], [CMP['pref'][q]['good'] for q in k], THINK)
clean(a, 'answers of the judge', '', 'Arms that stand, of 50')
a.tick_params(axis='x', length=0)
g = [('5 min', '5'), ('25 min', '25'), ('100 min', '100')]
for i, (n, q) in enumerate(g):
    for j, (w, c) in enumerate((('careful', OK), ('copy', GRY))):
        v = DEEP['stitch'][q][w][1]
        b.bar(i + (j - 0.5) * 0.36, v, 0.34, color=c)
        b.text(i + (j - 0.5) * 0.36, v + 1, str(v), ha='center', weight='medium')
b.set_xticks(range(3), [q[0] for q in g])
b.set_yticks([])
b.set_ylim(0, 42)
b.text(-0.35, 32, 'careful rule', color=OK, weight='medium')
b.text(-0.35, 27, 'copying', color=GRY, weight='medium')
clean(b, 'recordings of weak arms', '', 'Arms that stand, of 50')
b.spines['left'].set_visible(False)
b.tick_params(length=0)
save(fig, 'topic7_two_tests')

# error of the imagined angle, and the plan
fig, (a, b) = plt.subplots(1, 2, figsize=(5.9, 1.6), gridspec_kw={'wspace': 0.66})
t = np.arange(41) * 0.05
for s, c, ty in (('3', ACT, 7.8), ('10', THINK, 2.25), ('20', SENSE, 0.65)):
    a.plot(t, [0] + MOD[s]['err'], color=c, lw=1.5)
    a.text(2.04, ty, f'{s} s', color=c, weight='medium')
clean(a, 'imagined seconds', '', 'Error of the imagined angle (degrees)')
a.set_xlim(0, 2)
a.set_ylim(0, 10)
hbars(b, ['PPO', 'Table', 'DQN', 'SAC', 'Learned model'], [33.6, 28.0, 5.4, 2.9, 0.2], [ACT, GRY, SENSE, THINK, OK], '{:.1f}')
clean(b, '', '', 'Minutes of practice until the arm passes its exam')
b.spines['bottom'].set_visible(False)
b.tick_params(axis='y', length=0)
save(fig, 'topic8_error_and_ladder')

# Go deeper: PPO with other settings, SAC with other temperatures
fig, (a, b, c3) = plt.subplots(1, 3, figsize=(5.95, 1.4), gridspec_kw={'wspace': 0.12})
bars(a, ['0', '0.5', '0.8', '0.95', '1'], [NET['ppo_lambda_0.0']['end_ok'], NET['ppo_lambda_0.5']['end_ok'], NET['ppo_lambda_0.8']['end_ok'], NET['ppo']['end_ok'], NET['ppo_lambda_1.0']['end_ok']], THINK)
clean(a, 'λ', '', 'PPO, advantage')
bars(b, ['5%', '10%', '20%', '40%', 'none'], [NET[q]['end_ok'] for q in ('ppo_clip_0.05', 'ppo_clip_0.1', 'ppo', 'ppo_clip_0.4', 'ppo_clip_1000000000.0')], ACT)
clean(b, 'limit ε', '', 'PPO, limit')
bars(c3, ['0', '0.01', '0.05', '0.2', '0.5', '1'], [NET[q]['end_ok'] for q in ('sac_temperature_0.0', 'sac_temperature_0.01', 'sac', 'sac_temperature_0.2', 'sac_temperature_0.5', 'sac_temperature_1.0')], SENSE)
clean(c3, 'temperature α', '', 'SAC, temperature')
[q.tick_params(axis='x', length=0) for q in (a, b, c3)]
save(fig, 'G7_settings')

# Go deeper: growth of the error, length of the plan
fig, (a, b) = plt.subplots(1, 2, figsize=(5.9, 1.5), gridspec_kw={'wspace': 0.14})
a.plot(t, [0] + MOD['10']['err'], color=THINK, lw=1.5)
a.plot(t, [0] + MOD['10']['q90'], color=ACT, lw=1.5)
a.text(1.95, 8, 'middle test', color=THINK, weight='medium', ha='right')
a.text(1.05, 52, 'one test in ten\nis worse than this', color=ACT, weight='medium', ha='right')
clean(a, 'imagined seconds', '', 'Error of the imagined angle (degrees)')
a.set_xlim(0, 2)
a.set_ylim(0, 85)
k = ['1', '2', '4', '8', '16', '36', '60']
bars(b, [f'{int(q) * 0.05:g}' for q in k], [DEEP['plan'][q + '|400']['learned'] for q in k], THINK)
clean(b, 'length of the plan (seconds)', '', 'Arms that stand, of 30')
b.tick_params(axis='x', length=0)
save(fig, 'G13_errors_and_plans')
