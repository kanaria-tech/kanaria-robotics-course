"""Figures of the book chapter E3: single frames of the animations, still pictures, and three charts drawn again for paper.

    .venv/bin/python E3/E3_book_figures.py      -> ../book/fig/E3/

Needs the finished animations and pictures of E3 and the numbers of E3_numbers.py (E3_chart_data.json).
"""
import json
import os

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'E3') + '/'

# (file, place in the animation from 0 to 1, name in the book)
FRAMES = [
    ('animations/E3_topic1_risk_map.gif', 1, 'topic1_risk_map'),
    ('pictures/E3_topic1_three_questions.png', 0, 'topic1_three_questions'),
    ('animations/E3_slide08_topic1_stop.gif', 1, 'topic1_stop'),
    ('animations/E3_slide09_topic1_walk.gif', 1, 'topic1_walk'),
    ('animations/E3_topic1_soft_cover.gif', 1, 'topic1_soft_cover'),
    ('animations/E3_topic2_three_crossings.gif', 1, 'topic2_three_crossings'),
    ('animations/E3_slide17_topic2_scen.gif', 1, 'topic2_maps'),
    ('animations/E3_slide18_topic2_hunt.gif', 1, 'topic2_search'),
    ('animations/E3_slide20_topic2_tempe.gif', 1, 'topic2_tempe'),
    ('animations/E3_slide21_topic2_cheese.gif', 1, 'topic2_layers'),
    ('animations/E3_slide25_topic3_priv.gif', 1, 'topic3_camera'),
    ('pictures/E3_topic3_average.png', 0, 'topic3_average'),
    ('pictures/E3_topic4_timeline.png', 0, 'topic4_timeline'),
    ('animations/E3_topic5_broken_wire.gif', 0.7, 'topic5_broken_wire'),
    ('animations/E3_topic5_hidden_fault.gif', 1, 'topic5_hidden_fault'),
    ('animations/E3_topic5_common_cause.gif', 1, 'topic5_common_cause'),
    ('pictures/E3_topic5_claim.png', 0, 'topic5_claim'),
    ('pictures/E3_slide38_topic6_heat.png', 0, 'topic6_heat'),
    ('animations/E3_slide41_topic6_cbf.gif', 0.8, 'topic6_filter'),
    ('animations/E3_slide45_simulation_rec.gif', 1, 'exercise'),
    ('pictures/E3_exercise_panel_first.png', 0, 'exercise_panel_first'),
    ('pictures/E3_exercise_panel_run.png', 0, 'exercise_panel_run'),
    ('pictures/E3_slide47_simulation_trips.png', 0, 'exercise_trips'),
    ('pictures/E3_G4_levels.png', 0, 'G4_levels'),
    ('pictures/E3_G5_architectures.png', 0, 'G5_architectures'),
    ('pictures/E3_G6_safety_case.png', 0, 'G6_safety_case'),
    ('pictures/E3_G8_no_solution.png', 0, 'G8_no_solution'),
]
for f, k, name in FRAMES:
    im = Image.open(os.path.join(ROOT, f))
    if k:
        im.seek(int(k * (im.n_frames - 1)))
    im.convert('RGB').save(FIG + name + '.png', optimize=True)
    print(name, im.size)

# ---------------------------------------------------------------- charts
D = json.load(open(ROOT + '/E3/E3_chart_data.json'))
FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
    font_manager.fontManager.addfont(os.path.join(FONTS, f))
S, T, A, P, G, INK = '#0B8A8F', '#5B51B8', '#D9481F', '#B8740A', '#5F6E7B', '#17212B'
plt.rcParams.update({
    'font.family': 'Fira Sans', 'font.size': 7.4, 'pdf.fonttype': 42, 'axes.linewidth': 0.6, 'axes.edgecolor': G, 'text.color': INK,
    'axes.labelcolor': G, 'xtick.color': G, 'ytick.color': G, 'xtick.major.width': 0.5, 'ytick.major.width': 0.5, 'lines.linewidth': 1.2,
    'axes.spines.top': False, 'axes.spines.right': False, 'legend.frameon': False, 'axes.grid': True, 'axes.grid.axis': 'y', 'grid.color': '#E3E8EC', 'grid.linewidth': 0.5, 'axes.axisbelow': True,
})


def save(fig, name):
    fig.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
    plt.close(fig)
    print(name)


a = D['allow']
fig, ax = plt.subplots(1, 2, figsize=(5.1, 1.9), sharey=True)
for x, keys, t in ((ax[0], (('dry', S, 'dry floor'), ('wet', A, 'wet floor, brakes half as strong'), ('forgot', G, 'reaction time forgotten')), 'The person stands still'),
                   (ax[1], (('dry', S, 'stands still'), ('walk14', P, 'comes with 1.4 m/s'), ('walk', A, 'comes with 1.6 m/s')), 'The person walks towards the cart')):
    for k, c, l in keys:
        x.plot(a['g'], a[k], color=c, label=l, ls='--' if k == 'forgot' else '-')
    x.set_title(t, fontsize=7.6, loc='left', color=INK, fontfamily='Fira Sans')
    x.set_xlabel('free way (m)')
    x.set_xlim(0, 4)
    x.set_ylim(0, 1.6)
    x.set_yticks([0, 0.5, 1, 1.5])
ax[0].legend(loc='lower right', fontsize=6.8, handlelength=1.6, borderaxespad=0.2)
ax[1].text(0.98, 0.86, 'stands still', color=S)
ax[1].text(2.5, 1.08, '1.4 m/s', color=P, ha='right')
ax[1].text(2.65, 0.68, '1.6 m/s', color=A)
ax[0].set_ylabel('allowed speed (m/s)')
fig.tight_layout(w_pad=1.6)
save(fig, 'topic6_allowed_speed')

c = D['cat']
fig, x = plt.subplots(figsize=(3.3, 1.7))
x.plot(c['t'], c['c0'], color=A)
x.plot(c['t'], c['c1'], color=S)
x.text(1.05, 0.5, 'category 0: power off at once\n0.97 m until it stands', color=A)
x.text(0.66, 0.1, 'category 1:\n0.35 m', color=S)
x.set_xlabel('time after the stop signal (s)')
x.set_ylabel('speed (m/s)')
x.set_xlim(0, 2.5)
x.set_ylim(0, 1.08)
save(fig, 'G3_stop_categories')

two = D['two']
fig, x = plt.subplots(figsize=(3.5, 1.7))
for i, (b, l) in enumerate((('0', 'no common cause'), ('0.02', '2% common'), ('0.1', '10% common'))):
    for j, (t, col) in enumerate((('one year', '#A9B4BD'), ('one day', T))):
        v = two[b + '|' + t]
        v = v * 1e7 if v < 1e-3 else v
        x.bar(i + (j - 0.5) * 0.36, v, 0.34, color=col, label={'one year': 'tested once a year', 'one day': 'tested every day'}[t] if i == 0 else None)
        x.text(i + (j - 0.5) * 0.36, v + 0.1, f'{v:.4f}' if v < 0.01 else f'{v:.1f}', ha='center', color=INK, fontsize=6.8)
x.set_xticks([0, 1, 2], ['no common cause', '2% common', '10% common'])
x.set_ylabel('both fail, times in\n10 million hours')
x.set_ylim(0, 5.6)
x.legend(loc='upper left', fontsize=6.8)
save(fig, 'G5_common_cause')
