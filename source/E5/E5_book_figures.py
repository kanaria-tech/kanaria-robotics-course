"""Figures of the book chapter E5: single frames of the animations, still pictures, and charts drawn again for paper.

    .venv/bin/python E5/E5_book_figures.py      -> ../book/fig/E5/

Needs the finished animations and pictures of E5 and the numbers of E5_numbers.py (E5_chart_data.json).
"""
import json
import os

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'E5') + '/'

# (file, place in the animation from 0 to 1 or None for a picture, name in the book)
FRAMES = [
    ('animations/E5_topic1_see.gif', 0, 'topic1_see'),
    ('animations/E5_topic1_lead.gif', 0, 'topic1_lead'),
    ('animations/E5_topic1_cut.gif', 0, 'topic1_cut_087'),
    ('pictures/E5_topic1_young_before.png', None, 'topic1_young_before'),
    ('pictures/E5_topic1_young.png', None, 'topic1_young'),
    ('pictures/E5_topic1_young_plan.png', None, 'topic1_young_plan'),
    ('pictures/E5_topic1_shots.png', None, 'topic1_shots'),
    ('pictures/E5_topic2_cell.png', None, 'topic2_cell'),
    ('pictures/E5_topic2_ways.png', None, 'topic2_ways'),
    ('animations/E5_slide21_topic3_tremor.gif', 0, 'topic3_tremor'),
    ('animations/E5_topic3_chance.gif', 0, 'topic3_chance'),  # the empty middle is cut out below
    ('pictures/E5_topic3_forest.png', None, 'topic3_forest'),
    ('animations/E5_topic4_mars.gif', 0, 'topic4_mars'),
    ('animations/E5_topic4_auv.gif', 0, 'topic4_auv'),
    ('pictures/E5_topic4_cable.png', None, 'topic4_cable'),
    ('pictures/E5_slide47_simulation_robot.png', None, 'topic6_robot'),
    ('animations/E5_simulation_strips.gif', 0, 'exercise_strips'),
    ('pictures/E5_G3_camera.png', None, 'G3_camera'),
]
for f, k, name in FRAMES:
    im = Image.open(os.path.join(ROOT, f))
    if k is None:
        im = im.convert('RGBA')
        bg = Image.new('RGBA', im.size, (255, 255, 255, 255))
        im = Image.alpha_composite(bg, im)
    else:
        im.seek(int(k * (im.n_frames - 1)))
    if name == 'topic3_chance':
        top, low = im.convert('RGB').crop((0, 0, 1240, 110)), im.convert('RGB').crop((0, 330, 1240, 760))
        im = Image.new('RGB', (1240, 540))
        im.paste(top, (0, 0))
        im.paste(low, (0, 110))
    im.convert('RGB').save(FIG + name + '.png', optimize=True)
    print(name, im.size)

# ---------------------------------------------------------------- charts
J = json.load(open(ROOT + '/E5/E5_chart_data.json'))
FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
    font_manager.fontManager.addfont(os.path.join(FONTS, f))
S, T, A, P, G, INK = '#0B8A8F', '#5B51B8', '#D9481F', '#B8740A', '#5F6E7B', '#17212B'
plt.rcParams.update({
    'font.family': 'Fira Sans', 'font.size': 7.4, 'pdf.fonttype': 42, 'axes.linewidth': 0.6, 'axes.edgecolor': G, 'text.color': INK,
    'axes.labelcolor': G, 'xtick.color': G, 'ytick.color': G, 'xtick.major.width': 0.5, 'ytick.major.width': 0.5, 'lines.linewidth': 1.3,
    'axes.spines.top': False, 'axes.spines.right': False, 'legend.frameon': False, 'axes.grid': True, 'axes.grid.axis': 'y', 'grid.color': '#E3E8EC', 'grid.linewidth': 0.5, 'axes.axisbelow': True,
})


def save(fig, name):
    fig.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
    plt.close(fig)
    print(name)


