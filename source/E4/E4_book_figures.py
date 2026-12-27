"""Figures of the book chapter E4: single frames of the animations, copies of still pictures, and charts.

.venv/bin/python E4/E4_book_figures.py        writes to ../book/fig/E4/
Run E4_numbers.py first: the charts take their values from E4_chart_data.json.
"""

import glob, json, os, shutil

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f'{ROOT}/../book/fig/E4/'
J = json.load(open(f'{ROOT}/E4/E4_chart_data.json'))


def save(im, name):
    im.convert('RGB').quantize(128, dither=0).save(OUT + name + '.png', optimize=True)


# one frame of an animation. The first frame of each animation is its result
for name, k in {
    'E4_topic1_stop': 0,
    'E4_topic1_spiral': 0,
    'E4_topic2_bang': 0,
    'E4_topic2_drop': 0,
    'E4_topic2_noise': 0,
    'E4_topic2_halve': 0,
    'E4_topic4_disks': 0,
    'E4_topic4_avail': 0,
    'E4_topic4_ring': 0,
    'E4_topic5_tree': 0,
    'E4_topic6_calib': 0,
    'E4_topic6_hash': 0,
    'E4_topic6_roll': 0,
    'E4_exercise_recording': 0,
}.items():
    im = Image.open(f'{ROOT}/animations/{name}.gif')
    im.seek(k)
    save(im, name.replace('E4_', ''))
im = Image.open(f'{ROOT}/animations/E4_topic1_wish.gif')
for k, n in ((69, 'repair1'), (0, 'end')):
    im.seek(k)
    save(im, 'topic1_wish_' + n)

for name in ('topic2_ariane', 'topic2_cables', 'topic2_circuit', 'topic2_usb', 'topic4_chain', 'topic4_fleet0', 'topic4_fleet1', 'topic5_common', 'topic6_ab', 'exercise_panel_first', 'exercise_panel_run', 'G2_drawing', 'G3_ground', 'G3_loop', 'G5_blocks'):
    save(Image.open(f'{ROOT}/pictures/E4_{name}.png'), name)

# ---------- charts
INK, TEAL, VIO, ORA, GRN, GRY, AMB, LG = '#17212B', '#0B8A8F', '#5B51B8', '#E4572E', '#2E9E5B', '#5F6E7B', '#F2A93B', '#E3E8EC'
for f in glob.glob(os.path.expanduser('~/Library/Fonts/Carlito-*.ttf')):
    fm.fontManager.addfont(f)
plt.rcParams.update({'font.family': 'Carlito', 'font.size': 9, 'axes.edgecolor': GRY, 'axes.labelcolor': INK, 'xtick.color': GRY, 'ytick.color': GRY, 'axes.spines.top': False, 'axes.spines.right': False, 'lines.linewidth': 1.8, 'pdf.fonttype': 42})
th = matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:,.0f}')


def fig(w=3.6, h=2.0):
    f, ax = plt.subplots(figsize=(w, h))
    ax.grid(axis='y', color=LG, lw=0.6)
    ax.set_axisbelow(True)
    return f, ax


def out(f, name):
    f.savefig(OUT + name + '.pdf', bbox_inches='tight', pad_inches=0.03)
    plt.close(f)


f, ax = fig()
x = [int(v) for v in J['load']['x']]
ax.bar(x, J['load']['y'], width=3.6, color=[GRN if v <= 60 else AMB if v <= 70 else ORA for v in x])
for a, b in zip(x, J['load']['y']):
    ax.text(a, b + 0.7, f'{b:.1f}', ha='center', color=INK, fontsize=8)
ax.set(xlabel='Load of the computer (%)', ylabel='Late rounds (of 100)', xticks=x, ylim=(0, 40))
out(f, 'chart_load')

f, ax = fig()
sp = J['sp']
w = [v if v <= 100 else float('nan') for v in sp['walk']]
ax.plot(sp['t'][: len(w)], w, color=ORA)
ax.plot(sp['t'], sp['roll'], color=TEAL)
ax.axvline(0.65 / (4 / 104), color=GRY, lw=0.9, ls=(0, (4, 3)))
ax.text(9.0, 58, 'walks', color=ORA, fontweight='bold')
ax.text(9.0, 8, 'rolls', color=TEAL, fontweight='bold')
ax.text(16.6, 86, 'wall', color=GRY, ha='right')
ax.set(xlabel='Hours of work with one charge', ylabel='Total mass (kg)', xlim=(0, 18), ylim=(0, 100), xticks=range(0, 19, 2))
out(f, 'chart_wall')

