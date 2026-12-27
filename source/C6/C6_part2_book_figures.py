"""Figures of the book chapter C6_2: first frames of the animations, still pictures, and the charts drawn again for paper.

    .venv/bin/python C6/C6_part2_book_figures.py      -> ../book/fig/C6_2/

Needs the finished animations and pictures of C6, part 2, and the numbers of C6_part2_numbers.py.
"""
import json
import os

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'C6_2') + '/'
os.makedirs(FIG, exist_ok=True)

# (file, frame of an animation, name in the book). The first frame of these animations is the one that says most.
P2 = 'C6_part2_'
FRAMES = [
    (f'pictures/{P2}opening_kitchen.png', 0, 'opening_kitchen'),
    (f'animations/{P2}topic4_ware.gif', 0, 'topic4_ware'),
    (f'animations/{P2}topic4_reserved_squares.gif', 0, 'topic4_reserved_squares'),
    (f'animations/{P2}topic4_wifi_off.gif', 0, 'topic4_wifi_off'),
    (f'animations/{P2}topic4_futures.gif', 0, 'topic4_futures'),
    (f'pictures/{P2}topic4_average.png', 0, 'topic4_average'),
    (f'animations/{P2}topic4_sample.gif', 0, 'topic4_sample'),
    (f'animations/{P2}topic5_sentences.gif', 0, 'topic5_sentences'),
    (f'animations/{P2}topic5_search.gif', 0, 'topic5_search'),
    (f'pictures/{P2}topic5_walk.png', 0, 'topic5_walk'),
    (f'animations/{P2}topic5_replan.gif', 0, 'topic5_replan'),
    (f'animations/{P2}topic5_geometry.gif', 0, 'topic5_geometry'),
    (f'animations/{P2}topic6_tools.gif', 0, 'topic6_tools'),
    (f'animations/{P2}topic6_check.gif', 0, 'topic6_check'),
    (f'animations/{P2}exercise_tea_time.gif', 40, 'exercise'),
    (f'pictures/{P2}exercise_panel_first.png', 0, 'exercise_panel_first'),
    (f'pictures/{P2}exercise_panel_run.png', 0, 'exercise_panel_run'),
    (f'pictures/{P2}G15_shelf.png', 0, 'G15_shelf'),
    (f'pictures/{P2}G16_what_matters.png', 0, 'G16_what_matters'),
]
for f, k, name in FRAMES:
    im = Image.open(os.path.join(ROOT, f))
    if k:
        im.seek(min(k, im.n_frames - 1))
    im.convert('RGB').save(FIG + name + '.png', optimize=True)
    print(name, im.size)

# ---------------------------------------------------------------- charts
N = json.load(open(ROOT + '/C6/C6_part2_numbers.json'))
FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
    font_manager.fontManager.addfont(os.path.join(FONTS, f))
S, T, A, P, G, INK = '#0B8A8F', '#5B4FB5', '#E4572E', '#D98E1F', '#667480', '#16202A'
plt.rcParams.update({
    'font.family': 'Fira Sans', 'font.size': 7.4, 'pdf.fonttype': 42, 'axes.linewidth': 0.6, 'axes.edgecolor': G, 'text.color': INK,
    'axes.labelcolor': G, 'xtick.color': G, 'ytick.color': G, 'xtick.major.width': 0.5, 'ytick.major.width': 0.5, 'lines.linewidth': 1.1,
    'axes.spines.top': False, 'axes.spines.right': False, 'legend.frameon': False, 'axes.grid': True, 'axes.grid.axis': 'y', 'grid.color': '#E3E8EC', 'grid.linewidth': 0.5, 'axes.axisbelow': True,
})


def save(fig, name):
    fig.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
    plt.close(fig)
    print(name)


# states and guests
fig, a = plt.subplots(figsize=(4.3, 2.1))
g = [1, 2, 3]
simple = [N['plan: tea']['states'], N['plan: 2 guests']['states'], N['plan: 3 guests']['states']]
stages = [N[f'stages, cups first, guests {k}']['states'] for k in g]
hint = [N[f'hint h_add, guests {k}']['states'] for k in g]
for y, c, t, dy in ((simple, A, 'simple search', 0), (stages, S, 'in stages', 5), (hint, T, 'better estimate', -5)):
    a.plot(g, y, '-o', color=c, ms=3.5)
    a.annotate(t, (3, y[2]), xytext=(8, dy), textcoords='offset points', color=c, weight='medium', va='center')
    for k, v in zip(g, y):
        a.annotate(f'{v:,}', (k, v), xytext=(0, 5 if y is not hint else -10), textcoords='offset points', ha='center', fontsize=6.6)