# cost and threshold
fig, ax = plt.subplots(figsize=(4.2, 1.95))
ax.plot(J['cuts'], J['new60'], color=S)
ax.plot(J['cuts'], J['new2'], color=P)
ax.axvline(60 / 70, color=S, lw=0.8, ls=(0, (3, 2)))
ax.axvline(2 / 12, color=P, lw=0.8, ls=(0, (3, 2)))
ax.text(0.33, 640, 'lettuce: a dead plant costs 60 cents', color=S)
ax.text(0.25, 135, 'cheap crop: a dead plant costs 2 cents', color=P)
ax.text(60 / 70 - 0.01, 900, 'formula: 0.86', color=S, ha='right')
ax.text(2 / 12 - 0.01, 900, '0.17', color=P, ha='right')
ax.set(xlim=(0, 1), ylim=(0, 1000), xlabel='threshold', ylabel='cost of the mistakes (cents)')
ax.set_yticks([0, 250, 500, 750, 1000], ['0', '250', '500', '750', '1,000'])
save(fig, 'topic1_curve')

# cost of one piece
n = np.logspace(2, 6.3, 200)
fig, ax = plt.subplots(figsize=(4.2, 2.1))
ax.loglog(n, 0 * n + 2, color=G)
ax.loglog(n, 20000 / n + 0.4, color=S)
ax.loglog(n, 5000 / n + 0.4, color=S, ls=(0, (3, 2)))
ax.loglog(n, 300000 / n + 0.05, color=T)
for x, y in ((12500, 2), (3125, 2), (800000, 0.425)):
    ax.plot(x, y, 'o', color=A, ms=3.5)
ax.text(130, 2.2, 'by hand', color=G)
ax.text(900, 40, 'robot,\n20,000 € once', color=S)
ax.text(125, 5.2, 'robot,\n5,000 € once', color=S)
ax.text(36000, 14, 'special machine,\n300,000 € once', color=T)
ax.text(12500, 2.35, '12,500', color=A)
ax.text(2900, 1.35, '3,125', color=A, ha='right')
ax.set(xlim=(100, 2e6), ylim=(0.1, 100), xlabel='pieces of the same product', ylabel='cost of one piece (€)')
ax.set_xticks([100, 1e3, 1e4, 1e5, 1e6], ['100', '1,000', '10,000', '100,000', '1 million'])
ax.set_yticks([0.1, 1, 10, 100], ['0.10', '1', '10', '100'])
ax.minorticks_off()
save(fig, 'topic2_pieces')

# E5.G1: calibration and 30 beds
fig, ax = plt.subplots(1, 2, figsize=(5.2, 2.0), gridspec_kw={'width_ratios': [1, 1.35]})
c = J['calib']
ax[0].plot([0, 1], [0, 1], color=G, lw=0.8)
ax[0].plot([q[0] for q in c], [q[1] for q in c], 'o-', color=T, ms=3)
ax[0].set(xlim=(0, 1.02), ylim=(0, 1.02), xlabel='score of the network', ylabel='share of weeds')
ax[0].set_title('Calibration', fontsize=7.6, loc='left', color=INK)
b = np.arange(1, 31)
ax[1].axhline(600, color=G, lw=0.8)
ax[1].plot(b, J['cost50'], 'o', color=A, ms=3)
ax[1].plot(b, J['cost87'], 'o', color=S, ms=3)
ax[1].text(30.6, 615, 'doing nothing', color=G, ha='right')
ax[1].text(30.6, 745, 'threshold 0.5', color=A, ha='right')
ax[1].text(1, 45, 'threshold 0.87', color=S)
ax[1].set(xlim=(0, 31), ylim=(0, 800), xlabel='number of the bed', ylabel='cost of the mistakes (cents)')
ax[1].set_title('Thirty new beds', fontsize=7.6, loc='left', color=INK)
fig.tight_layout(w_pad=1.6)
save(fig, 'G1_calibration_and_beds')

# E5.G2
B = J['bayes']
fig, ax = plt.subplots(figsize=(4.0, 1.9))
for k, col, t, y in (('p99', A, 'network 0.99', 0.60), ('p90', T, 'network 0.90', 0.29), ('p60', S, 'network 0.60', 0.075)):
    ax.plot(B['d'], B[k], color=col)
    ax.text(0.15, y, t, color=col)