f, ax = fig()
mc = J['mc']
ax.bar(mc['mid'], mc['y'], width=0.35, color=[GRN if v < 18.6 else AMB if v < 24.2 else ORA for v in mc['e']])
ax.set(xlabel='Mass of the finished robot (kg)', yticks=[], xticks=range(16, 27, 2))
top = max(mc['y'])
for v, t, c in ((18.6, 'estimate', GRN), (24.2, 'estimate + 30%', ORA)):
    ax.axvline(v, color=c, lw=1.1, ls=(0, (4, 3)))
ax.text(18.3, top * 0.95, 'estimate', color=GRN, ha='right', fontweight='bold')
ax.text(24.4, top * 0.95, '+ 30%', color=ORA, ha='left', fontweight='bold')
ax.spines['left'].set_visible(False)
ax.grid(False)
out(f, 'chart_margin')

f, ax = fig()
n = list(range(0, 121, 5))
ax.plot(n, [0.9 * v for v in n], color=ORA)
ax.plot(n, [36 + 0.26 * v for v in n], color=TEAL)
ax.plot([56.25], [0.9 * 56.25], 'o', color=INK, ms=4)
ax.text(59, 42, '56', color=INK, fontweight='bold')
ax.text(73, 84, 'buy', color=ORA, fontweight='bold', ha='right')
ax.text(92, 48, 'build', color=TEAL, fontweight='bold')
ax.set(xlabel='Number of boards', ylabel='Total cost (thousand euros)', xlim=(0, 120), ylim=(0, 120))
out(f, 'chart_break_even')

f, ax = plt.subplots(figsize=(6.4, 1.9))
rows = [('Frame', 0, 3, GRY), ('Laser', 0, 4, GRY), ('Battery', 0, 6, GRY), ('Motors', 0, 14, ORA), ('Assembly', 14, 2, ORA), ('Integration', 16, 4, ORA), ('Test in the hospital', 20, 4, ORA)]
for i, (t, a, b, c) in enumerate(rows):
    ax.barh(len(rows) - i, b, left=a, height=0.68, color=c)
    ax.text(a + b / 2, len(rows) - i, str(b), color='white', ha='center', va='center', fontweight='bold', fontsize=8.5)
ax.text(6.4, 6, 'they wait on the shelf', color=GRY, va='center', style='italic')
ax.set(yticks=[len(rows) - i for i in range(len(rows))], yticklabels=[r[0] for r in rows], xlim=(0, 24), xticks=range(0, 25, 2), xlabel='Weeks')
ax.tick_params(axis='y', length=0, labelcolor=INK)
ax.spines['left'].set_visible(False)
ax.grid(axis='x', color=LG, lw=0.6)
ax.set_axisbelow(True)
out(f, 'chart_gantt')

f, ax = fig()
b = J['bath']
for k, c, t, p in (('early', VIO, 'too young', (3.6, 1.35)), ('rnd', GRY, 'bad luck', (17, 0.62)), ('wear', ORA, 'too old', (50, 0.55)), ('tot', INK, 'all together', (34, 2.0))):
    ax.plot(b['t'], b[k], color=c, lw=2.2 if k == 'tot' else 1.5)
    ax.text(*p, t, color=c, fontweight='bold')
ax.set(xlabel='Age in months', ylabel='Failures in this month (of 100)', xlim=(0, 60), ylim=(0, 3.5), xticks=range(0, 61, 12))
out(f, 'chart_bathtub')

f, ax = fig()
s = J['surv']
ax.plot(s['x'], s['luck'], color=GRY)
ax.plot(s['x'], s['both'], color=ORA)
ax.text(16.6, 81, 'bad luck alone', color=GRY, fontweight='bold')
ax.text(8.2, 38, 'bad luck\nand age', color=ORA, fontweight='bold')
ax.set(xlabel='Hours of work (thousand)', ylabel='Scanners that still work (of 100)', xlim=(0, 24), ylim=(0, 105), xticks=range(0, 25, 4))
out(f, 'chart_survive')

