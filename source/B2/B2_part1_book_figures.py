"""B2, part 1: the figures of the book chapter in book/fig/B2_1/. They are the pictures of the slides, single frames of the animations, or charts with the data of the charts in the deck.
Run it after a picture has changed. Needs B2_part1_numbers_all.json.
python3 B2/B2_part1_book_figures.py"""

import json, math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np
from PIL import Image

BOOK = os.path.join(os.path.dirname(ROOT), 'book')
OUT = BOOK + '/fig/B2_1/'
P, A = 'pictures/B2_part1_', 'animations/B2_part1_'

# name in the book: (file, frame or None, box to cut out or None)
FIGURES = {
    'topic1_parts.jpg': (P + 'topic1_parts.jpg', None, None),
    'topic1_six.png': (A + 'topic1_six.gif', 0, None),
    'topic1_chains.png': (A + 'topic1_chains.gif', 24, None),
    'topic1_others.png': (A + 'topic1_others.gif', 24, None),
    'topic1_spaces.png': (P + 'slide07_topic1_ws.png', None, None),
    'topic1_scara.png': (P + 'slide08_topic1_scara.png', None, None),
    'topic1_delta.png': (A + 'slide09_topic1_delta.gif', 0, None),
    'topic1_elbow_1.png': (A + 'slide10_topic1_seven.gif', 22, (0, 0, 816, 620)),
    'topic1_elbow_2.png': (A + 'slide10_topic1_seven.gif', 67, (0, 0, 816, 620)),
    'topic1_far.png': (A + 'topic1_stretch.gif', 0, None),
    'topic1_near.png': (A + 'topic1_stretch.gif', 30, None),
    'topic2_wall.png': (A + 'slide17_topic2_plan2.gif', 62, None),
    'topic2_scene_true.jpg': (P + 'slide19_topic2_scene_true.jpg', None, None),
    'topic2_scene_model.jpg': (P + 'slide19_topic2_scene_model.jpg', None, None),
    'topic2_rough_free.png': (A + 'topic2_rough.gif', 20, None),
    'topic2_rough_touch.png': (A + 'topic2_rough.gif', 37, None),
    'topic2_map.png': (A + 'slide21_topic2_cspace.gif', 95, None),
    'topic2_trees.png': (A + 'topic2_trees.gif', 0, None),
    'topic2_runs.jpg': (P + 'topic2_runs.jpg', None, None),
    'topic2_line.png': (A + 'topic2_line.gif', 0, None),
    'topic2_padding.png': (P + 'topic2_padding.png', None, None),
    'topic4_chain.jpg': (P + 'topic4_chain.jpg', None, None),
    'topic4_pick.png': (A + 'slide32_topic4_pick.gif', 30, None),
    'topic4_triangle.png': (P + 'topic4_triangle.png', None, None),
    'topic4_states.png': (A + 'topic4_states.gif', 0, None),
    'topic4_bins.png': (P + 'slide40_topic4_bins.png', None, None),
    'topic6_cell.png': (P + 'slide43_topic6_cell.png', None, None),
    'topic6_ladder.png': (A + 'slide44_topic6_ladder.gif', 30, None),
    'topic6_shake.png': (P + 'slide45_topic6_shake.png', None, None),
    'topic6_teach.jpg': (P + 'topic6_teach.jpg', None, None),
    'topic6_switch.png': (P + 'topic6_switch.png', None, None),
    'exercise.png': (A + 'slide50_simulation_ex1.gif', 66, None),
    'exercise_panel_first.png': (P + 'exercise_panel_first.png', None, None),
    'exercise_panel_run.png': (P + 'exercise_panel_run.png', None, None),
    'G1_wrists.jpg': (P + 'G1_wrists.jpg', None, None),
    'G2_leg.png': (P + 'G2_leg.png', None, None),
    'G4_cloud.png': (P + 'G4_cloud.png', None, None),
    'G4_touch.jpg': (P + 'G4_touch.jpg', None, None),
    'G5_step.png': (P + 'G5_step.png', None, None),
    'G10_layout.png': (P + 'G10_layout.png', None, None),
}