a.set_yscale('log')
a.set_ylim(8, 2e6)
a.set_xlim(0.7, 3.75)
a.set_xticks(g, ['1 guest', '2 guests', '3 guests'])
a.set_ylabel('states looked at')
a.minorticks_off()
save(fig, 'topic5_states')

# SayCan
fig, a = plt.subplots(figsize=(3.4, 1.5))
for i, (n, p, d) in enumerate((('practice kitchen', 84, 74), ('real office kitchen', 81, 60))):
    a.bar(i - 0.19, p, 0.36, color=T, label='plan is right' if i == 0 else None)
    a.bar(i + 0.19, d, 0.36, color=S, label='job is done' if i == 0 else None)
    a.text(i - 0.19, p + 2, f'{p}%', ha='center')
    a.text(i + 0.19, d + 2, f'{d}%', ha='center')
a.set_xticks([0, 1], ['practice kitchen', 'real office kitchen'])
a.set_yticks([0, 50, 100])
a.set_ylim(0, 118)
a.set_ylabel('% of 101 wishes')
a.tick_params(axis='x', length=0)
a.legend(loc='upper right', ncols=2, handlelength=1, borderpad=0, columnspacing=1)
save(fig, 'topic6_saycan')

# the study: numbers of table 1 of version 2 (15 May 2026)
rows = [('GPT-4.1', 20, 0), ('DeepSeek-R1', 157, 93), ('GPT-5', 205, 152), ('Gemini 3.1 Pro', 245, 231), ('planner LAMA', 204, 204), ('planner Scorpion Maidu', 234, 234)]
fig, a = plt.subplots(figsize=(4.7, 2.3))
for i, (n, x, y) in enumerate(rows):
    a.barh(i - 0.19, x, 0.36, color=T if i < 4 else S, label=None)
    a.barh(i + 0.19, y, 0.36, color=P)
    a.text(x + 3, i - 0.19, str(x), va='center')
    a.text(y + 3, i + 0.19, str(y), va='center')
a.set_yticks(range(len(rows)), [r[0] for r in rows])
a.invert_yaxis()
a.grid(axis='x')
a.grid(False, axis='y')
a.set_xlim(0, 360)
a.set_xlabel('solved tasks out of 360')
a.tick_params(axis='y', length=0)
h = [plt.Rectangle((0, 0), 1, 1, color=c) for c in (T, S, P)]
a.legend(h, ['language model, normal names', 'planner, normal names', 'random names'], loc='upper right', handlelength=1, borderpad=0, bbox_to_anchor=(1.02, 1.04))
save(fig, 'topic6_study')

# shelves
fig, a = plt.subplots(figsize=(4.2, 1.7))
for i, k in enumerate((1, 5, 20)):
    r = N[f'1,000 shelves, {k} grips']
    for dx, w, c, t in ((-0.27, 'direct', P, 'straight to the cup'), (0, 'any_thing_moved_up_to_5_times', G, 'moved by chance'), (0.27, 'with_clearing', S, 'moved with the reason')):
        a.bar(i + dx, r[w], 0.25, color=c, label=t if i == 0 else None)
        a.text(i + dx, r[w] + 18, str(r[w]), ha='center')
a.set_xticks(range(3), ['1 grip', '5 grips', '20 grips'])
a.set_ylim(0, 1330)
a.set_yticks([0, 500, 1000], ['0', '500', '1,000'])
a.set_ylabel('shelves')
a.tick_params(axis='x', length=0)
a.legend(loc='upper left', ncols=3, handlelength=1, borderpad=0, columnspacing=1)
save(fig, 'G15_shelves')

# how many looks
rows = [r for k, v in N.items() if k.startswith('is the cup on the table') for r in v['rows']]
fig, (a, b) = plt.subplots(1, 2, figsize=(4.6, 1.45), gridspec_kw=dict(wspace=0.32))
x = [r[0] for r in rows]
a.plot(x, [100 * r[1] for r in rows], '-o', color=T, ms=3.5)
a.axhline(95, color=G, lw=0.7, ls='--')
a.text(5.1, 91, '95%', ha='right', va='top', color=G)
a.set_ylim(40, 105)
a.set_ylabel('belief in %')
b.bar(x, [r[2] for r in rows], 0.6, color=[S if r[0] == 3 else P for r in rows])
for r in rows:
    b.text(r[0], r[2] + 1, f'{r[2]:g}', ha='center')
b.set_ylabel('expected cost')
b.set_ylim(0, 58)
for q in (a, b):
    q.set_xticks(x)
    q.set_xlabel('looks that said “yes”')
save(fig, 'G17_looks')