f, ax = fig()
m = J['mnt']
q = [(a, c) for a, c in zip(m['x'], m['y']) if a >= 200]
ax.plot([a for a, _ in q], [c for _, c in q], color=TEAL)
ax.axhline(327, color=ORA, lw=1.1, ls=(0, (4, 3)))
ax.axhline(81, color=GRN, lw=1.1, ls=(0, (4, 3)))
ax.text(560, 335, 'wait until it breaks: 327', color=ORA, fontweight='bold')
ax.text(700, 90, 'if the current warns us: 81', color=GRN, fontweight='bold')
ax.text(560, 146, '132', color=TEAL, fontweight='bold', ha='center')
ax.set(xlabel='Change the wheels after … hours', ylabel='Euros for 1,000 hours of work', xlim=(200, 1400), ylim=(0, 370))
ax.xaxis.set_major_formatter(th)
out(f, 'chart_wheels')

f, ax = plt.subplots(figsize=(4.4, 2.1))
for i, (t, lo, hi, c) in enumerate((('requirements', 0.92, 1.09, GRN), ('design', 3, 8, AMB), ('building', 7, 16, AMB), ('test', 21, 78, ORA), ('operation', 29, 1615, ORA))):
    ax.bar(i, hi - lo, bottom=lo, width=0.62, color=c)
    ax.text(i, hi * 1.18, ('1', '3 to 8', '7 to 16', '21 to 78', '29 to more\nthan 1,500')[i], ha='center', fontsize=8.5, color=INK, fontweight='bold')
ax.set(yscale='log', ylim=(0.7, 9000), xticks=range(5), xticklabels=['requirements', 'design', 'building', 'test', 'operation'], ylabel='Cost of the repair', yticks=[1, 10, 100, 1000])
ax.yaxis.set_major_formatter(th)
ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
ax.grid(axis='y', color=LG, lw=0.6)
ax.set_axisbelow(True)
out(f, 'chart_late')

f, ax = fig()
T = [200 + 50 * i for i in range(len(J['age']['wear']))]
ax.plot(T, J['age']['luck'], color=GRY)
ax.plot(T, J['age']['wear'], color=ORA)
ax.text(700, 420, 'fails by chance', color=GRY, fontweight='bold')
ax.text(860, 130, 'wears out', color=ORA, fontweight='bold')
ax.set(xlabel='Change after … hours', ylabel='Euros for 1,000 hours of work', xlim=(200, 2000), ylim=(0, 620))
ax.xaxis.set_major_formatter(th)
out(f, 'chart_G6_age')

f, ax = fig()
ax.bar(range(5), [1.74, 2.02, 2.92, 5.31, 28.89], width=0.6, color=[GRN, GRN, AMB, ORA, ORA])
for i, v in enumerate((1.74, 2.02, 2.92, 5.31, 28.89)):
    ax.text(i, v + 0.6, f'{v:.1f}', ha='center', fontsize=8.5, color=INK, fontweight='bold')
ax.set(xticks=range(5), xticklabels=['2 h', '4 h', '8 h', '12 h', '16 h'], xlabel='Hours of walking with one charge', ylabel='Growth factor', ylim=(0, 33))
out(f, 'chart_G1_growth')
# the picture at the head of the chapter: the title picture of the deck, a little farther to the right, so that the title has space
im = Image.open(f'{ROOT}/pictures/E4_title_picture.jpg').convert('RGB').resize((1900, 1069), Image.LANCZOS)
dx = 120
head = Image.new('RGB', im.size)
head.paste(im.crop((0, 0, dx, im.height)).transpose(Image.FLIP_LEFT_RIGHT), (0, 0))
head.paste(im.crop((0, 0, im.width - dx, im.height)), (dx, 0))
head.save(OUT + 'hero.jpg', quality=88)
for name in ('opening_courier', 'opening_exploded'):
    shutil.copy(f'{ROOT}/pictures/E4_{name}.png', OUT + name + '.png')  # with their transparent background
print(len(os.listdir(OUT)), 'files in', os.path.normpath(OUT))
