"""Figures of the book chapter A1: single frames of the animations, copies of still pictures, and four charts, and the two hands of the grip simulation.

.venv/bin/python A1/A1_book_figures.py        writes to ../book/fig/A1/
"""

import glob, math, os, shutil

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from PIL import Image, ImageSequence

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f'{ROOT}/../book/fig/A1/'

# one frame of an animation: place in the film from 0 to 1, or None for the first frame, which is a copy of the last one
for name, at in {
    'A1_slide09_topic1_brait': 0.75,
    'A1_topic1_teach_and_repeat': None,
    'A1_topic2_loop': 0.30,
    'A1_topic2_wheels': 0.70,
    'A1_topic2_rule': 0.30,
    'A1_topic2_scanner': 0.80,
    'A1_topic2_blind_spot': None,
    'A1_topic3_spread': None,
    'A1_topic3_delay': None,
}.items():
    fr = [f.convert('RGB') for f in ImageSequence.Iterator(Image.open(f'{ROOT}/animations/{name}.gif'))]
    fr[0 if at is None else 1 + round(at * (len(fr) - 2))].quantize(128, dither=0).save(OUT + name.replace('A1_slide09_', '').replace('A1_', '') + '.png', optimize=True)

for name in ('A1_topic3_one_degree.png', 'A1_topic3_driven_blind.png', 'A1_topic3_thousand_picks.png', 'A1_G4_window.png', 'A1_G8_friction.png', 'A1_exercise_panel_predict.png'):
    shutil.copy(f'{ROOT}/pictures/{name}', OUT + name.replace('A1_', ''))
# the page of the exercise: the way of the robot and the curve, without the numbers above them
im = Image.open(f'{ROOT}/pictures/A1_exercise_panel_run.png').convert('RGB')
im.crop((20, 300, im.width - 20, im.height - 20)).quantize(64, dither=0).save(OUT + 'exercise_panel_run.png', optimize=True)

# the two hands: the box stays on the table, or comes along
for k, n in (('a', 'low'), ('b', 'high')):
    fr = [f.convert('RGB') for f in ImageSequence.Iterator(Image.open(f'{ROOT}/animations/A1_slide35_topic3_grip_{n}.gif'))]
    fr[len(fr) // 2].quantize(128, dither=0).save(f'{OUT}topic3_grip_{n}.png', optimize=True)

# charts
INK, TEAL, VIO, ORA, GRN, GRY = '#17212B', '#0B8A8F', '#5B51B8', '#E4572E', '#2E9E5B', '#5F6E7B'
for f in glob.glob(os.path.expanduser('~/Library/Fonts/Carlito-*.ttf')):
    fm.fontManager.addfont(f)
plt.rcParams.update({'font.family': 'Carlito', 'font.size': 9, 'axes.edgecolor': GRY, 'axes.labelcolor': INK, 'xtick.color': GRY, 'ytick.color': GRY, 'axes.spines.top': False, 'axes.spines.right': False, 'lines.linewidth': 1.8, 'pdf.fonttype': 42})


def chart(file, series, xl, yl, xlim, ylim, size=(3.6, 2.0), hline=None):
    f, ax = plt.subplots(figsize=size)
    if hline is not None:
        ax.axhline(hline, color=GRY, lw=0.8, ls=(0, (4, 3)))
    for x, y, col, text, (tx, ty) in series:
        ax.plot(x, y, color=col)
        ax.text(tx, ty, text, color=col, fontweight='bold')
    ax.set(xlabel=xl, ylabel=yl, xlim=xlim, ylim=ylim)
    ax.grid(axis='y', color='#E3E8EC', lw=0.6)
    ax.set_axisbelow(True)
    f.savefig(OUT + file, bbox_inches='tight', pad_inches=0.03)


rad = math.radians
d = [i / 10 for i in range(201)]
chart(
    'G6_errors.pdf',
    [(d, [rad(0.55) * x * x / 2 for x in d], ORA, 'constant', (14.6, 0.55)), (d, [rad(2.1) * math.sqrt(x**3 / 3) for x in d], TEAL, 'random', (8.0, 0.95))],
    'Distance driven (m)', 'Error to the side (m)', (0, 20), (0, 2),
)


def delayed(K, tau, T=9.0, dt=0.001):
    n = round(tau / dt)
    x = [0.0] * (round(T / dt) + n + 1)
    for k in range(n, len(x) - 1):
        x[k + 1] = x[k] + dt * K * (1 - x[k - n])
    return [k * dt * 10 for k in range(len(x[n:][::10]))], x[n:][::10]


chart(
    'G7_delay.pdf',
    [(*delayed(2, 0.15), GRN, '0.3', (0.75, 0.35)), (*delayed(2, 0.6), VIO, '1.2', (0.45, 1.95)), (*delayed(2, 0.9), ORA, '1.8', (4.65, 3.1))],
    'Time (s)', 'Position (goal: 1)', (0, 9), (-2, 4), hline=1,
)
n = list(range(31))
chart(  # the same three curves as on the slide "Long jobs multiply small failures"
    'topic3_long_jobs.pdf',
    [(n, [100 * q**k for k in n], c, w, at) for q, c, w, at in ((0.995, GRN, '99.5% per step', (21, 93.5)), (0.99, TEAL, '99% per step', (21, 69)), (0.95, ORA, '95% per step', (13.5, 54)))],
    'Number of steps', 'Whole job works (%)', (0, 30), (0, 104),
)
chart(
    'G9_retry.pdf',
    [(n, [100 * 0.95**k for k in n], ORA, 'one try', (15.5, 50)), (n, [100 * 0.9975**k for k in n], GRN, 'with a second try', (14, 82))],
    'Number of steps, each works 95 times out of 100', 'Whole job works (%)', (0, 30), (0, 102),
)
print(len(os.listdir(OUT)), 'files in book/fig/A1')