def save(im, name):
    if name.endswith('.jpg'):
        im.save(OUT + name, quality=90, dpi=(300, 300))
    else:  # a picture with smooth colours keeps all of them; the drawings need only 256
        few = im.getcolors(4096) is not None
        (im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) if few else im).save(OUT + name, optimize=True, dpi=(300, 300))


def opened(file, frame=None, box=None):
    im = Image.open(file)
    if frame is not None:
        im.seek(frame)
    im = im.convert('RGBA')
    im = Image.alpha_composite(Image.new('RGBA', im.size, 'white'), im).convert('RGB')
    return im.crop(box) if box else im


for name, (file, frame, box) in FIGURES.items():
    save(opened(file, frame, box), name)

# the opening picture: the title picture, a little smaller and further to the right, so that the arms leave room for the title
im = opened(P + 'title_picture.jpg')
w, h = im.size
k = 0.86
small = np.asarray(im.resize((int(w * k), int(h * k)), Image.LANCZOS)).astype(float)
left, top = w - small.shape[1], (h - small.shape[0]) // 2
hero = np.pad(small, ((top, h - small.shape[0] - top), (left, 0), (0, 0)), mode='edge')
Image.fromarray(hero.round().astype(np.uint8)).resize((1900, 1069), Image.LANCZOS).save(OUT + 'hero.jpg', quality=90)

# the five positions of B2.4 in one row
five = [opened(P + f'slide34_topic4_f{k}.png') for k in range(1, 6)]
w, h = five[0].size
row = Image.new('RGB', (5 * w + 4 * 14, h), 'white')
for k, im in enumerate(five):
    row.paste(im, (k * (w + 14), 0))
save(row, 'topic4_five.jpg')

# ---------------------------------------------------------------- charts
import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager

for f in ('Regular', 'Medium'):
    font_manager.fontManager.addfont(BOOK + f'/fonts/FiraSans-{f}.ttf')
INK, G, GR, S, T, C, K = '#15202B', '#66727F', '#C9D1D9', '#0B8A8F', '#5B4FBF', '#E2552B', '#2E9E5B'
plt.rcParams.update({'font.family': 'Fira Sans', 'font.size': 7.5, 'axes.edgecolor': G, 'axes.linewidth': 0.6, 'xtick.color': G, 'ytick.color': G, 'axes.labelcolor': INK, 'text.color': INK, 'pdf.fonttype': 42, 'xtick.major.width': 0.5, 'ytick.major.width': 0.5, 'xtick.major.size': 2.5, 'ytick.major.size': 0})
N = json.load(open('B2/B2_part1_numbers_all.json'))


def axes(title, x, wide=2.9, high=1.95):
    f, a = plt.subplots(figsize=(wide, high))
    a.set_title(title, loc='left', fontsize=8, fontweight='medium', pad=6)
    a.set_xlabel(x, fontsize=7.5)
    a.grid(axis='y', color=GR, lw=0.5)
    a.set_axisbelow(True)
    for k in ('top', 'right', 'left'):
        a.spines[k].set_visible(False)
    return f, a


def done(f, name):
    f.savefig(OUT + name, bbox_inches='tight', pad_inches=0.02)
    plt.close(f)


f, a = axes('How often does the grip succeed? (percent)', 'Typical error in x and in y (mm)')
x = np.linspace(0.05, 12, 200)
for t, c, n, at, y0 in ((20, K, 'wide fingers: 20 mm', 5.4, 74), (8, S, 'suction cup: 8 mm', 7.1, 50), (1, C, 'pin in a hole: 1 mm', 1.6, 23)):
    y = 100 * (1 - np.exp(-(t**2) / (2 * x**2)))
    a.plot(x, y, c, lw=1.5)
    a.text(at, y0, n, color=c, fontsize=7.5, fontweight='medium')
a.set_xlim(0, 12), a.set_ylim(0, 102)
done(f, 'chart_tolerance.pdf')

f, a = axes('How often does the whole chain work? (percent)', 'Number of steps')
x = np.arange(0, 41)
for p, c, n, at, y0 in ((0.999, K, '99.9 % per step', 26, 89), (0.98, S, '98 % per step', 21, 70), (0.95, C, '95 % per step', 2.5, 30)):
    a.plot(x, 100 * p**x, c, lw=1.5)
    a.text(at, y0, n, color=c, fontsize=7.5, fontweight='medium')