ax.axhline(0.87, color=G, lw=0.8, ls=(0, (3, 2)))
ax.text(12, 0.80, 'threshold 0.87', color=G, ha='right')
ax.axvline(5.5, color=G, lw=0.6)
ax.text(5.7, 0.08, '5.5 cm: the place says nothing', color=G)
ax.set(xlim=(0, 12), ylim=(0, 1.03), xlabel='distance from the next planting place (cm)', ylabel='score after both clues')
save(fig, 'G2_place')

# E5.G4
fig, ax = plt.subplots(1, 2, figsize=(5.2, 1.95), gridspec_kw={'width_ratios': [1, 1.25]})
y = np.arange(9)
v = [-100 + sum(42 / 1.08**k for k in range(1, m + 1)) for m in y]
ax[0].axhline(0, color=G, lw=0.6)
ax[0].plot(y, -100 + 42 * y, color=G)
ax[0].plot(y, v, color=S)
ax[0].text(4.9, 175, 'no interest', color=G, ha='right')
ax[0].text(8, 30, '8% interest', color=S, ha='right')
ax[0].set(xlim=(0, 8), ylim=(-110, 250), xlabel='years', ylabel='sum (thousand €)')
ax[0].set_title('The plan', fontsize=7.6, loc='left', color=INK)
x = np.array(J['npv']['x']) + 10
ax[1].bar(x, J['npv']['share'], width=17, color=[A if q < 0 else S for q in x])
ax[1].axvline(141, color=INK, lw=0.8, ls=(0, (3, 2)))
ax[1].text(145, 12.5, 'the plan: 141', color=INK)
ax[1].set(xlim=(-125, 235), ylim=(0, 15.5), xlabel='net present value (thousand €)', ylabel='share of the futures (%)')
ax[1].set_title('200,000 possible futures', fontsize=7.6, loc='left', color=INK)
fig.tight_layout(w_pad=1.6)
save(fig, 'G4_value')

# E5.G6
fig, ax = plt.subplots(figsize=(4.0, 1.35))
R = J['rr']
for i, (nn, lo, hi) in enumerate(zip(R['n'], R['lo'], R['hi'])):
    col = (A, P, S)[i]
    ax.plot([lo, hi], [2 - i] * 2, color=col, lw=3, solid_capstyle='butt')
    ax.plot(0.5, 2 - i, 'o', color=col, ms=6)
    ax.text(lo * 0.975, 2 - i, f'{lo:.2f}', ha='right', va='center')
    ax.text(hi * (1.07 if i == 0 else 1.025), 2 - i, f'{hi:.2f}', va='center')
    ax.text(0.075, 2 - i, f'{nn:,} in each group', va='center', color=col)
ax.axvline(1, color=INK, lw=0.9)
ax.set_xscale('log')
ax.set(xlim=(0.072, 1.6), ylim=(-0.6, 2.6), xlabel='risk ratio')
ax.set_xticks([0.25, 0.5, 1], ['0.25', '0.5', '1 = no difference'])
ax.minorticks_off()
ax.set_yticks([])
ax.grid(False)
ax.spines['left'].set_visible(False)
save(fig, 'G6_intervals')

# E5.G7 and E5.G8
fig, ax = plt.subplots(figsize=(3.7, 1.7))
L = np.linspace(0.5, 100, 200)
for w, col, t, yy in ((2.6, S, 'Moon: waiting time 2.6 s', 149), (2400, A, 'Mars: waiting time 40 min', 30)):
    ax.plot(L, 3600 * L / (L / 0.04 + w), color=col)
    ax.text(99, yy, t, color=col, ha='right')
ax.set(xlim=(0, 100), ylim=(0, 165), xlabel='length of one step (m)', ylabel='metres per hour')
save(fig, 'G7_step')

U = J['uw']
fig, ax = plt.subplots(figsize=(3.7, 1.7))
ax.plot(U['min'], U['cur'], color=T)
ax.plot(U['min'], U['head'], color=A)
ax.plot(U['min'], U['log'], color=S)
for t, k, col, dy in (('current 4.5 cm/s', 'cur', T, 6), ('compass 1.5° wrong', 'head', A, -3), ('with a speed sonar, 2%', 'log', S, -3)):
    ax.text(61, U[k][-1] + dy, t, color=col, va='center')
ax.set(xlim=(0, 60), ylim=(0, 175), xlabel='time (minutes)', ylabel='error of the position (m)')
save(fig, 'G8_error')