a.plot(8, 100 * 0.98**8, 'o', color=S, ms=4)
a.annotate('8 steps: 85', (8, 85.1), (10.2, 84), fontsize=7.5, color=INK, va='center')
a.set_xlim(0, 40), a.set_ylim(0, 102)
done(f, 'chart_chain.pdf')

f, a = axes('Torque at the shoulder (Nm)', 'Distance of the hand from the base axis (cm)')
for k, c, n in (('0', G, 'no load'), ('2.5', S, '2.5 kg'), ('5', C, '5 kg')):
    d = np.array(N['torque_shoulder'][k])
    a.plot(100 * d[:, 0], d[:, 1], c, lw=1.5)
    a.text(81, d[-1, 1], f'{n}: {d[-1, 1]:.0f}', color=c, fontsize=7.5, fontweight='medium', va='center')
a.set_xlim(30, 80), a.set_ylim(-2, 90)
done(f, 'G3_torque.pdf')

f, a = axes('Acceleration of the hand (in g)', 'Time (ms)')
D, TT, g = 0.305, 0.15, 9.81
u = np.linspace(0, 1, 200)
a.plot(150 * u, D / TT**2 * (60 * u - 180 * u**2 + 120 * u**3) / g, S, lw=1.5)
m = 4 * D / TT**2 / g
a.plot([0, 0, 75, 75, 150, 150], [0, m, m, -m, -m, 0], C, lw=1.2, ls=(0, (4, 2)))
a.text(50, 7.2, 'smooth start and stop', color=S, fontsize=7.5, fontweight='medium')
a.text(80, 4.2, 'full power, full braking', color=C, fontsize=7.5, fontweight='medium')
a.axhline(0, color=G, lw=0.6)
a.set_xlim(0, 150), a.set_ylim(-9, 9), a.set_yticks([-8, -4, 0, 4, 8])
done(f, 'G2_acceleration.pdf')

f, a = axes('100 runs: how many needed how long?', 'Time of the finished movement (s)')
v = N['final_seconds_of_all_runs']
h, e = np.histogram(v, bins=np.arange(15, 29) / 10)
assert h.sum() == 100
a.bar(e[:-1] + 0.05, h, 0.09, color=T)
for i, n in enumerate(h):
    a.text(e[i] + 0.05, n + 0.4, str(n), ha='center', fontsize=6.5, color=G)
a.set_ylim(0, 23), a.set_xticks(np.arange(1.6, 2.9, 0.2))
done(f, 'G7_runs.pdf')

f, a = axes('Speed of four joints (degrees per second)', 'Time (s)')
b = N['best_speed']
for q, c, n in zip(b['q'], (C, K, S, T), ('base', 'shoulder', 'elbow', 'wrist 1')):
    a.plot(b['t'], q, c, lw=1.3, label=n)
a.legend(frameon=False, fontsize=7, ncol=4, loc='lower center', bbox_to_anchor=(0.5, -0.52), handlelength=1.2, columnspacing=1.1)
a.axhline(0, color=G, lw=0.6)
a.set_xlim(0, max(b['t']))
done(f, 'G7_speeds.pdf')

f, a = axes('A joint turns 90°: speed (degrees per second)', 'Time (s)')
a.plot([0, 0.4, 0.5, 0.9], [0, 180, 180, 0], S, lw=1.5)
t2 = 2 * math.sqrt(90 / 450)
a.plot([0, t2 / 2, t2], [0, 450 * t2 / 2, 0], C, lw=1.2, ls=(0, (4, 2)))
a.text(0.52, 188, 'limit 360: 0.89 s', color=C, fontsize=7.5, fontweight='medium')
a.text(0.45, 142, 'limit 180:\n0.90 s', color=S, fontsize=7.5, fontweight='medium', va='top', ha='center')
a.set_xlim(0, 1.0), a.set_ylim(0, 215)
done(f, 'G10_trapezoid.pdf')

print(len(FIGURES) + 1, 'pictures and 7 charts in', os.path.relpath(OUT, ROOT))
